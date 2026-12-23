"""WP4B-B3 / WP4D-D3: relational (Page-Wootters) clocks and matter-dependent clock rates.

Relational dynamics: a reference clock R (ideal, uncoupled; the 'distant observer') defines the
conditional time t of the remaining degrees of freedom (Page-Wootters / trinity of relational
dynamics): psi(t) = e^{-i H_rest t} psi(0).  We check the global-constraint formulation on a small
uncoupled example, then study probe clocks C (three different MECHANISMS) coupled to quantum
matter M (three SPECIES), with two coupling classes:
  universal ('redshift'):  H_rest = H_C (1 + kappa H_M) + H_M
  mechanism-specific:      H_rest = H_C + lambda H_M (x) O_C + H_M   (O_C = clock 'position' operator)
Clock reading tau(t): maximum of the covariant time POVM |<tau|psi_C(t)>|^2 (tau grid).
Rate r = d tau / d t.  Geometric time dilation requires r to depend only on the matter energy and
the coupling location, not on the clock mechanism or the matter species.
"""
import json
import os

import numpy as np
from scipy.linalg import expm

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
N = 24


def clock(kind):
    n = np.arange(N)
    if kind == "uniform ladder":
        E = n * 1.0
    elif kind == "anharmonic":
        E = n * 1.0 + 0.02 * n ** 2
    elif kind == "spin precession (j=23/2, shifted)":
        E = (n - (N - 1) / 2) * 1.0 + 0.0
    H = np.diag(E)
    O = np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)  # 'position-like' tridiagonal op
    psi0 = np.ones(N) / np.sqrt(N)                                # tau = 0 time state
    return H, O, psi0, E


def matter(kind, E):
    if kind == "qubit eigenstate":
        H = np.diag([0.0, E]); s = np.array([0.0, 1.0])
    elif kind == "qubit superposition":
        H = np.diag([0.0, 2 * E]); s = np.array([1.0, 1.0]) / np.sqrt(2)   # mean energy E
    elif kind == "oscillator coherent state":
        M = 12; w = 0.25
        H = np.diag(w * np.arange(M))
        alpha2 = E / w
        from math import factorial
        s = np.array([np.exp(-alpha2 / 2) * alpha2 ** (k / 2) / np.sqrt(factorial(k)) for k in range(M)])
        s /= np.linalg.norm(s)
    return H, s


def reading(psi_c_rho, E, taus):
    """argmax_tau <tau| rho_C |tau>, |tau> = sum_n e^{-i E_n tau}|n>/sqrt(N)."""
    Tm = np.exp(-1j * np.outer(taus, E)) / np.sqrt(N)
    prob = np.real(np.einsum("tn,nm,tm->t", Tm.conj(), psi_c_rho, Tm))
    k = np.argmax(prob)
    return taus[k], prob[k] * N  # (reading, peak visibility normalised to 1 for a pure time state)


def run(ckind, mkind, coupling, strength, Em):
    Hc, Oc, c0, Ec = clock(ckind)
    Hm, m0 = matter(mkind, Em)
    Ic, Im = np.eye(N), np.eye(len(m0))
    if coupling == "universal":
        H = np.kron(Hc, Im + strength * Hm) + np.kron(Ic, Hm)
    else:
        H = np.kron(Hc, Im) + strength * np.kron(Oc, Hm) + np.kron(Ic, Hm)
    psi0 = np.kron(c0, m0)
    ts = np.linspace(0, 1.5, 16)
    taus = np.linspace(-0.5, 3.0, 1400)
    reads, vis = [], []
    w, V = np.linalg.eigh(H)
    for t in ts:
        psi = V @ (np.exp(-1j * w * t) * (V.conj().T @ psi0))
        P = psi.reshape(N, len(m0))
        rhoC = P @ P.conj().T
        r, v = reading(rhoC, Ec, taus)
        reads.append(r); vis.append(v)
    rate = float(np.polyfit(ts, reads, 1)[0])
    return rate, float(np.min(vis))


res = {}
# 0. Page-Wootters constraint check (uncoupled, integer spectra): conditional states = Schroedinger
Hc, _, _, _ = clock("uniform ladder")
Hs = np.diag([-3.0, -7.0])
ker = [np.kron(np.eye(N)[n], np.eye(2)[k]) for n in range(N) for k in range(2) if n + Hs[k, k] == 0]
Psi = (ker[0] * 0.6 + ker[1] * 0.8)
psi_s0 = np.array([0.6, 0.8])
dev = 0
for t in np.linspace(0, 2, 9):
    tau_state = np.exp(-1j * np.arange(N) * t)            # <t| = sum_n e^{+i n t}<n|  (conjugated below)
    cond = np.einsum("n,nk->k", tau_state.conj(), Psi.reshape(N, 2))
    pred = np.exp(-1j * np.diag(Hs) * t) * psi_s0
    dev = max(dev, abs(abs(np.vdot(cond / np.linalg.norm(cond), pred)) - 1))
res["page_wootters_conditional_vs_schroedinger_max_infidelity"] = float(dev)

clocks = ["uniform ladder", "anharmonic", "spin precession (j=23/2, shifted)"]
mats = ["qubit eigenstate", "qubit superposition", "oscillator coherent state"]
for coupling, s in (("universal", 0.05), ("mechanism-specific", 0.15)):
    tab = {}
    for E in (0.0, 1.0, 2.0):
        for ck in clocks:
            for mk in mats:
                r, v = run(ck, mk, coupling, s, E)
                tab[f"E={E} | {ck} | {mk}"] = {"rate": r, "min_visibility": v}
    rates = np.array([[tab[f"E={E} | {ck} | {mk}"]["rate"] for ck in clocks for mk in mats] for E in (0.0, 1.0, 2.0)])
    res[coupling] = {"table": tab,
                     "rate_spread_across_clocks_and_species_at_E=2": float(rates[2].max() - rates[2].min()),
                     "mean_rate_vs_E": rates.mean(1).round(4).tolist(),
                     "prediction_1+kappa*E (universal)": [1 + s * E for E in (0.0, 1.0, 2.0)]}
    print(coupling, "mean rate vs E", rates.mean(1).round(4), "spread@E=2", round(res[coupling]["rate_spread_across_clocks_and_species_at_E=2"], 4), flush=True)
print("PW check", res["page_wootters_conditional_vs_schroedinger_max_infidelity"])
json.dump(res, open(os.path.join(OUT, "relational_clocks.json"), "w"), indent=2)
