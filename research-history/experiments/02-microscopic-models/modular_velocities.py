"""Probe 6: emergent Lorentzian structure from collective and modular data.

Open / periodic XXZ chains (H = sum J (XX+YY+Delta ZZ) [+ J2 next-nearest]).  Velocities:
  v_CFT : ground-state energy finite-size scaling, periodic chains, E0/N = e - pi c v/(6 N^2), c = 1
  v_BW  : Bisognano-Wichmann fit of the half-chain entanglement Hamiltonian of an open chain,
          K_A ~ c + sum_b beta_b h_b with BCFT profile beta(x) = (2L/v)(cos(pi x/L)-cos(pi x_c/L))/sin(pi x_c/L)
  v_OTOC(inf T) and v_OTOC(GS): front speeds of squared commutators of Z's
  v_Bethe: exact XXZ low-energy velocity (pi/2)(sin g / g) * 4J, Delta = cos g  (only J2 = 0)
Universality test: does one velocity govern modular flow, collective modes and propagation?
"""
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "01-spectral-geometry"))
from sgeom import hamiltonians as hm  # noqa: E402
from sgeom import quantum as qm  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)


def chain_J(N, periodic, J2=0.0):
    J = np.zeros((N, N))
    for i in range(N - (0 if periodic else 1)):
        J[i, (i + 1) % N] = J[(i + 1) % N, i] = 1.0
    if J2:
        for i in range(N - (0 if periodic else 2)):
            J[i, (i + 2) % N] = J[(i + 2) % N, i] = J2
    return J


def e0(N, Delta, J2):
    H = hm.xxz_hamiltonian(chain_J(N, True, J2), Delta)
    w = sla.eigsh(H, k=1, which="SA", tol=1e-12)[0]
    return float(w[0])


def v_cft(Delta, J2, Ns=(8, 10, 12, 14, 16, 18)):
    E = np.array([e0(N, Delta, J2) / N for N in Ns])
    Ns = np.array(Ns, float)
    # fit E/N = e + a/N^2 + b/N^4
    X = np.c_[np.ones_like(Ns), 1 / Ns ** 2, 1 / Ns ** 4]
    coef = np.linalg.lstsq(X, E, rcond=None)[0]
    return float(-6 * coef[1] / np.pi)


def bond_op(N, i, j, Delta):
    Jm = np.zeros((N, N)); Jm[i, j] = Jm[j, i] = 1.0
    return hm.xxz_hamiltonian(Jm, Delta, sparse=False)


def v_bw(N, Delta, J2, ell=None):
    ell = ell or N // 2
    J = chain_J(N, False, J2)
    H = hm.xxz_hamiltonian(J, Delta)
    E0, psi, gap = qm.ground_state(H)
    rho = qm.reduced_dm(psi, N, list(range(ell)))
    p, U = np.linalg.eigh(rho)
    keep = p > 1e-7
    Uk, pk = U[:, keep], p[keep]
    Kt = np.diag(-np.log(pk))
    bonds = [(i, i + 1) for i in range(ell - 1)]
    if J2:
        bonds += [(i, i + 2) for i in range(ell - 2)]
    feats = []
    for (i, j) in bonds:
        hb = bond_op(ell, i, j, Delta) * J[i, j]
        feats.append(Uk.conj().T @ hb @ Uk)
    feats.append(np.eye(keep.sum()))
    F = np.stack([f.ravel() for f in feats], axis=1)
    y = Kt.ravel()
    Fr = np.r_[F.real, F.imag]; yr = np.r_[y.real, y.imag]
    coef, *_ = np.linalg.lstsq(Fr, yr, rcond=None)
    fit_rel = float(np.linalg.norm(Fr @ coef - yr) / np.linalg.norm(yr - yr.mean()))
    beta = coef[:len(bonds)]
    # BCFT shape for nearest-neighbour bonds; positions x = j + 1/2 in units with sites 1..N, L = N+1
    L = N + 1
    xc = ell + 0.5
    nn = [(k, b) for k, b in enumerate(bonds) if b[1] - b[0] == 1]
    xs = np.array([b[0] + 1.5 for _, b in nn])  # bond between sites b0+1 and b0+2 (1-based)
    shape = (2 * L) * (np.cos(np.pi * xs / L) - np.cos(np.pi * xc / L)) / np.sin(np.pi * xc / L)
    bnn = np.array([beta[k] for k, _ in nn])
    inv_v = float(shape @ bnn / (shape @ shape))
    shape_r2 = float(1 - np.sum((bnn - inv_v * shape) ** 2) / np.sum((bnn - bnn.mean()) ** 2))
    return {"v_BW": 1 / inv_v, "BW_shape_R2": shape_r2, "K_fit_rel_resid": fit_rel,
            "beta_nn": bnn.tolist(), "bcft_shape_scaled": (inv_v * shape).tolist()}


