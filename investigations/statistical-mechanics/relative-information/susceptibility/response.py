"""Sharp local response of the native Wilson collar over a finite family of commuting tangents."""
import json
from itertools import product
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, eigvalsh, solve
from scipy.special import expit
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "native"))
from stationarity import entropy, regions, restrict


BETA_THERMAL = 2.
HARMONICS = (4, 6, 8, 10, 12)


def symbol(period):
    k = (np.arange(period) + .5) * (2*np.pi/period)
    sx, sy, sz = np.meshgrid(*([np.sin(k)]*3), indexing="ij")
    cx, cy, cz = np.meshgrid(*([np.cos(k)]*3), indexing="ij")
    h = np.stack((-sx*cy*cz, -sy*cz*cx, -sz*cx*cy, .5*(1.-cx*cy*cz)), axis=-1)
    energy = np.linalg.norm(h, axis=-1)
    return k, h, energy


def fermion_modular(reference):
    p, u = eigh(reference, check_finite=False)
    return (u * (np.log1p(-p)-np.log(p))) @ u.conj().T


def optimum(gradient, metric, constraint=None):
    direction = solve(metric, gradient, assume_a="pos")
    if constraint is not None:
        normal = solve(metric, constraint, assume_a="pos")
        direction -= normal * ((constraint @ direction)/(constraint @ normal))
    chi = float(np.sqrt(direction @ metric @ direction))
    direction /= chi
    np.testing.assert_allclose(gradient @ direction, chi, atol=2e-14)
    if constraint is not None:
        np.testing.assert_allclose(constraint @ direction, 0., atol=1e-14)
    return chi, direction


