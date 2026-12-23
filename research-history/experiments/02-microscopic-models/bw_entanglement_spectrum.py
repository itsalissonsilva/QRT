"""Bisognano-Wichmann velocity from entanglement-spectrum (ES) matching.

Open chain, N = 16, A = first 8 sites.  BW/BCFT predicts K_A = (1/v) Ktilde + const with
Ktilde = sum_b s_b h_b, s_b = 2L (cos(pi x_b/L) - cos(pi x_c/L)) / sin(pi x_c/L), L = N+1,
x_b = bond position, x_c = l + 1/2.  Hence the ES gaps xi_k - xi_0 = (1/v) * (gaps of Ktilde).
v_BW is fitted on the lowest gaps; the quality of the match tests the BW structure itself.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "01-spectral-geometry"))
from sgeom import hamiltonians as hm  # noqa: E402
from sgeom import quantum as qm  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")


def chain_J(N, J2=0.0):
    J = np.zeros((N, N))
    for i in range(N - 1):
        J[i, i + 1] = J[i + 1, i] = 1.0
    if J2:
        for i in range(N - 2):
            J[i, i + 2] = J[i + 2, i] = J2
    return J


def bw(N, Delta, J2, ell, n_gaps=10):
    J = chain_J(N, J2)
    E0, psi, gap = qm.ground_state(hm.xxz_hamiltonian(J, Delta))
    rho = qm.reduced_dm(psi, N, list(range(ell)))
    p = np.sort(np.linalg.eigvalsh(rho))[::-1]
    xi = -np.log(p[p > 1e-14])
    L = N + 1
    xc = ell + 0.5
    Kt = np.zeros((2 ** ell, 2 ** ell))
    for i in range(ell - 1):
        for j in range(i + 1, ell):
            if J[i, j] == 0:
                continue
            xb = (i + j) / 2 + 1  # 1-based bond centre
            s = 2 * L * (np.cos(np.pi * xb / L) - np.cos(np.pi * xc / L)) / np.sin(np.pi * xc / L)
            Jm = np.zeros((ell, ell)); Jm[i, j] = Jm[j, i] = J[i, j] * s
            Kt += hm.xxz_hamiltonian(Jm, Delta, sparse=False)
    ek = np.sort(np.linalg.eigvalsh(Kt))
    g_es = xi[1:n_gaps + 1] - xi[0]
    g_bw = ek[1:n_gaps + 1] - ek[0]
    inv_v = float(g_es @ g_bw / (g_bw @ g_bw))
    rel = float(np.linalg.norm(g_es - inv_v * g_bw) / np.linalg.norm(g_es))
    return {"v_BW_ES": 1 / inv_v, "ES_gap_match_rel_err": rel,
            "ES_gaps": g_es.round(4).tolist(), "BW_gaps_scaled": (inv_v * g_bw).round(4).tolist()}


res = {}
for name, (Delta, J2) in {"XX (Delta=0)": (0.0, 0.0), "XXZ (Delta=0.5)": (0.5, 0.0),
                          "XXZ + J2=0.15": (0.5, 0.15)}.items():
    res[name] = {"N16_l8": bw(16, Delta, J2, 8), "N14_l7": bw(14, Delta, J2, 7)}
    print(name, {k: (v["v_BW_ES"], v["ES_gap_match_rel_err"]) for k, v in res[name].items()}, flush=True)
json.dump(res, open(os.path.join(OUT, "bw_entanglement_spectrum.json"), "w"), indent=2)
