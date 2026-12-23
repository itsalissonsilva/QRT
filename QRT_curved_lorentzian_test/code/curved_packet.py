"""Propagate oblique spinor beams in an inhomogeneous BCC Wilson-Dirac Hamiltonian."""
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.integrate import cumulative_simpson, simpson, solve_ivp
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
E = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
ALPHA = np.array([np.kron(SIGMA[0], s) for s in SIGMA])
BETA = np.kron(SIGMA[2], np.eye(2))
SEED = np.array([1., .3j, 0., 0.])
L, RW = 32., .5
X0, T = -23., 60.
PMOVE = np.array([1.35, .72, -.28])
MASS, SPLIT = 1.3, .008


def hopping(x, amp):
    return 1 + amp*np.sin(x/L)


def operators(x, a, p, amp):
    """One transverse Bloch fibre; x is real space. Include the seam of the periodic box."""
    n = len(x)
    plus = hopping(x + a/2, amp)
    minus = np.roll(plus, 1)
    shift = sparse.coo_matrix((plus, (np.arange(n), (np.arange(n)+1) % n)), shape=(n,n)).tocsr()
    unit = sparse.identity(n, format="csr")
    # For each arm use the bond whose x-component is +a.
    vecs = E*E[:, 0, None]
    coeff = np.exp(1j*a*(vecs[:,1:] @ p[1:]))
    blocks = (1j*np.einsum("ai,ikl->akl", vecs, ALPHA)-RW*BETA)/(8*a)
    upper = np.einsum("a,akl->kl", coeff, blocks)
    off = sparse.kron(shift, upper, format="csr")
    onsite = sparse.kron(sparse.diags(RW*(plus+minus)/(2*a)), BETA, format="csr")
    zero = (off+off.getH()+onsite).tocsr()
    velocities = []
    for k in range(3):
        dup = np.einsum("a,a,akl->kl", 1j*a*vecs[:, k], coeff, blocks)
        db = sparse.kron(shift, dup, format="csr")
        velocities.append((db+db.getH()).tocsr())
    return zero, sparse.kron(unit,BETA,format="csr"), velocities


def initial(x, a, p, m, amp, width):
    j = hopping(x,amp)
    d = -(np.sin(a*(E@p)) @ E)/(4*a)
    w = RW*np.sum(1-np.cos(a*(E@p)))/(4*a)
    energy = np.sqrt(j*j*(d @ d)+(m+j*w)**2)
    spin = SEED+(j[:,None]*((d@np.array([z@SEED for z in ALPHA])))[None,:]+
                 (m+j*w)[:,None]*(BETA@SEED))/energy[:,None]
    spin /= np.linalg.norm(spin,axis=1)[:,None]
    psi = np.exp(-((x-X0)/width)**2/4+1j*p[0]*(x-X0))[:,None]*spin
    return psi.ravel()/np.linalg.norm(psi)


def ray(times, mass, p, amp):
    def rates(t,state):
        pos = state[:3]
        mom = state[3:6]
        j = hopping(pos[0],amp)
        grad = amp*np.cos(pos[0]/L)/L
        en = np.sqrt(mass**2 + j*j*(mom@mom))
        return np.r_[j*j*mom/en, -j*grad*(mom@mom)/en, 0.,0.,mass/en]
    y0 = np.r_[X0,0.,0.,p,0.]
    solution = solve_ivp(rates, (times[0],times[-1]), y0, t_eval=times,rtol=1e-11,atol=1e-12)
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution.y[:3].T, solution.y[-1,-1]/times[-1]


def measure(state, x, vel, velocity=None):
    density = (abs(state)**2).reshape(len(x),4).sum(axis=1)
    norm = density.sum()
    mean = x@density/norm
    currents = (np.array([(state.conj()@(v@state)).real/norm for v in vel])
                if velocity is None else velocity)
    return density, mean, currents


