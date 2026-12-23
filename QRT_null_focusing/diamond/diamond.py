"""Finite slab diamond. Run with Python, NumPy and SciPy. All lengths in lattice spacings."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import xlogy


def weight(x, center, radius, length):
    factor = 2 * np.pi / length
    return (np.cos(factor * (x - center)) - np.cos(factor * radius)) / (
        factor * np.sin(factor * radius)
    )


def orbitals(k, x, length):
    return np.exp(1j * np.outer(x, k)) / np.sqrt(length)


def entropy(cov):
    p = np.clip(np.linalg.eigvalsh(cov), 0, 1)
    return float(-np.sum(xlogy(p, p) + xlogy(1 - p, 1 - p)))


def ring(length, filling, radius, center):
    # Antiperiodic longitudinal hopping. N is even so the occupied band is symmetric.
    n = int(length * filling)
    assert n % 2 == 0
    k = 2 * np.pi * (np.arange(-length // 2, length // 2) + .5) / length
    kf = np.pi * filling
    mu = -2 * np.cos(kf)
    xs = np.arange(length) + .5
    sites = (xs > center - radius) & (xs < center + radius)
    w = weight(xs, center, radius, length)
    wb = weight(xs + .5, center, radius, length)
    inside_x = xs[sites]
    _, modes = eigh_tridiagonal(-mu * w[sites], -wb[sites][:-1])
    fourier = orbitals(k, inside_x, length)
    occ = abs(k) < kf
    coeff = modes.T @ fourier
    filled = np.sum(abs(coeff[:, occ]) ** 2, axis=1)
    empty = np.sum(abs(coeff[:, ~occ]) ** 2, axis=1)
    modular = np.log(empty / filled)
    c = fourier[:, occ] @ fourier[:, occ].conj().T
    return dict(kf=kf, mu=mu, v=2*np.sin(kf), xs=xs, mask=sites, w=w, wb=wb,
                modes=modes, modular=modular, filled=filled, empty=empty,
                c=c, vacuum_entropy=entropy(c), center=center, radius=radius, L=length)


def packet(d, peak, width):
    a = np.exp(-.5 * ((d - peak) / width) ** 2)
    return a / np.linalg.norm(a)


def source(model, x0, kind, chirality=1):
    # Ordering of the basis is particle offsets, then their reflected hole offsets.
    d = np.arange(10) + .5
    k = chirality * (model['kf'] + np.r_[d, -d] * (2*np.pi/model['L']))
    a, b = packet(d, 2.7, .85), packet(d, .75, .65)
    zero = np.zeros_like(a)
    pa, pb = np.r_[a, zero], np.r_[b, zero]
    ha, hb = np.r_[zero, a], np.r_[zero, b]
    if kind == 'stress_tangent':
        rotation = np.outer(pa, hb) - np.outer(pb, ha)
        delta = rotation + rotation.T
    else:
        assert kind == 'positive_particle'
        rotation = np.zeros((len(k), len(k)))
        delta = np.outer(pa, pa)
    phase = np.exp(-1j * k * x0)
    phase2 = np.outer(phase, phase.conj())
    return k, delta*phase2, (rotation - rotation.T)*phase2


def measure(model, x0, kind, chirality, nq=80):
    k, d, gen = source(model, x0, kind, chirality)
    length, radius, center = (model[s] for s in ('L', 'radius', 'center'))
    mu, v, kf = (model[s] for s in ('mu', 'v', 'kf'))
    xs, mask = model['xs'], model['mask']
    f = orbitals(k, xs, length)
    fnext = orbitals(k, xs+1, length)
    fd = f @ d
    dens = np.sum(fd*f.conj(), axis=1).real
    bond = -2*np.sum(fd*fnext.conj(), axis=1).real
    # Symmetric longitudinal hopping b_x on each transverse cell. A physical
    # seam midway between two cells is read by both nearest cell receivers.
    b_site = (bond + np.roll(bond, 1))/2
    cuts = np.array([center-radius,center+radius])
    cut_b = (b_site[cuts-1] + b_site[cuts])/2
    coupled = []
    for g in (.1, .2):
        site_gain = g*b_site
        # Nine unit squares span each section. Both lengths cost 1/T, flat T=1.
        area = -2*9*g*cut_b
        # A symmetric change of the slab width restores V to linear order.
        delta_radius = np.sum(site_gain[mask])
        coupled.append(dict(g=g, delta_gain_seams=(g*cut_b).tolist(),
                            delta_transverse_frequencies_lambda3=(3*g*cut_b).tolist(),
                            delta_radius_at_fixed_volume=float(delta_radius),
                            delta_two_face_service_area_fixed_volume=float(sum(area))))
    native = model['wb']*bond - mu*model['w']*dens
    j_in, j_out = np.sum(native[mask]), np.sum(native[~mask])
    regional = fd[mask] @ f[mask].conj().T
    modes = model['modes']
    diag = np.diag(modes.T @ regional @ modes).real
    modular_terms = model['modular'] * diag
    modular = np.sum(modular_terms)
    tail = np.minimum(model['filled'], model['empty']) < 1e-15
    eps = -2*np.cos(k)-mu
    # The measured flux uses the two independently conserved densities E and
    # envelope translation momentum. Their continuity currents have secant velocities.
    mean = (k[:, None] + k[None, :])/2
    diff = k[:, None] - k[None, :]
    secant = 2*np.sin(mean)*np.sinc(diff/(2*np.pi))
    energy_vertex = -2*np.cos(mean)-mu
    momentum_vertex = mean - chirality*kf
    nodes, weights = np.polynomial.legendre.leggauss(nq)
    s = (nodes+1)*radius/2
    ds = weights*radius/2
    branches = []
    for sign in [-1, 1]:
        x = center + sign*(radius-s)
        x0_ray = center + sign*(radius-2*s)
        lapse = .5*weight(x0_ray, center, radius, length)
        waves = np.exp(1j*(np.outer(x, k)-np.outer(s/v, eps))) / np.sqrt(length)
        current = (1+sign*secant/v)*(energy_vertex+sign*v*momentum_vertex)
        signal = np.sum((waves @ (d*current))*waves.conj(), axis=1).real
        d_n = np.sum((waves @ d)*waves.conj(), axis=1).real
        branches.append(dict(orientation=sign, J=float(np.dot(ds*lapse, signal)),
                             max_abs_delta_transverse_service=float(max(abs(d_n))/9)))
    flux = sum(a['J'] for a in branches)
    result = dict(kind=kind, chirality=chirality, x0=x0, center=center, radius=radius,
                  J_inside=float(j_in), J_signed_exterior=float(j_out),
                  J_sum=float(j_in+j_out), J_flux=flux, branches=branches,
                  delta_K=float(modular), angular_prediction=float(2*np.pi*j_in/v),
                  delta_K_tail_below_1e_15=float(np.sum(abs(modular_terms[tail]))),
                  max_abs_delta_waist_service=float(max(abs(dens))/9),
                  delta_global_grand_energy=float(np.dot(eps,d.diagonal().real)),
                  delta_S_pure_conditional=None, correlated_hopping=coupled)
    if kind == 'stress_tangent':
        from scipy.linalg import expm
        p, q = model['filled'], model['empty']
        result['delta_Renyi'] = {str(n):float(np.dot(
            n/(1-n)*(p**(n-1)-q**(n-1))/(p**n+q**n),diag)) for n in (2,3)}
        n0 = np.diag(np.r_[np.zeros(len(k)//2), np.ones(len(k)//2)])
        def sb(theta):
            u = expm(theta*gen)
            change = f[mask] @ (u @ n0 @ u.conj().T - n0) @ f[mask].conj().T
            return entropy(model['c']+change)
        h = 2e-4
        derivatives = [(sb(step)-sb(-step))/(2*step) for step in (h,h/2)]
        result['delta_S_central_differences'] = derivatives
        result['delta_S_pure_conditional'] = -derivatives[-1]
    else:
        d_s = entropy(model['c']+regional)-model['vacuum_entropy']
        result.update(delta_S=float(d_s), relative_entropy=float(modular-d_s),
                      delta_S_pure_conditional=-float(d_s))
    return result


def main():
    rows = []
    refinements = [(128, .375), (256, .375), (512, .375), (1024, .375),
                   (128, .5), (256, .5), (512, .5)]
    for length, filling in refinements:
        radius = length//8
        for shift in (0, radius//2):
            center = length//2 + shift
            m = ring(length, filling, radius, center)
            # Same source used on overlapping intervals, then translated at fixed interval.
            cases = [('stress_tangent', length//2, 1), ('positive_particle', length//2, 1)]
            if shift == 0:
                cases += [('stress_tangent', length//2+3*radius//4, 1),
                          ('stress_tangent', length//2-3*radius//4, -1)]
            for kind, x0, chirality in cases:
                result = measure(m, x0, kind, chirality)
                result.update(length=length, filling=filling, vacuum_entropy=m['vacuum_entropy'])
                rows.append(result)
    # Repeat both fluxes on the same final ring with independent quadrature.
    checkmodel = ring(512, .5, 64, 256)
    quad = {}
    for kind in ['stress_tangent','positive_particle']:
        quad[kind] = [measure(checkmodel, 256, kind, 1, q)['J_flux'] for q in (48,112)]
    flats = []
    for ny,nz,length in [(3,3,512),(3,4,384),(4,4,288)]:
        m = ring(length,.375,length//8,length//2)
        flats.append(dict(transverse=[ny,nz],length=length,volume=ny*nz*length//4,
                          area=2*ny*nz, ground_conditional_entropy=-m['vacuum_entropy']))
    slopes = [(b['ground_conditional_entropy']-a['ground_conditional_entropy'])/(b['area']-a['area'])
              for a,b in zip(flats,flats[1:])]
    output = dict(model="spinless 3x3 transverse torus, t_x=t_y=t_z=1, hbar=a=1",
                  vacuum="one occupied transverse zero band; antiperiodic longitudinal ring",
                  rows=rows, quadrature_crosscheck=quad,
                  flat_equal_volume_calibration=dict(cells=flats,successive_secants=slopes))
    Path(__file__).with_name('diamond.json').write_text(json.dumps(output, indent=2)+'\n')
    for row in rows:
        if row['center']==row['x0']==row['length']//2:
            print(row['length'],row['filling'],row['kind'],
                  *(f"{row[s]:.9g}" for s in ('delta_K','angular_prediction','J_inside',
                    'J_flux','J_sum','delta_S_pure_conditional', 'delta_K_tail_below_1e_15')))


if __name__ == '__main__':
    main()
