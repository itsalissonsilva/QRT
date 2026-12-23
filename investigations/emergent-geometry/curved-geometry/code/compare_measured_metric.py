"""Predict trajectories and clock readings using only the measured local rod tensors."""
from pathlib import Path
import json

import numpy as np
from scipy.integrate import quad_vec, simpson, solve_ivp, solve_bvp
from scipy.interpolate import CubicSpline
from scipy.optimize import root


RESULTS = Path(__file__).resolve().parents[1]/'results'


def read(name):
    return json.loads((RESULTS/name).read_text(encoding='utf-8'))


def all_beams():
    rows = {}
    for name in ('curved_packet.json','curved_packet_refinement.json'):
        for k,row in read(name)['runs'].items():
            previous = rows.get(k)
            if previous is None or (row['n'],len(row['time'])) > (previous['n'],len(previous['time'])):
                rows[k]=row
    return rows


def measured_metric(tomography_run):
    return CubicSpline(tomography_run['center_x'], tomography_run['gram'], extrapolate=False)


def scalar_curvature(metric, x):
    # Only the first coordinate varies. Apply the full metric contraction to
    # the spline, including measured off-diagonal terms from the port stencil.
    h = metric(x)
    g = np.linalg.inv(h)
    dh = metric(x, 1)
    dg = -g @ dh @ g

    def lowered_connection(d):
        deriv = np.zeros((3, 3, 3))
        deriv[0] = d
        return (deriv.transpose(2, 0, 1) + deriv.transpose(1, 2, 0) - deriv)/2

    lower = lowered_connection(dh)
    gamma = np.einsum('il,ljk->ijk', g, lower)
    dgamma = np.einsum('il,ljk->ijk', dg, lower) + np.einsum('il,ljk->ijk', g, lowered_connection(metric(x, 2)))
    ricci = dgamma[0].copy()
    ricci[:, 0] -= np.einsum('iji->j', dgamma)
    ricci += np.einsum('iil,ljk->jk', gamma, gamma) - np.einsum('ikl,lji->jk', gamma, gamma)
    return float(np.einsum('jk,jk->', g, ricci))


def endpoint_distance(metric, extent):
    # A fixed pair separated by (L,L,0). Translation in the last two coordinates
    # conserves their covector components. Solve just for the launch direction.
    def path_integrals(k):
        def quadrature(x):
            dual = np.linalg.inv(metric(x))
            cross = dual[0, 1:] @ k
            disc = cross**2 + dual[0, 0]*(1 - k @ dual[1:, 1:] @ k)
            px = (np.sqrt(disc) - cross)/dual[0, 0]
            tangent = dual @ np.r_[px, k]
            return np.r_[tangent[1:]/tangent[0], px]
        return quad_vec(quadrature, 0, extent, epsabs=1e-9)[0]

    target = np.array([extent, 0.])
    solution = root(lambda k: path_integrals(k)[:2]-target, [0.6, 0.])
    assert solution.success
    k = solution.x
    return float((path_integrals(k)[2]+k@target)/extent)


def transverse_geodesic(metric, scale):
    # Same station pair as the two native meter routes, in affine parameter s.
    target = np.array([0.,2*scale,0.])
    def ode(s,state):
        vx = state[3]
        v = state[3:].T
        h = metric(state[0]); dh = metric(state[0],1)
        dhv = np.einsum('tij,tj->ti',dh,v)
        rhs = -vx[:,None]*dhv
        rhs[:,0] += np.sum(v*dhv,axis=1)/2
        accel = np.linalg.solve(h,rhs[...,None])[...,0]
        return np.vstack([v.T,accel.T])
    def ends(left,right):
        return np.r_[left[:3],right[:3]-target]
    grid = np.linspace(0,1,65)
    seed = np.vstack([target[:,None]*grid,np.tile(target[:,None],(1,len(grid)))])
    sol = solve_bvp(ode, ends, grid, seed, tol=1e-7)
    assert sol.success
    s = np.linspace(0,1,513); pos,vel = np.split(sol.sol(s).T,2,axis=1)
    speed = np.sqrt(np.einsum('ti,tij,tj->t',vel,metric(pos[:,0]),vel))
    return dict(distance_over_L=float(simpson(speed,x=s)/scale), max_x_over_L=float(max(pos[:,0])/scale),
                relative_affine_speed_variation=float(np.ptp(speed)/np.mean(speed)))


def predict_ray(metric, start, covector, mass, times):
    def derivative(t, state):
        pos, p = state[:3], state[3:]
        momentum_raised = np.linalg.solve(metric(pos[0]), p)
        energy = np.sqrt(mass*mass + p@momentum_raised)
        force_x = momentum_raised @ metric(pos[0], 1) @ momentum_raised/(2*energy)
        return np.r_[momentum_raised/energy, force_x, 0., 0.]
    state = np.r_[start, covector]
    sol = solve_ivp(derivative, (times[0], times[-1]), state, t_eval=times, rtol=1e-10, atol=1e-12)
    assert sol.success
    return sol.y[:3].T


