"""WP7 helpers: small, self-contained finite-dimensional linear algebra.

Independent re-implementation (does not import WP5/WP6 code) so that the
WP7 numerics act as a cross-check of earlier packages.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm, logm, sqrtm

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULIS = (X, Y, Z)
RESULTS = Path(__file__).resolve().parent / "results"


def save(name, data):
    RESULTS.mkdir(exist_ok=True)
    p = RESULTS / f"{name}.json"
    p.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(p)
    return p


def kron(*ops):
    out = np.array([[1.0 + 0j]])
    for o in ops:
        out = np.kron(out, o)
    return out


def local(op, site, n, dim=2):
    eye = np.eye(dim, dtype=complex)
    return kron(*[op if k == site else eye for k in range(n)])


def haar(d, rng):
    z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def ptrace(rho, dims, keep):
    """Partial trace keeping the listed subsystems (in their original order)."""
    n = len(dims)
    keep = list(keep)
    trace = [k for k in range(n) if k not in keep]
    t = rho.reshape(list(dims) * 2)
    for count, k in enumerate(sorted(trace, reverse=True)):
        cur = n - count
        t = np.trace(t, axis1=k, axis2=k + cur)
    dk = int(np.prod([dims[k] for k in keep])) if keep else 1
    return t.reshape(dk, dk)


def ptrace_site(m, i, n):
    """Partial trace of an operator on n qubits over qubit i (returns 2^(n-1) matrix)."""
    t = m.reshape([2] * (2 * n))
    t = np.trace(t, axis1=i, axis2=i + n)
    d = 2 ** (n - 1)
    return t.reshape(d, d)


def entropy(rho):
    w = np.linalg.eigvalsh((rho + rho.conj().T) / 2)
    w = w[w > 1e-15]
    return float(-(w * np.log(w)).sum())


def trace_norm(a):
    return float(np.linalg.svd(a, compute_uv=False).sum())


def op_norm(a):
    return float(np.linalg.norm(a, 2))
