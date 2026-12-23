"""WP4A-A4 / WP4B-B3: physical relations (operational signalling) versus the computational
decomposition graph of the same process.

For a unitary process U on n qubits, input i SIGNALS to output j iff some traceless operator at i
is mapped to a nonzero operator on j after U and the partial trace (other inputs maximally mixed).
  S_ij = sum_{P in X,Y,Z} || tr_{not j}( U P_i U^dagger ) ||_F^2 / 2^{2n}
The decomposition graph is the light cone of the gate network (reachability from input i to output j).
Signalling is always contained in reachability (circuit causality), but need not equal it.
"""
import json
import os

import numpy as np

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(2)
n = 5
d = 2 ** n
X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.])
SW = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])


def haar(k):
    z = rng.standard_normal((k, k)) + 1j * rng.standard_normal((k, k))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / np.abs(np.diag(r)))


def op_on(O, sites):
    """Embed a 2- or 1-qubit operator on given adjacent-or-not sites (via permutation)."""
    k = len(sites)
    rest = [s for s in range(n) if s not in sites]
    perm = list(sites) + rest
    full = np.kron(O, np.eye(2 ** (n - k))).reshape([2] * (2 * n))
    inv = np.argsort(perm)
    full = np.transpose(full, list(inv) + [n + x for x in inv])
    return full.reshape(d, d)


def circuit(gates):
    U = np.eye(d, dtype=complex)
    for G, s in gates:
        U = op_on(G, s) @ U
    return U


def reach(gates):
    R = np.eye(n, dtype=bool)
    for _, s in gates:
        if len(s) == 2:
            a, b = s
            R[:, a] = R[:, b] = R[:, a] | R[:, b]
    return R


def signalling(U):
    S = np.zeros((n, n))
    for i in range(n):
        for P in (X, Y, Z):
            O = U @ op_on(P, [i]) @ U.conj().T
            T = O.reshape([2] * (2 * n))
            for j in range(n):
                # partial trace over all but j
                axes_keep = j
                M = np.moveaxis(T, [j, n + j], [0, n])
                M = M.reshape(2, 2 ** (n - 1), 2, 2 ** (n - 1))
                red = np.einsum("akbk->ab", M)
                S[i, j] += np.linalg.norm(red) ** 2 / 4 ** n
    return S


procs = {}
bw = [(haar(4), (0, 1)), (haar(4), (2, 3)), (haar(4), (1, 2)), (haar(4), (3, 4))]
procs["brickwork depth 2"] = bw
swapnet = []
order = list(range(n))
for sweep in range(n):
    for i in range(sweep % 2, n - 1, 2):
        swapnet.append((SW, (i, i + 1)))
procs["SWAP network (depth n)"] = swapnet
deep = [(haar(4), (i, i + 1)) for layer in range(3) for i in range(layer % 2, n - 1, 2)]
procs["3-layer circuit followed by its inverse"] = deep + [(G.conj().T, s) for G, s in reversed(deep)]
procs["single long-range gate (0,4)"] = [(haar(4), (0, 4))]
res = {}
for name, gates in procs.items():
    U = circuit(gates)
    S = signalling(U) > 1e-10
    R = reach(gates)
    np.fill_diagonal(S, False); np.fill_diagonal(R, False)
    res[name] = {"gates": len(gates), "decomposition_light_cone_pairs": int(R.sum()), "signalling_pairs": int(S.sum()),
                 "signalling_subset_of_light_cone": bool(np.all(~S | R)),
                 "signalling_pairs_list": [(int(i), int(j)) for i, j in zip(*np.nonzero(S))]}
U = haar(d)
S = signalling(U) > 1e-10
np.fill_diagonal(S, False)
res["Haar global unitary (no decomposition)"] = {"signalling_pairs": int(S.sum())}
for k, v in res.items():
    print(k, {a: b for a, b in v.items() if a != "signalling_pairs_list"}, v.get("signalling_pairs_list", "")[:12] if "SWAP" in k or "inverse" in k else "")
json.dump(res, open(os.path.join(OUT, "signalling_vs_decomposition.json"), "w"), indent=2)
