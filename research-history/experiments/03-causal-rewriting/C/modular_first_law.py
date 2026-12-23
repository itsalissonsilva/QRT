"""WP3C-C3/C5: modular flow beyond entanglement-spectrum gaps (critical XXZ benchmark).

Open chain N = 14, A = first 7 sites... and N = 16, A = 8.  BW/BCFT ansatz
    K_BW = (1/v) sum_b s_b h_b + c,  s_b = 2L (cos(pi x_b/L) - cos(pi x_c/L)) / sin(pi x_c/L)
with v fitted from entanglement-spectrum gaps (as in WP2).  Tests:
  1. full-state agreement: trace distance and fidelity between rho_A and rho_BW
  2. modular evolution of observables: C(s) = tr(rho sigma_s(Z_i) Z_j), sigma_s(O) = rho^{is} O rho^{-is},
     exact vs BW
  3. entanglement first law with the LOCAL modular Hamiltonian (microscopic Clausius relation):
     delta S versus delta<K_BW> = (1/v) sum_b s_b delta<h_b> for (a) mixing in an excited state,
     (b) a local energy-density excitation; ratio -> 1 as eta -> 0 would mean
     delta S = delta Q / T_local with the Unruh-type profile T(x) = 1/beta(x).
"""
import json
import os
import sys

import numpy as np
import scipy.sparse.linalg as sla
from scipy.linalg import expm, logm, sqrtm

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "01-spectral-geometry"))
from sgeom import hamiltonians as hm  # noqa: E402
from sgeom import quantum as qm  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)


def chain(N):
    J = np.zeros((N, N))
    for i in range(N - 1):
        J[i, i + 1] = J[i + 1, i] = 1.0
    return J


def bond(n, i, Delta):
    Jm = np.zeros((n, n)); Jm[i, i + 1] = Jm[i + 1, i] = 1.0
    return hm.xxz_hamiltonian(Jm, Delta, sparse=False)


def ktilde(ell, N, Delta):
    L = N + 1
    xc = ell + 0.5
    K = np.zeros((2 ** ell, 2 ** ell))
    s = []
    for i in range(ell - 1):
        xb = i + 1.5
        sb = 2 * L * (np.cos(np.pi * xb / L) - np.cos(np.pi * xc / L)) / np.sin(np.pi * xc / L)
        s.append(sb)
        K += sb * bond(ell, i, Delta)
    return K, np.array(s)


def vn(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-15]
    return float(-(w * np.log(w)).sum())


res = {}
for N, Delta in ((14, 0.0), (14, 0.5), (16, 0.5)):
    ell = N // 2
    H = hm.xxz_hamiltonian(chain(N), Delta)
    w, V = sla.eigsh(H, k=6, which="SA", tol=1e-12)
    o = np.argsort(w); w, V = w[o], V[:, o]
    psi0 = V[:, 0]
    rho = qm.reduced_dm(psi0, N, list(range(ell)))
    Kt, s = ktilde(ell, N, Delta)
    p = np.sort(np.linalg.eigvalsh(rho))[::-1]
    xi = -np.log(p[p > 1e-14])
    ek = np.sort(np.linalg.eigvalsh(Kt))
    g_es, g_bw = xi[1:11] - xi[0], ek[1:11] - ek[0]
    inv_v = float(g_es @ g_bw / (g_bw @ g_bw))
    Kbw = inv_v * Kt
    rbw = expm(-Kbw); rbw /= np.trace(rbw)
    # 1. full-state agreement
    td = 0.5 * np.abs(np.linalg.eigvalsh(rho - rbw)).sum()
    sr = sqrtm(rho)
    fid = float(np.real(np.trace(sqrtm(sr @ rbw @ sr))) ** 2)
    out = {"v_BW": 1 / inv_v, "trace_distance(rho, rho_BW)": float(td), "fidelity": fid}
    # 2. modular evolution of observables
    Z = lambda i: np.diag([1.0 if not (k >> (ell - 1 - i)) & 1 else -1.0 for k in range(2 ** ell)])  # noqa: E731
    Oi, Oj = Z(ell - 2), Z(ell - 4)
    w1, U1 = np.linalg.eigh(rho); w1 = np.clip(w1, 1e-300, None)
    w2, U2 = np.linalg.eigh(rbw); w2 = np.clip(w2, 1e-300, None)
    errs = []
    for sm in (0.05, 0.1, 0.2, 0.4):
        def flow(w_, U_, O):
            D = np.exp(1j * sm * np.log(w_))
            return U_ @ (D[:, None] * (U_.conj().T @ O @ U_) * np.conj(D)[None, :]) @ U_.conj().T
        ce = np.trace(rho @ flow(w1, U1, Oi) @ Oj)
        cb = np.trace(rbw @ flow(w2, U2, Oi) @ Oj)
        errs.append({"s": sm, "exact": complex(ce).real, "BW": complex(cb).real, "abs_diff": float(abs(ce - cb))})
    out["modular_flow_correlator"] = errs
    # 3. first law / Clausius at exact first order: delta rho1 = d/d eta rho_A(eta) at eta = 0
    Sz = np.array([sum(1 - 2 * ((k >> (N - 1 - i)) & 1) for i in range(N)) for k in range(2 ** N)], float)
    sz = [float(np.vdot(V[:, k], Sz * V[:, k]).real) for k in range(V.shape[1])]
    k1 = next(k for k in range(1, V.shape[1]) if abs(sz[k] - sz[0]) < 1e-6)
    psi1 = V[:, k1]
    k0 = ell // 2
    Jm = np.zeros((N, N)); Jm[k0, k0 + 1] = Jm[k0 + 1, k0] = 1.0
    hloc = hm.xxz_hamiltonian(Jm, Delta)
    pw, pU = np.linalg.eigh(rho)
    logr = pU @ np.diag(np.log(np.clip(pw, 1e-300, None))) @ pU.conj().T
    fl = {}
    for label, dpsi in (("mix in first excited state (same Sz)", psi1),
                        ("local bond-energy excitation inside A", hloc @ psi0 - np.vdot(psi0, hloc @ psi0) * psi0)):
        T0 = psi0.reshape(2 ** ell, -1); T1 = dpsi.reshape(2 ** ell, -1)
        drho = T1 @ T0.conj().T + T0 @ T1.conj().T
        dS1 = float(-np.real(np.trace(drho @ logr)))
        dKbw = float(np.real(np.trace(drho @ Kbw)))
        fl[label] = {"dS_first_order": dS1, "d<K_BW>": dKbw, "ratio": dS1 / dKbw if abs(dKbw) > 1e-14 else None,
                     "weight_of_drho_on_p<1e-8": float(np.linalg.norm(pU[:, pw < 1e-8].conj().T @ drho @ pU) / np.linalg.norm(drho))}
    out["first_law"] = fl
    res[f"N={N}, Delta={Delta}"] = out
    print(N, Delta, json.dumps({k: v for k, v in out.items() if k != "first_law"})[:500], flush=True)
    for lab, r in fl.items():
        print("   ", lab, r)
json.dump(res, open(os.path.join(OUT, "modular_first_law.json"), "w"), indent=2, default=float)