_EIG = {}


def _eig(N, Delta, J2):
    key = (N, Delta, J2)
    if key not in _EIG:
        H = hm.xxz_hamiltonian(chain_J(N, False, J2), Delta)
        _EIG[key] = np.linalg.eigh(H.toarray())
    return _EIG[key]


def otoc_front(N, Delta, J2, state="inf", eps_frac=0.2):
    """Squared commutator row C(t, i0, j) = <r| |[Z_i0(t), Z_j]|^2 |r>, only for the centre i0.
    state='inf': average over 2 Haar-random r (infinite temperature); 'gs': r = ground state."""
    E, V = _eig(N, Delta, J2)
    Vh = V.conj().T
    times = np.linspace(0, 3.0, 151)
    i0 = N // 2 - 1
    zd = np.stack([np.asarray(hm.pauli_on(N, i, "Z").diagonal()).real for i in range(N)], axis=1)
    rng = np.random.default_rng(3)
    if state == "inf":
        vecs = []
        for _ in range(2):
            r = rng.standard_normal(len(E)) + 1j * rng.standard_normal(len(E))
            vecs.append(r / np.linalg.norm(r))
    else:
        vecs = [V[:, 0].astype(complex)]
    C = np.zeros((len(times), N, N))
    for r in vecs:
        R = np.concatenate([r[:, None], zd * r[:, None]], axis=1)  # r, Z_1 r, ..., Z_N r
        Rt = Vh @ R
        for ti, t in enumerate(times):
            ph = np.exp(-1j * E * t)[:, None]
            UR = V @ (ph * Rt)
            Oi_t_R = V @ (np.conj(ph) * (Vh @ (zd[:, [i0]] * UR)))  # Z_i0(t) applied to columns
            a = Oi_t_R[:, 1:]
            b = zd * Oi_t_R[:, [0]]
            C[ti, i0] += (np.abs(a - b) ** 2).sum(axis=0)
    C /= len(vecs)
    sat = C[-30:, i0, :].mean()
    tau = qm.arrival_times(C, times, eps_frac * max(sat, 1e-9))[i0]
    js = [j for j in range(N) if j != i0 and abs(j - i0) >= 2 and np.isfinite(tau[j])]
    dj = np.array([abs(j - i0) for j in js], float)
    tj = np.array([tau[j] for j in js])
    slope = np.polyfit(dj, tj, 1)[0]
    return float(1 / slope), {int(j): float(tau[j]) for j in js}


models = {"XX (Delta=0)": (0.0, 0.0), "XXZ (Delta=0.5)": (0.5, 0.0), "XXZ + J2=0.15": (0.5, 0.15)}
res = {}
for name, (Delta, J2) in models.items():
    r = {}
    r["v_CFT(E0 scaling)"] = v_cft(Delta, J2)
    print("  ", name, "v_CFT done", flush=True)
    bw = v_bw(14, Delta, J2)
    r.update(bw)
    print("  ", name, "BW done", flush=True)
    r["v_OTOC(inf T)"], r["tau_inf"] = otoc_front(12, Delta, J2, "inf")
    r["v_OTOC(GS)"], r["tau_gs"] = otoc_front(12, Delta, J2, "gs")
    _EIG.clear()
    if J2 == 0:
        g = np.arccos(Delta)
        r["v_Bethe"] = float((np.pi / 2) * np.sin(g) / g * 4)
    res[name] = r
    print(name, {k: (round(v, 3) if isinstance(v, float) else "...") for k, v in r.items()}, flush=True)
json.dump(res, open(os.path.join(OUT, "modular_velocities.json"), "w"), indent=2)
