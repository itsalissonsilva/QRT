"""Real-space ordered BCC vacuum: actual regional first laws and energy-pulse sum rules."""
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, expm
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

from pulse import G, J, PORT, WILSON, band, quadrature, responses


def site_graph(length):
    xyz = np.array([r for r in product(range(length), repeat=3)
                    if r[0] % 2 == r[1] % 2 == r[2] % 2])
    lookup = {tuple(x): i for i, x in enumerate(xyz)}
    left = np.repeat(np.arange(len(xyz)), 4)
    right = np.array([lookup[tuple((x + p) % length)] for x in xyz for p in PORT])
    diff = np.zeros((len(left), len(xyz)))
    diff[np.arange(len(left)), left] = -1
    diff[np.arange(len(left)), right] = 1
    return xyz, left, right, diff


def spin_hamiltonian(n, left, right, weights, twist):
    s = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    alpha = np.array([np.kron(s[0], t) for t in s])
    beta = np.kron(s[2], np.eye(2))
    h = np.zeros((n, 4, n, 4), complex)
    for edge, (a, b, weight) in enumerate(zip(left, right, weights)):
        port = PORT[edge % 4]
        hop = (1j * np.tensordot(port, alpha, axes=1) - WILSON*beta) / 8
        hop *= np.exp(1j * port @ twist)
        h[a, :, b, :] += weight * hop
        h[b, :, a, :] += weight * hop.conj().T
        onsite = weight * WILSON * beta / 8
        h[a, :, a, :] += onsite
        h[b, :, b, :] += onsite
    return J * h.reshape(4*n, 4*n)


def frame_modular(x, p, dx, dp):
    pv, pu = eigh(p)
    root = (pu * np.sqrt(pv)) @ pu.T
    inv = (pu / np.sqrt(pv)) @ pu.T
    val, u = eigh(root @ x @ root)
    nu = np.sqrt(val)
    assert nu.min() > .5 - 2e-12
    weight = np.log1p(1/np.maximum(nu-.5, 1e-14)) / (2*nu)
    deriv = root @ (dx @ p + x @ dp) @ inv
    return np.dot(weight, np.diag(u.T @ deriv @ u))


def frame_entropy(x, p):
    v, u = eigh(p)
    root = (u * np.sqrt(v)) @ u.T
    nu = np.maximum(np.sqrt(np.linalg.eigvalsh(root @ x @ root)), .5)
    return np.sum(xlogy(nu+.5,nu+.5)-xlogy(nu-.5,nu-.5))


def fermion_modular(c, dc):
    occ, u = eigh(c)
    occ = np.clip(occ, 1e-14, 1-1e-14)
    return np.dot(np.log1p(-occ)-np.log(occ), np.diag(u.conj().T @ dc @ u)).real


def fermion_entropy(c):
    t = np.clip(np.linalg.eigvalsh(c), 0, 1)
    return -np.sum(xlogy(t, t) + xlogy(1-t, 1-t))