def experiment(period):
    beta = BETA_THERMAL
    k, h, energy = symbol(period)
    modes = np.array([np.cos(d*k) for d in HARMONICS])
    p = expit(-beta*energy)
    field = np.fft.ifftn(h*((p-.5)/energy)[...,None], axes=(0,1,2))
    _, _, count, left, right = regions()
    all_sites = np.vstack((left, right))
    ref = restrict(field, all_sites, True)
    split = 4*len(left)
    cuts = (np.s_[:split,:split], np.s_[split:,split:], np.s_[:,:])
    weights = [fermion_modular(ref[cut]) for cut in cuts]
    edge_coords = [np.array([[0,0,0],[1,i,j]]) for i,j in product((-1,1),repeat=2)]
    changes, gradient, rod_errors = [], [], []
    for mode in modes:
        sym = np.fft.ifftn(h*mode[:,None,None,None], axes=(0,1,2))
        change = restrict(sym, all_sites, False)
        changes.append(change)
        gradients = [np.einsum("ji,ij->", w, change[c], optimize=True).real for w,c in zip(weights,cuts)]
        gradient.append((gradients[0]+gradients[1]-gradients[2])/2)
        rod_errors.append(max(float(abs(restrict(sym, e, False)).max()) for e in edge_coords))
    gradient = np.array(gradient)
    changes = np.array(changes)
    assert max(rod_errors) < 2e-14
    physical_metric = 4*energy**2/(p*(1-p))
    def gram(kernel):
        return (modes*kernel.mean(axis=(1,2))) @ modes.T/period
    metric = gram(physical_metric)
    charge4 = gram(4*energy**2)[0]
    energy_slopes = 4 * modes @ (energy**2).mean(axis=(1,2)) / period
    assert abs(energy_slopes).max() < 2e-14
    assert np.linalg.eigvalsh(metric).min() > 0

    def shell_entropy(corr):
        v = [entropy(eigvalsh(corr[c], check_finite=False)) for c in cuts]
        return (v[0]+v[1]-v[2])/2

    initial = shell_entropy(ref)
    maxima=[]
    for fixed_extra in (False, True):
        chi, coeff = optimum(gradient, metric, charge4 if fixed_extra else None)
        dc = np.einsum("i,ijk->jk",coeff,changes)
        dp = energy*(coeff @ modes)[:,None,None]
        checks = []
        for step in (.004,.002,.001,.0001,.00001):
            values=[]
            for t in (-step, step):
                q = p + t*dp
                assert q.min()>0 and q.max()<1
                # Commuting Bernoulli modes. There are two spin labels and two conjugate bands.
                density = 4*np.mean(q*np.log1p(t*dp/p) + (1-q)*np.log1p(-t*dp/(1-p)))
                change = shell_entropy(ref+t*dc) - initial
                values.append(dict(t=t, delta_half_excess=change, relative_entropy_per_station=float(density),
                                   cost_over_quadratic=float(2*density/t**2),
                                   response_over_sqrt_twice_cost=float(change/np.sqrt(2*density))))
            observed = (values[1]["delta_half_excess"]-values[0]["delta_half_excess"])/(2*step)
            np.testing.assert_allclose(observed,chi,rtol=1e-4,atol=1e-10)
            checks.append(dict(step=step,central_slope=observed,observations=values))
        maxima.append(dict(hold_charge_4=fixed_extra,sharp_response=chi,unit_direction=coeff.tolist(),
                           charge_4_derivative=float(charge4 @ coeff),finite_checks=checks))
    # Preserve the full cubic symmetry of the reference. Same isotropic shells,
    # rods and material state. A charge along x is sufficient for all three axes.
    cube_modes = np.array([(f[:,None,None]+f[None,:,None]+f[None,None,:])/3 for f in modes])
    cube_grad, cube_changes, cube_rod = [], [], []
    for f in cube_modes:
        sym = np.fft.ifftn(h*f[...,None], axes=(0,1,2))
        change = restrict(sym, all_sites, False)
        values = [np.einsum("ji,ij->",w,change[c]).real for w,c in zip(weights,cuts)]
        cube_grad.append((values[0]+values[1]-values[2])/2)
        cube_changes.append(change)
        cube_rod.append(max(float(abs(restrict(sym,e,False)).max()) for e in edge_coords))
    cube_grad = np.array(cube_grad)
    np.testing.assert_allclose(cube_grad,gradient,atol=5e-13)
    assert max(cube_rod)<2e-14
    flat_modes = cube_modes.reshape(len(modes), -1)
    cube_metric = (flat_modes*physical_metric.ravel()) @ flat_modes.T / energy.size
    cube_charge = flat_modes @ (4*energy**2*modes[0,:,None,None]).ravel()/energy.size
    cube_cases = []
    for constraint in (None, cube_charge):
        chi, coeff = optimum(cube_grad,cube_metric,constraint)
        t = 1e-5
        change = np.einsum("i,ijk->jk",coeff,cube_changes)
        measured = (shell_entropy(ref+t*change)-shell_entropy(ref-t*change))/(2*t)
        np.testing.assert_allclose(measured,chi,rtol=1e-5)
        cube_cases.append(dict(hold_three_charge_4=constraint is not None,sharp_response=chi,
                               measured_central_slope=measured,unit_direction=coeff.tolist()))
    cube = dict(gradient=cube_grad.tolist(), largest_two_site_change=cube_rod,
                metric_per_station=cube_metric.tolist(),charge4_x_gradient=cube_charge.tolist(),maxima=cube_cases)
    return dict(period=period,physical_stations=period**3//4,central_ball_stations=int(count),
                shell_stations=[len(left),len(right)],beta=beta,harmonics=list(HARMONICS),
                reference_half_excess=initial,geometry_gradient=gradient.tolist(),
                metric_per_station=metric.tolist(),charge4_gradient=charge4.tolist(),
                energy_per_station_gradient=energy_slopes.tolist(),largest_two_site_change=rod_errors,
                maxima=maxima,cubic_invariant=cube)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        samples=[experiment(L) for L in (32,40)]
    output=HERE/"results.json"
    output.write_text(json.dumps(samples,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for row in samples:
        print(row["period"],row["geometry_gradient"],[m["sharp_response"] for m in row["maxima"]])