def run(n, p, m, amp=.30, width=3.5, split=SPLIT, samples=33, cutoff=None, readout_n=None):
    a = 2*np.pi*L/n
    x = a*(np.arange(n)-n//2)
    times = np.linspace(0,T,samples)
    vel = None
    if readout_n is None:
        zero, beta, vel = operators(x,a,p,amp)
        assert abs((zero-zero.getH()).data).max(initial=0) < 1e-13
    branches = []
    diagnostics = []
    current_series = []
    masses = (m-split/2,m+split/2) if m else (m,)
    for mi in masses:
        state = initial(x,a,p,mi,amp,width)
        if cutoff is None:
            mat = -1j*(zero+mi*beta)
            all_states = expm_multiply(mat,state,start=0,stop=T,num=samples,traceA=0.)
        else:
            from packet_fourier import evolve
            all_states, stats = evolve(x,a,p,amp,mi,state,times,cutoff,readout_n)
            if readout_n is not None:
                current_series.append(stats.pop("readout_velocities"))
            diagnostics.append(stats)
        branches.append(all_states)
    if readout_n is not None:
        x = x[::n//readout_n]
    means, currents, fringe, full, narrow, retained, visibility, boundary, norms, rms = ([] for _ in range(10))
    for i in range(samples):
        fields = [branch[i] for branch in branches]
        obs = [measure(s,x,vel,current_series[b][i] if current_series else None) for b,s in enumerate(fields)]
        rho = np.mean([row[0] for row in obs],axis=0)
        center = np.mean([row[1] for row in obs])
        means.append(center)
        norms.extend(row[0].sum() for row in obs)
        currents.append(np.mean([row[2] for row in obs],axis=0))
        rms.append(np.sqrt(((x-center)**2)@rho))
        boundary.append(rho[abs(x)>0.45*n*a].sum())
        if m:
            cross = (fields[0].conj()*fields[1]).reshape(len(x),4).sum(axis=1)
            gate = np.exp(-.5*((x-center)/(4*width))**2)
            count = gate@rho
            retained.append(count)
            fringe.append(gate@cross)
            full.append(cross.sum())
            narrow.append(np.exp(-.5*((x-center)/(2*width))**2)@cross)
            visibility.append(abs(gate@cross)/count)
    means = np.asarray(means)
    currents = np.asarray(currents)
    displacements = cumulative_simpson(currents,x=times,initial=0.,axis=0)
    pos = displacements.copy()
    pos[:,0] = means
    pred, rate = ray(times,m,p,amp)
    # Plane-front beam is localized in x. Transverse position entries are
    # integrated conserved transverse currents per incident particle.
    j = hopping(means,amp)
    speed2 = np.sum(currents**2,axis=1)
    expected = pred[-1]-pred[0]
    residual = pos[-1]-pos[0]-expected
    out = dict(n=n,spacing=a,spatial_readout_sites=len(x),profile_amplitude=amp,profile_scale=L,time=times.tolist(),
               position=pos.tolist(),velocity=currents.tolist(), ray_position=pred.tolist(),
               reference_mass=m, launch_momentum=p.tolist(), envelope_sigma_x=width,
               x_width_initial_final=[rms[0],rms[-1]], max_boundary_probability=max(boundary),
               max_norm_error=float(np.max(abs(np.asarray(norms)-1))),
               x_displacement_current_consistency=displacements[-1,0]-means[-1]+means[0],
               ray_endpoint_error=residual.tolist(),
               ray_displacement_relative_error=float(np.linalg.norm(residual)/np.linalg.norm(expected)) if np.linalg.norm(expected)>0 else None,
               ray_motion=np.linalg.norm(expected), peak_coordinate_speed=max(np.sqrt(speed2)),
               optical_speed_initial_final=(np.sqrt(speed2)/j)[[0,-1]].tolist())
    if diagnostics:
        out["Fourier_restriction_controls"] = diagnostics
    if m:
        def beat(z):
            phi = -np.unwrap(np.angle(z))
            return (phi[-1]-phi[0])/(split*T)
        out.update(mass_split=split, metric_rate_along_ray=rate,
                   metric_rate_along_measured_beam=simpson(np.sqrt(np.maximum(0,1-speed2/j**2)),x=times)/T,
                   rate_from_homogeneous_unit_rods=(simpson(np.sqrt(np.maximum(0,1-speed2)),x=times)/T
                       if max(speed2)<=1 else None),
                   measured_rate=beat(fringe), full_beam_rate=beat(full), narrower_aperture_rate=beat(narrow),
                   final_visibility=visibility[-1], final_retained_fraction=retained[-1])
    else:
        out["max_abs_optical_speed_error"] = max(abs(np.sqrt(speed2)/j-1))
    assert out["max_norm_error"] < 1e-9 and max(boundary)<2e-7, (out["max_norm_error"],max(boundary))
    return out


def check_symbol():
    a = .23
    p = PMOVE
    n = 48
    k = np.array([2*np.pi*2/(n*a),p[1],p[2]])
    x = a*np.arange(n)
    b, beta, v = operators(x,a,k,0)
    mode = np.exp(1j*k[0]*x)
    coeff = -(np.sin(a*(E@k)) @ E)/(4*a)
    dw = MASS+RW*np.sum(1-np.cos(a*(E@k)))/(4*a)
    expected = np.einsum("i,ikl->kl", coeff,ALPHA)+dw*BETA
    kmode = np.kron(mode,SEED)
    np.testing.assert_allclose((b+MASS*beta)@kmode,np.kron(mode,expected@SEED),atol=1e-12)
    for i in range(3):
        cc = -((E[:,i]*np.cos(a*(E@k))) @ E)/4
        ww = RW*((E[:,i]*np.sin(a*(E@k))).sum())/4
        np.testing.assert_allclose(v[i]@kmode,np.kron(mode,(np.einsum("i,ikl->kl",cc,ALPHA)+ww*BETA)@SEED),atol=1e-12)


def main():
    check_symbol()
    runs = {}
    cases = [(f"{name}_{n}",n,PMOVE,m,{}) for n in (1024,2048,4096,8192)
             for name,m in (("massless",0.),("massive",MASS))]
    cases += [("flat_massless",4096,PMOVE,0.,{"amp":0.}),("flat_massive",4096,PMOVE,MASS,{"amp":0.}),
              ("rest",4096,np.zeros(3),MASS,{}),("narrower_x",4096,PMOVE,MASS,{"width":2.5}),
              ("smaller_split",4096,PMOVE,MASS,{"split":SPLIT/2})]
    with threadpool_limits(limits=1):
        for name,n,p,m,opts in cases:
            r=run(n,p,m,**(({} if n in (1024,2048) else {"cutoff":144})|opts))
            runs[name] = r
            print(name,"endpoint",r["ray_endpoint_error"],"clock",r.get("measured_rate"),
                  r.get("metric_rate_along_ray"),r.get("metric_rate_along_measured_beam"),flush=True)
    out = ROOT/"results/curved_packet.json"
    out.write_text(json.dumps(dict(profile="J=1+A sin(x/L)",reference_speed=1.,wilson_r=RW,
                              homogeneous_rest_splitting=SPLIT,runs=runs),indent=2,allow_nan=False)+"\n",encoding="utf8")


if __name__ == "__main__":
    main()
