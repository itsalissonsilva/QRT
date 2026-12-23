"""Experiment 1 (finite-copy part): are single-copy preparation *times* spectral prices?

Always-on XXZ drift (Delta = 0.5) plus fast bounded local fields (|u| <= 10 J).
We measure T_min for wires (Bell pairs), shared labels (GHZ) and products of wires, and
test the spectral-price axioms they would have to satisfy:
  additivity     T(E_12 (x) E_34) =? T(E_12) + T(E_34)
  triangle law   T(GHZ_123)       =? (T_12 + T_23 + T_13)/2     (flat mean width of 3 sites)
  interior site  T(GHZ_ABCD)      =? T(GHZ_ABC) when D is inside conv(A,B,C)
All (case, target) jobs run in parallel worker processes.
"""
import json
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402
from multiprocessing import Pool  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sgeom import hamiltonians as hm  # noqa: E402
from sgeom.control import local_controls, minimal_time  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "results")
DELTA = 0.5


def basis(N, bits):
    v = np.zeros(2 ** N, complex)
    v[int("".join(map(str, bits)), 2)] = 1
    return v


def ghz(N, S):
    return (basis(N, [0] * N) + basis(N, [1 if i in S else 0 for i in range(N)])) / np.sqrt(2)


def bell_pairs(N, pairs):
    st = np.zeros(2 ** N, complex)
    for choice in range(2 ** len(pairs)):
        bits = [0] * N
        for k, (i, j) in enumerate(pairs):
            if choice >> k & 1:
                bits[i] = bits[j] = 1
        st += basis(N, bits)
    return st / np.linalg.norm(st)


def couplings(case):
    if case == "path3":
        J = np.zeros((3, 3)); J[0, 1] = J[1, 0] = J[1, 2] = J[2, 1] = 1.0
    elif case == "path4":
        J = np.zeros((4, 4))
        for i in range(3):
            J[i, i + 1] = J[i + 1, i] = 1.0
    elif case == "triangle_centre":
        pos = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2], [0.5, np.sqrt(3) / 6]])
        r = np.linalg.norm(pos[:, None] - pos[None], axis=-1)
        J = np.exp(-r / 0.5)
        np.fill_diagonal(J, 0)
        J /= J[0, 1]
    return J


TARGETS = {
    "path3": {"Bell(0,1)": ("bell", [(0, 1)]), "Bell(1,2)": ("bell", [(1, 2)]),
              "Bell(0,2)": ("bell", [(0, 2)]), "GHZ(0,1,2)": ("ghz", [0, 1, 2])},
    "path4": {"Bell(0,1)": ("bell", [(0, 1)]), "Bell(2,3)": ("bell", [(2, 3)]),
              "Bell(0,1)xBell(2,3)": ("bell", [(0, 1), (2, 3)])},
    "triangle_centre": {"Bell(A,B)": ("bell", [(0, 1)]), "Bell(A,D)": ("bell", [(0, 3)]),
                        "GHZ(A,B,C)": ("ghz", [0, 1, 2]), "GHZ(A,B,C,D)": ("ghz", [0, 1, 2, 3])},
}


def job(args):
    case, name = args
    J = couplings(case)
    N = len(J)
    kind, spec = TARGETS[case][name]
    tgt = bell_pairs(N, spec) if kind == "bell" else ghz(N, spec)
    H0 = hm.xxz_hamiltonian(J, DELTA, sparse=False)
    grid = np.arange(0.05, 2.01, 0.05) if case == "triangle_centre" else np.arange(0.1, 3.01, 0.1)
    t0 = time.time()
    Tm, hist = minimal_time(H0, local_controls(N), basis(N, [0] * N), tgt, grid,
                            F_target=0.99, M=36, umax=10.0, restarts=4, bisect_steps=5)
    print(f"  [{case}] {name}: T_min = {Tm:.3f}   ({time.time() - t0:.0f}s)", flush=True)
    return case, name, {"T_min": float(Tm), "history": hist}


if __name__ == "__main__":
    jobs = [(c, n) for c in TARGETS for n in TARGETS[c]]
    with Pool(min(8, len(jobs))) as pool:
        out = pool.map(job, jobs, chunksize=1)
    results = {c: {} for c in TARGETS}
    for c, n, r in out:
        results[c][n] = r
    p3 = {k: v["T_min"] for k, v in results["path3"].items()}
    p4 = {k: v["T_min"] for k, v in results["path4"].items()}
    tc = {k: v["T_min"] for k, v in results["triangle_centre"].items()}
    summary = {
        "additivity: T(E01 x E23) vs T(E01)+T(E23)": [p4["Bell(0,1)xBell(2,3)"], p4["Bell(0,1)"] + p4["Bell(2,3)"]],
        "triangle law: T(GHZ3) vs (T01+T12+T02)/2": [p3["GHZ(0,1,2)"], (p3["Bell(0,1)"] + p3["Bell(1,2)"] + p3["Bell(0,2)"]) / 2],
        "spectral bounds for GHZ3: diam <= T(GHZ3) <= half perimeter": [max(p3["Bell(0,1)"], p3["Bell(1,2)"], p3["Bell(0,2)"]), p3["GHZ(0,1,2)"]],
        "triangle inequality: T02 vs T01+T12": [p3["Bell(0,2)"], p3["Bell(0,1)"] + p3["Bell(1,2)"]],
        "interior site: T(GHZ_ABCD) vs T(GHZ_ABC)": [tc["GHZ(A,B,C,D)"], tc["GHZ(A,B,C)"]],
    }
    results["summary"] = summary
    for k, v in summary.items():
        print(f"{k}: {v[0]:.3f} vs {v[1]:.3f}")
    with open(os.path.join(OUT, "control_costs.json"), "w") as f:
        json.dump(results, f, indent=2)
