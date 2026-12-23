"""WP4B-B2: do two nested algebras and a state generate spacetime symmetries?

Exact half-sided modular inclusions (HSMI) need type III_1 factors; nothing nontrivial exists in
finite dimensions.  Elementary finite-dimensional no-go: if Delta^{it} P Delta^{-it} = e^{-2 pi t} P
with P Hermitian, then spec(P) = e^{-2 pi t} spec(P) for all t, so P = 0.  We therefore test a
CONTROLLED SCALING: quasi-free fermion states on rings of L sites, algebras of two intervals
sharing an endpoint, M = A(I) contains N = A(J).

Single-particle formalism (pure Gaussian state with occupied-mode projector C):
  k_R = log((1 - C_R)/C_R) on R,  kappa_R = k_R (+) (-k_{R'}),  log Delta_R = -dGamma(kappa_R);
  modular flow on fields: Ad Delta_R^{it} : psi -> e^{i t kappa_R} psi.
  p := (kappa_M - kappa_N)/(2 pi)  so that  P = (log Delta_N - log Delta_M)/(2 pi) = dGamma(p).
Facts that hold for EVERY pure quasi-free state and every inclusion (verified, not discriminating):
  [p, C] = 0 (vacuum invariance) and the positive sign structure of P.
Discriminating test = Araki-Zsido/Wiesbrock relation (3):  Delta_N^{-it} Delta_M^{it} = U(1 - e^{2 pi t}),
  on fields:  w(t) := e^{i t kappa_M} e^{-i t kappa_N}  =?  e^{-i (1 - e^{s 2 pi t}) p},  s = +/-1,
and commutativity of the w(t) (translations commute).  Residuals in normalised Frobenius norm.
Systems: chiral lattice fermion (SLAC, one chirality), XX chain (Dirac, two chiralities),
gapped dimerized chain, random Gaussian state (no Hamiltonian, no geometry).
"""
import json
import os

import numpy as np
from scipy.linalg import expm

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(4)


def hamiltonian(kind, L):
    ks = 2 * np.pi * (np.arange(L) - L / 2 + 0.5) / L  # antiperiodic, no k = 0
    F = np.exp(1j * np.outer(np.arange(L), ks)) / np.sqrt(L)
    if kind == "chiral (SLAC)":
        return (F * ks) @ F.conj().T
    if kind == "XX chain (Dirac)":
        return (F * (-2 * np.cos(ks))) @ F.conj().T
    if kind == "gapped dimerized":
        h = np.zeros((L, L))
        for i in range(L):
            t = 1.0 if i % 2 == 0 else 0.5
            j = (i + 1) % L
            h[i, j] = h[j, i] = -t * (-1 if j == 0 else 1)
        return h.astype(complex)
    A = rng.standard_normal((L, L)) + 1j * rng.standard_normal((L, L))
    return (A + A.conj().T) / 2


def kappa(C, R):
    L = C.shape[0]
    Rc = np.setdiff1d(np.arange(L), R)
    out = np.zeros((L, L), complex)
    for reg, sgn in ((R, 1.0), (Rc, -1.0)):
        w, U = np.linalg.eigh(C[np.ix_(reg, reg)])
        w = np.clip(w.real, 1e-14, 1 - 1e-14)
        out[np.ix_(reg, reg)] = sgn * (U * np.log((1 - w) / w)) @ U.conj().T
    return out


def fro(A):
    return np.linalg.norm(A) / np.sqrt(A.shape[0])


def analyse(kind, L, a_frac=0.125, band=0.5):
    """Relation (3) tested on smooth low-energy wave packets f (the UV modes of kappa, which are
    clipped on the lattice, then play no role).  Scale-free ratio
        R(t) = || (w(t) - e^{-i(1-e^{s 2 pi t}) p}) f || / || (w(t) - 1) f ||,
    minimised over the orientation s; HSMI (continuum) predicts R -> 0."""
    h = hamiltonian(kind, L)
    eps, V = np.linalg.eigh(h)
    C = V[:, eps < 0] @ V[:, eps < 0].conj().T
    I = np.arange(0, L // 2)
    J = np.arange(int(a_frac * L), L // 2)
    kM, kN = kappa(C, I), kappa(C, J)
    p = (kM - kN) / (2 * np.pi)
    if kind == "random Gaussian state":
        low = V[:, np.argsort(np.abs(eps))[: max(6, L // 10)]]
    else:
        low = V[:, np.abs(eps) < band]
    Pl = low @ low.conj().T
    xs = np.arange(L)
    fs = []
    for x0 in np.linspace(0.05 * L, 0.95 * L, 9):
        g = np.exp(-0.5 * ((xs - x0) / (L / 14)) ** 2).astype(complex)
        f = Pl @ g
        if np.linalg.norm(f) > 1e-8:
            fs.append(f / np.linalg.norm(f))
    F = np.array(fs).T
    out = {"L": L, "n_packets": F.shape[1]}
    rel = {}
    for t in (0.005, 0.01, 0.02, 0.04):
        w = expm(1j * t * kM) @ expm(-1j * t * kN)
        dw = np.linalg.norm((w - np.eye(L)) @ F)
        r = {s: float(np.linalg.norm((w - expm(-1j * (1 - np.exp(s * 2 * np.pi * t)) * p)) @ F) / dw) for s in (+1, -1)}
        best = min(r, key=r.get)
        rel[f"t={t}"] = {"sign": best, "R": r[best], "R_other_sign": r[-best]}
    out["relation3_on_packets"] = rel
    return out


res = {}
for kind in ("chiral (SLAC)", "XX chain (Dirac)", "gapped dimerized", "random Gaussian state"):
    res[kind] = {}
    for L in (64, 128, 256, 512):
        r = analyse(kind, L)
        res[kind][str(L)] = r
        print(kind, L, {k: (v["sign"], round(v["R"], 4), round(v["R_other_sign"], 3)) for k, v in r["relation3_on_packets"].items()}, flush=True)
json.dump(res, open(os.path.join(OUT, "modular_inclusion.json"), "w"), indent=2)