def compare(row, metric):
    times = np.array(row['time'])
    pos = np.array(row['position'])
    velocity = np.array(row['velocity'])
    momentum = np.array(row['launch_momentum'])
    mass = row['reference_mass']
    predicted = predict_ray(metric, pos[0], momentum, mass, times)
    disp = pos[-1] - pos[0]
    predicted_disp = predicted[-1]-predicted[0]
    flat_disp = momentum * (times[-1]-times[0])/np.sqrt(mass*mass+momentum@momentum)
    speed2 = np.einsum('ti,tij,tj->t', velocity, metric(pos[:, 0]), velocity)
    err = np.linalg.norm(disp-predicted_disp)
    ref = np.linalg.norm(predicted_disp)
    out = dict(n=row['n'],spacing=row['spacing'],time_samples=len(times),
               measured_displacement=disp.tolist(), rod_predicted_displacement=predicted_disp.tolist(),
               flat_predicted_displacement=flat_disp.tolist(), endpoint_error=float(err),
               relative_endpoint_error=float(err/ref) if ref>1e-8 else None,
               flat_endpoint_error=float(np.linalg.norm(disp-flat_disp)),
               speed_in_measured_rods_first_last=np.sqrt(speed2[[0, -1]]).tolist())
    if ref > 1e-8:
        direction = np.arctan2(np.linalg.norm(velocity[:, 1:],axis=1), velocity[:, 0])
        out['polar_angle_first_last_deg'] = np.rad2deg(direction[[0,-1]]).tolist()
    if mass:
        assert max(speed2) < 1
        proper_speed = np.sqrt(1-speed2)
        fraction = simpson(proper_speed, x=times)/(times[-1]-times[0])
        out.update(rod_proper_time_fraction=float(fraction), measured_rate=row['measured_rate'],
                   clock_relative_difference=float(row['measured_rate']/fraction-1),
                   alternate_flat_proper_time=row['rate_from_homogeneous_unit_rods'])
    return out


def main():
    tomography = read('local_tomography.json')
    matched = {int(n):measured_metric(r) for n,r in tomography['matched_packet_runs'].items()}
    finest = matched[max(matched)]
    runs = all_beams()
    rows = {name:compare(run,matched[run['n']]) for name,run in runs.items() if run['profile_amplitude']!=0}
    endpoints = [dict(rod_spacing=reg['a'], distance_over_L=endpoint_distance(measured_metric(reg),tomography['scale']))
                 for reg in tomography['runs']]
    massive = max((k for k in runs if k.startswith('massive_')), key=lambda k:runs[k]['n'])
    null = max((k for k in runs if k.startswith('massless_')), key=lambda k:runs[k]['n'])
    assert rows[null]['endpoint_error'] < rows[null]['flat_endpoint_error']
    assert rows[massive]['endpoint_error'] < rows[massive]['flat_endpoint_error']
    assert abs(endpoints[-1]['distance_over_L'] - 1.24556790) < 2e-6
    scale = tomography['scale']
    curvature = [dict(x_over_L=u, measured_R_times_L2=scalar_curvature(finest,scale*u)*scale**2)
                 for u in (-np.pi/2, 0., np.pi/2)]
    np.testing.assert_allclose([r['measured_R_times_L2'] for r in curvature], [0.84,-0.54,-1.56], atol=0.005)
    transverse = transverse_geodesic(finest,scale)
    assert abs(transverse['distance_over_L']-1.9712875463)<1e-5
    local_clocks = {}
    for src in sorted(RESULTS.glob('localized_*.json')):
        run = read(src.name)
        if run.get('amp') != tomography['amplitude']:
            continue
        t = np.array(run['time'])
        centers = np.array(run['centers'])
        vel = CubicSpline(t,centers,axis=0)(t,1)
        # A continuum record's n is its quadrature size, not the hopping lattice.
        # Use the finest independently sampled physical rod field as a proxy.
        rod_n = max(matched) if run['solver']=='continuum' else run['n']
        speed2 = np.einsum('ti,tij,tj->t',vel,matched[rod_n](centers[:,0]),vel)
        assert max(speed2)<1
        proper = simpson(np.sqrt(1-speed2),x=t)/(t[-1]-t[0])
        measured = run['detector_4']['rate']
        local_clocks[src.name] = dict(rod_lattice_sites=rod_n,measured_rate=measured,rod_proper_time_fraction=float(proper),
                                      clock_relative_difference=float(measured/proper-1))
    dest = RESULTS/'measured_metric_comparison.json'
    dest.write_text(json.dumps(dict(runs=rows,endpoint_distance=endpoints,curvature=curvature,
                                   transverse_geodesic=transverse,localized_clocks=local_clocks),indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(null, rows[null]); print(massive, rows[massive]); print(endpoints); print(curvature)


if __name__ == '__main__':
    main()
