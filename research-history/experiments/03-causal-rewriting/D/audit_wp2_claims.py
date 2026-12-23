"""WP3D audit of WP2 mathematical claims.

(1) Quotient holonomy formula.  For unit spinors with overlaps <a|b> = r_ab e^{i alpha_ab}, the
    lifted chord |a - e^{i t} b| = sqrt(2 - 2 r cos(theta)), theta = t + alpha.  The three relative
    phases sum to the Bargmann phase Phi = arg(<a|b><b|c><c|a>) (= -Omega/2 for qubits, up to sign).
    Exact quotient price: delta_G = 1/2 min_{theta1+theta2+theta3 = Phi} sum_k sqrt(2 - 2 r_k cos theta_k).
    Small-triangle expansion (derived in WP3D): delta_G = per/2 + Phi^2 / (4 sum_k d_k / r_k) + ...,
    d_k = sqrt(2 - 2 r_k) the quotient distances; with r_k -> 1 this is per/2 + Omega^2/(16 per).
(2) Min-cut saturation for generic tensors (Cui-Freedman-Sattath-Stong-Minton): brute-force
    generic rank of small tensor networks vs D^{mincut}.
"""
import itertools
import json
import os

import numpy as np
from scipy.optimize import minimize_scalar, minimize

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(9)


def spinor(n):
    th, ph = np.arccos(np.clip(n[2], -1, 1)), np.arctan2(n[1], n[0])
    return np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])


def solid_angle(a, b, c):
    return 2 * np.arctan2(abs(a @ np.cross(b, c)), 1 + a @ b + b @ c + c @ a)


rows = []
for _ in range(200):
    eps = rng.uniform(0.02, 0.4)
    centre = rng.standard_normal(3); centre /= np.linalg.norm(centre)
    t1 = np.cross(centre, rng.standard_normal(3)); t1 /= np.linalg.norm(t1)
    t2 = np.cross(centre, t1)
    pts = []
    for _ in range(3):
        u = rng.uniform(-1, 1, 2) * eps
        p = centre + u[0] * t1 + u[1] * t2
        pts.append(p / np.linalg.norm(p))
    z = [spinor(p) for p in pts]
    ov = [np.vdot(z[0], z[1]), np.vdot(z[1], z[2]), np.vdot(z[2], z[0])]
    r = np.abs(ov)
    Phi = np.angle(ov[0] * ov[1] * ov[2])
    d = np.sqrt(np.clip(2 - 2 * r, 0, None))
    per = d.sum()

    def f(x):
        th = np.array([x[0], x[1], Phi - x[0] - x[1]])
        return 0.5 * np.sum(np.sqrt(np.clip(2 - 2 * r * np.cos(th), 0, None)))
    x0 = Phi * (d / r) / np.sum(d / r)
    exact = minimize(f, x0[:2], method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-15}).fun
    general = per / 2 + Phi ** 2 / (4 * np.sum(d / r))
    simple = per / 2 + solid_angle(*pts) ** 2 / (16 * per)
    excess = exact - per / 2
    if excess > 1e-12:
        rows.append((eps, abs(Phi) - solid_angle(*pts) / 2, excess, (general - per / 2) / excess, (simple - per / 2) / excess))
a = np.array(rows)
res = {"holonomy": {"n_triangles": len(a), "max|Phi| - Omega/2": float(np.max(np.abs(a[:, 1]))),
                    "general_formula/excess (median, min, max)": [float(np.median(a[:, 3])), float(a[:, 3].min()), float(a[:, 3].max())],
                    "Omega^2/(16 per)/excess (median, min, max)": [float(np.median(a[:, 4])), float(a[:, 4].min()), float(a[:, 4].max())],
                    "worst_relative_error_general_for_eps<0.1": float(np.max(np.abs(a[a[:, 0] < 0.1, 3] - 1))),
                    "worst_relative_error_simple_for_eps<0.1": float(np.max(np.abs(a[a[:, 0] < 0.1, 4] - 1)))}}
print(res["holonomy"])


# ---------------------------------------------------------------- (2) generic rank vs min-cut
def network_rank(D, edges, A, B, inner, trials=3):
    """Tensor network: vertices with open legs (A or B side, one leg of dim D each) and inner
    vertices; each edge carries dimension D; vertex tensors random.  Returns max rank of the
    map legs(A) -> legs(B) over random draws (= generic rank)."""
    verts = sorted(set(A) | set(B) | set(inner))
    best = 0
    for _ in range(trials):
        tens = {}
        for v in verts:
            inc = [e for e in edges if v in e]
            shape = [D] * len(inc) + ([D] if v in A or v in B else [])
            tens[v] = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
        # contract with einsum: label edges and open legs
        letters = iter("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
        elab = {e: next(letters) for e in edges}
        olab = {v: next(letters) for v in A + B}
        terms, ops = [], []
        for v in verts:
            inc = [e for e in edges if v in e]
            s = "".join(elab[e] for e in inc) + (olab[v] if v in olab else "")
            terms.append(s); ops.append(tens[v])
        outs = "".join(olab[v] for v in A + B)
        T = np.einsum(",".join(terms) + "->" + outs, *ops)
        M = T.reshape(D ** len(A), -1)
        s = np.linalg.svd(M, compute_uv=False)
        best = max(best, int((s > 1e-9 * s[0]).sum()))
    return best


# simple networks: (i) path A - x - B with a 2-edge bottleneck; (ii) a 'square' network
nets = {
    "square: A0,A1 | B0,B1 via 4 edges": ([("A0", "B0"), ("A0", "B1"), ("A1", "B0"), ("A1", "B1")], ["A0", "A1"], ["B0", "B1"], []),
    "bottleneck through inner vertex x": ([("A0", "x"), ("A1", "x"), ("x", "B0"), ("x", "B1")], ["A0", "A1"], ["B0", "B1"], ["x"]),
}
mc = {"square: A0,A1 | B0,B1 via 4 edges": 2, "bottleneck through inner vertex x": 2}
rk = {}
for D in (2, 3):
    for name, (E, A, B_, inner) in nets.items():
        r_ = network_rank(D, E, A, B_, inner)
        rk[f"{name}, D={D}"] = {"generic_rank": r_, "D^(mincut in open-leg units)": D ** min(mc[name], len(A))}
res["generic_rank_examples"] = rk
print(rk)
json.dump(res, open(os.path.join(OUT, "audit_wp2_claims.json"), "w"), indent=2)