def run(length, mass, load, flavors=64):
    xyz, left, right, diff = site_graph(length)
    n = len(xyz)
    q = 2*np.pi/length
    f = np.cos(q * xyz[:, 0])
    w = (f[left] + f[right]) / 2
    v = flavors * G * load
    inertia = 4*v/J**2
    spring = v * (diff.T @ diff + mass**2*np.eye(n))
    b = v * (diff.T @ (w[:, None]*diff) + mass**2*np.diag(f))
    omega2, u = eigh(spring / inertia)
    omega = np.sqrt(omega2)
    x = (u / (2*inertia*omega)) @ u.T
    p = (u * (inertia*omega/2)) @ u.T
    # State tangent [H,H[f]]. The canonical generator is diag(M,-M.T).
    m = (b - f[:,None]*spring) / inertia
    dx = m @ x + x @ m.T
    dp = -m.T @ p - p @ m
    dc_bonds = -.5*np.sum((diff @ dx)*diff, axis=1)
    frame_elastic = -v * dc_bonds
    frame_energy = (np.diag(dp)/inertia + v*mass**2*np.diag(dx))/2
    for station in (left, right):
        np.add.at(frame_energy, station, frame_elastic/2)
    norm = f @ f
    dcos = (w @ dc_bonds) / (4*norm)
    fram = f @ frame_energy / norm

    twist = np.array([.31, .23, -.19]) / length
    h = spin_hamiltonian(n,left,right,np.ones(len(left)),twist)
    hf = spin_hamiltonian(n,left,right,w,twist)
    eps, modes = eigh(h)
    occ = modes[:, eps < 0]
    c = occ @ occ.conj().T
    a = h @ hf - hf @ h
    dc = a @ c - c @ a
    ferm = np.vdot(hf,dc).real/norm

    # Independent band calculation on precisely the same finite torus and twist.
    kx = np.arange(length); ky = np.arange(length//2)
    grid = np.stack(np.meshgrid(kx, ky, ky, indexing="ij"), axis=-1).reshape(-1, 3)
    _, _, spectral_ferm = responses((2*np.pi*grid/length+twist) @ PORT.T, q, v, inertia)
    assert abs(ferm - spectral_ferm) < 1e-11
    # Independent phonon energy and price matrix elements with the same pin.
    phase = (2*np.pi*grid/length) @ PORT.T
    shift = q*PORT[:,0]
    d1, d2 = 2*np.sin(phase/2), 2*np.sin((shift-phase)/2)
    wa = np.sqrt(v/inertia*(np.sum(d1**2,axis=1)+mass**2))
    wb = np.sqrt(v/inertia*(np.sum(d2**2,axis=1)+mass**2))
    root = np.sqrt(wa*wb)
    pel = np.sum(d1*d2*np.cos(shift/2),axis=1)
    ve = -(root + v/inertia*(pel-mass**2)/root)/2
    vc = pel/(8*inertia*root)
    assert abs(fram - np.mean((wa+wb)*ve**2)) < 1e-11
    assert abs(dcos - np.mean((wa+wb)*ve*vc)) < 1e-11

    # Fixed periodic material balls probe charge identity. Their weights come
    # from the low-energy cone; their radii and centres do not use entropies.
    radius_list = (1.85, 2.35, 2.95)
    distance = np.linalg.norm((xyz + length//2)%length-length//2,axis=1)
    step = 1e-4
    plus, minus = expm(step*m), expm(-step*m)
    cp = expm(step*a) @ occ
    cm = expm(-step*a) @ occ
    rows = []
    for radius in radius_list:
        take = distance < radius
        ix = np.ix_(take,take)
        select = np.flatnonzero(np.repeat(take,4))
        ib = np.ix_(select,select)
        kf = frame_modular(x[ix],p[ix],dx[ix],dp[ix])
        km = fermion_modular(c[ib],dc[ib])
        kg_frame = (frame_entropy((plus @ x @ plus.T)[ix],(minus.T @ p @ minus)[ix]) -
                    frame_entropy((minus @ x @ minus.T)[ix],(plus.T @ p @ plus)[ix]))/(2*step)
        kg_ferm = (fermion_entropy(cp[select] @ cp[select].conj().T) -
                   fermion_entropy(cm[select] @ cm[select].conj().T))/(2*step)
        assert abs(kf-kg_frame) < 1e-5
        assert abs(km-kg_ferm) < 1e-5
        lapse = np.maximum(radius**2-distance**2,0)/(2*radius)
        hw = spin_hamiltonian(n,left,right,(lapse[left]+lapse[right])/2,twist)
        bframe = 2*np.pi/J * lapse @ frame_energy
        bferm = 2*np.pi/J * np.vdot(hw, dc).real
        rows.append(dict(radius=radius,sites=int(take.sum()),
                         modular_frame=kf,modular_dirac_one=km,
                         modular_total=kf+flavors*km,bare_lapse_frame=bframe,
                         bare_lapse_dirac_one=bferm,bare_lapse_total=bframe+flavors*bferm,
                         entropy_difference_frame=kg_frame,entropy_difference_dirac_one=kg_ferm))
    return dict(period=length,pin_mass=mass,flavors=flavors,price_cosine=dcos,
                energy_frame=fram,energy_matter_one=ferm,regions=rows)


def main():
    load = np.linalg.norm(band(quadrature(48)), axis=1).mean()/2
    records = [run(length, mass, load) for length, mass in ((8,.10),(8,.035),(10,.035))]
    for r in records:
        print(r['period'],r['pin_mass'],[(s['sites'],round(s['modular_frame'],6),
                  round(s['modular_dirac_one'],6),round(s['bare_lapse_frame'],6),
                  round(s['bare_lapse_dirac_one'],6)) for s in r['regions']])
    Path(__file__).with_name("regions.json").write_text(json.dumps(records, indent=2)+"\n")


if __name__ == "__main__":
    with threadpool_limits(1):
        main()

