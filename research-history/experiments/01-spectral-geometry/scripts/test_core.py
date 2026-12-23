"""Sanity checks for the core library (run: python -I scripts/test_core.py from research-history/experiments/01-spectral-geometry/)."""
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sgeom.meanwidth import mean_width, embed_metric  # noqa: E402
from sgeom import network_price as npz  # noqa: E402
from sgeom.metrics import cat0_four_point  # noqa: E402
from sgeom.behrend import verify_cycle_restriction  # noqa: E402

rng = np.random.default_rng(1)
ok = True


def check(name, val, ref, tol=1e-6):
    global ok
    good = abs(val - ref) <= tol * max(1, abs(ref))
    ok &= good
    print(f"[{'ok' if good else 'FAIL'}] {name}: {val:.6f} (ref {ref:.6f})")


# ---- mean width
check("W segment", mean_width(np.array([[0, 0, 0], [3, 4, 0]])), 5.0)
tri = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
check("W equilateral", mean_width(tri), 1.5)
check("W unit square", mean_width(np.array([[0, 0], [1, 0], [1, 1], [0, 1]])), 2.0)
tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8)  # edge 1
Wtet = 6 * (np.pi - np.arccos(1 / 3)) / (2 * np.pi)
check("W regular tetrahedron", mean_width(tet), Wtet)
cube = np.array(list(itertools.product([0, 1], repeat=3)), float)
check("W unit cube", mean_width(cube), 3.0)
P = rng.standard_normal((9, 3))
w_ex = mean_width(P)
w_mc, err = mean_width(P, method="mc", n_samples=2_000_000, return_error=True)
check("W random 3D exact vs MC", w_ex, w_mc, tol=5 * err / w_mc)

# ---- network prices
D = lambda X: np.linalg.norm(X[:, None] - X[None], axis=-1)  # noqa: E731
check("cutLP triangle = per/2", npz.cut_lp(D(tri)), 1.5)
ctr = np.vstack([tri, tri.mean(0)])
check("cutLP equilateral+centre", npz.cut_lp(D(ctr)), 1.5 + (1 / np.sqrt(3) - 0.5) * 1)  # 1.5774
check("TSP/2 equilateral+centre", npz.tsp_length(D(ctr)) / 2, (2 + 2 / np.sqrt(3)) / 2)
check("cutLP regular tetrahedron", npz.cut_lp(D(tet)), 2.0)
check("cutLP square", npz.cut_lp(D(np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float))), 2.0)

# parsimonious property: cutLP = HK/2 on random metrics; HK = TSP for k <= 5
gap_counts = {}
for k in range(3, 8):
    n_gap = 0
    for trial in range(60 if k <= 6 else 20):
        X = rng.random((k, rng.integers(2, 5)))
        M = D(X) if trial % 2 == 0 else npz.shortest_path_metric(rng.random((k, k)) + rng.random((k, k)).T)
        M = (M + M.T) / 2
        np.fill_diagonal(M, 0)
        c = npz.cut_lp(M)
        hk = npz.held_karp_lp(M)
        tsp = npz.tsp_length(M)
        if abs(2 * c - hk) > 1e-7 * hk:
            ok = False
            print(f"[FAIL] parsimonious k={k}: cutLP={c} HK/2={hk/2}")
        if tsp - hk > 1e-7 * tsp:
            n_gap += 1
    gap_counts[k] = n_gap
print("[info] # random instances with HK < TSP, by k:", gap_counts)
ok &= gap_counts[3] == gap_counts[4] == gap_counts[5] == 0

# cut LP with relay nodes == cut LP on terminal metric closure
L = np.full((9, 9), np.inf)
np.fill_diagonal(L, 0)
for i, j in itertools.combinations(range(9), 2):
    if rng.random() < 0.45:
        L[i, j] = L[j, i] = rng.random() + 0.1
Dsp = npz.shortest_path_metric(L)
if np.isfinite(Dsp).all():
    S = [0, 3, 5, 8]
    check("cutLP relay graph vs closure", npz.cut_lp_graph(L, S), npz.cut_lp(Dsp, S))

# 3 terminals in random relay networks: cut LP = half perimeter of the shortest-path triangle
worst = 0.0
for trial in range(40):
    n = 8
    L = np.full((n, n), np.inf)
    np.fill_diagonal(L, 0)
    for i, j in itertools.combinations(range(n), 2):
        if rng.random() < 0.4:
            L[i, j] = L[j, i] = rng.random() + 0.05
    Dsp = npz.shortest_path_metric(L)
    if not np.isfinite(Dsp).all():
        continue
    S = list(rng.choice(n, 3, replace=False))
    half_per = (Dsp[S[0], S[1]] + Dsp[S[1], S[2]] + Dsp[S[0], S[2]]) / 2
    worst = max(worst, abs(npz.cut_lp_graph(L, S) - half_per) / half_per)
check("3 terminals in relay networks: cutLP = half perimeter (worst rel. dev.)", worst, 0.0)

# ---- four-point inequality: Euclidean passes, Manhattan square fails
sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
print("[info] CAT(0) Euclidean square:", cat0_four_point(D(sq)))
man = np.abs(sq[:, None] - sq[None]).sum(-1)
print("[info] CAT(0) Manhattan square:", cat0_four_point(man))
ok &= cat0_four_point(D(sq))["quad_fraction"] == 0 and cat0_four_point(man)["quad_fraction"] == 1

# ---- Behrend cycle lemma
for n, k in ((30, 3), (16, 4), (11, 5)):
    r = verify_cycle_restriction(n, k)
    print(f"[{'ok' if r['support_is_APs'] and r['locally_injective'] else 'FAIL'}] cycle k={k} n={n}: "
          f"|B|={r['|B|']} diagonal size {r['diagonal_size']} (n^{r['log_n_size']:.3f}; flattening bound n^2)")
    ok &= r["support_is_APs"] and r["locally_injective"]

print("ALL OK" if ok else "SOME CHECKS FAILED")
