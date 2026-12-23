"""Why spectrum-only locality fails at small n: any spectrum, after sorting, is close to the
spectrum of a 1-local Hamiltonian with HIERARCHICAL local fields (binary encoding of the level
index).  Compare the binary-encoding residual with the residual when local energy scales are
required to be equal (no hierarchy)."""
import itertools, json, os, sys
import numpy as np
sys.argv = ["x"]
here = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(3)
n, d = 5, 32
bits = np.array(list(itertools.product([1, -1], repeat=n)))

def binary_fit(E):
    Es = np.sort(E)[::-1]
    w = 2.0 ** np.arange(n - 1, -1, -1)
    S = bits[np.argsort(-(bits @ w))]
    A = np.c_[np.ones(d), S]
    c, *_ = np.linalg.lstsq(A, Es, rcond=None)
    r = Es - A @ c
    a = np.abs(c[1:])
    return float(r @ r / ((Es - Es.mean()) @ (Es - Es.mean()))), float(a.max() / max(a.min(), 1e-12))

def equal_fit(E):
    Es = np.sort(E)[::-1]
    S = np.sort(bits.sum(1))[::-1].astype(float)
    A = np.c_[np.ones(d), S]
    c, *_ = np.linalg.lstsq(A, Es, rcond=None)
    r = Es - A @ c
    return float(r @ r / ((Es - Es.mean()) @ (Es - Es.mean())))

src = open(os.path.join(here, "tps_from_spectrum.py")).read().split("res = {}")[0]
ns = {"__file__": os.path.join(here, "tps_from_spectrum.py")}
exec(src, ns)
res = {}
for name, lam in (("chain lambda=0.15", 0.15), ("chain lambda=0.4", 0.4)):
    E = np.linalg.eigvalsh(ns["chain_H"](lam))
    f, ratio = binary_fit(E)
    res[name] = {"binary_residual": f, "field_ratio": ratio, "equal_field_residual": equal_fit(E)}
for k in range(3):
    A = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
    E = np.linalg.eigvalsh((A + A.conj().T) / 2)
    f, ratio = binary_fit(E)
    res[f"random spectrum {k}"] = {"binary_residual": f, "field_ratio": ratio, "equal_field_residual": equal_fit(E)}
for k, v in res.items():
    print(k, {a: round(b, 4) for a, b in v.items()})
json.dump(res, open(os.path.join(here, "results", "tps_binary_encoding.json"), "w"), indent=2)
