"""WP3A-A2: quantum confluence.

(1) Braid rewriting ("sorting" by adjacent transpositions).  Events act on overlapping strands
    with an event tensor R; the history amplitude is order independent for every permutation
    iff R satisfies the braid (Yang-Baxter) relation.  Example: Kauffman-Lomonaco Bell braid
    matrix B (entangling, unitary, non-commuting with its neighbours).  Control: Haar unitary.
(2) Fusion-tree rewriting by F-moves (spin-network-type 2-2 moves).  Path independence of the
    amplitude for overlapping moves is the pentagon equation.  Fibonacci F-symbols satisfy it;
    a one-parameter family of unitary deformations does not (rigidity).
(3) Classical confluence of the WP2 Wolfram-type rule: multiway exploration with isomorphism
    classes (WL hashes) and test of local confluence of critical pairs.
"""
import itertools
import json
import os
import sys

import numpy as np

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(1)
res = {}

# ---------------------------------------------------------------- (1) braid rewriting
B = np.array([[1, 0, 0, 1], [0, 1, -1, 0], [0, 1, 1, 0], [-1, 0, 0, 1]]) / np.sqrt(2)


def haar(d):
    z = (rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / np.abs(np.diag(r)))


def gate_on(R, i, n):
    return np.kron(np.kron(np.eye(2 ** i), R), np.eye(2 ** (n - i - 2)))


def random_reduced_word(perm):
    """Random sequence of adjacent transpositions sorting 'perm' (bubble-sort rewriting)."""
    p = list(perm)
    word = []
    while True:
        inv = [i for i in range(len(p) - 1) if p[i] > p[i + 1]]
        if not inv:
            return word
        i = inv[rng.integers(len(inv))]
        p[i], p[i + 1] = p[i + 1], p[i]
        word.append(i)


def word_unitary(R, word, n):
    U = np.eye(2 ** n, dtype=complex)
    for i in word:
        U = gate_on(R, i, n) @ U
    return U


def entangling_power(U):
    # average linear entropy produced on product states (Zanardi), Monte Carlo
    tot = 0
    for _ in range(400):
        a = rng.standard_normal(2) + 1j * rng.standard_normal(2); a /= np.linalg.norm(a)
        b = rng.standard_normal(2) + 1j * rng.standard_normal(2); b /= np.linalg.norm(b)
        psi = (U @ np.kron(a, b)).reshape(2, 2)
        rho = psi @ psi.conj().T
        tot += 1 - np.real(np.trace(rho @ rho))
    return tot / 400


n = 5
braid_rel = {}
for name, R in (("Bell braid B", B), ("Haar random U", haar(4))):
    lhs = gate_on(R, 0, 3) @ gate_on(R, 1, 3) @ gate_on(R, 0, 3)
    rhs = gate_on(R, 1, 3) @ gate_on(R, 0, 3) @ gate_on(R, 1, 3)
    comm = np.linalg.norm(gate_on(R, 0, 3) @ gate_on(R, 1, 3) - gate_on(R, 1, 3) @ gate_on(R, 0, 3))
    devs = []
    for _ in range(6):
        perm = list(rng.permutation(n))
        ws = [random_reduced_word(perm) for _ in range(12)]
        Us = [word_unitary(R, w, n) for w in ws]
        devs.append(max(np.linalg.norm(U - Us[0]) for U in Us))
    braid_rel[name] = {"braid_relation_residual": float(np.linalg.norm(lhs - rhs)),
                       "neighbour_commutator_norm": float(comm),
                       "entangling_power": float(entangling_power(R)),
                       "max_order_dependence_over_rewriting_orders(n=5)": float(max(devs))}
res["braid_rewriting"] = braid_rel
print(json.dumps(braid_rel, indent=1), flush=True)

# ---------------------------------------------------------------- (2) Fibonacci F-moves / pentagon
phi = (1 + 5 ** 0.5) / 2
LAB = [0, 1]  # 0 = vacuum, 1 = tau


def fuse(a, b):
    return [1] if (a == 0 and b == 1) or (a == 1 and b == 0) else ([0] if a == b == 0 else [0, 1])


def allowed(a, b, c):
    return c in fuse(a, b)


def make_F(theta=None):
    """F[a,b,c,d][e,f]: basis change ((ab)_e c)_d -> (a (bc)_f)_d."""
    F = {}
    for a, b, c, d in itertools.product(LAB, repeat=4):
        es = [e for e in LAB if allowed(a, b, e) and allowed(e, c, d)]
        fs = [f for f in LAB if allowed(b, c, f) and allowed(a, f, d)]
        if not es:
            continue
        M = np.zeros((2, 2))
        if (a, b, c, d) == (1, 1, 1, 1):
            if theta is None:
                M[np.ix_([0, 1], [0, 1])] = [[1 / phi, phi ** -0.5], [phi ** -0.5, -1 / phi]]
            else:
                M[np.ix_([0, 1], [0, 1])] = [[np.cos(theta), np.sin(theta)], [np.sin(theta), -np.cos(theta)]]
        else:
            assert len(es) == 1 and len(fs) == 1
            M[es[0], fs[0]] = 1.0
        F[(a, b, c, d)] = M
    return F


def pentagon_residual(F):
    """max |(F^{f c d}_e)_{g l} (F^{a b l}_e)_{f k} - sum_h (F^{a b c}_g)_{f h} (F^{a h d}_e)_{g k} (F^{b c d}_k)_{h l}|."""
    worst = 0.0
    for a, b, c, d, e in itertools.product(LAB, repeat=5):
        for f, g, k, l in itertools.product(LAB, repeat=4):
            def Fv(x, y, z, w, i, j):
                M = F.get((x, y, z, w))
                return 0.0 if M is None else M[i, j]
            if not (allowed(a, b, f) and allowed(f, c, g) and allowed(g, d, e)):
                continue
            if not (allowed(c, d, l) and allowed(b, l, k) and allowed(a, k, e)):
                continue
            lhs = Fv(f, c, d, e, g, l) * Fv(a, b, l, e, f, k)
            rhs = sum(Fv(a, b, c, g, f, h) * Fv(a, h, d, e, g, k) * Fv(b, c, d, k, h, l) for h in LAB)
            worst = max(worst, abs(lhs - rhs))
    return worst


res["fibonacci_pentagon_residual"] = pentagon_residual(make_F())
th_star = np.arccos(1 / phi)
scan = {f"{t:.3f}": pentagon_residual(make_F(t)) for t in np.linspace(0.2, 1.5, 14)}
res["deformed_F_pentagon_residual(theta)"] = scan
res["theta_golden"] = float(th_star)
res["pentagon_residual_at_theta_golden"] = pentagon_residual(make_F(th_star))
print("pentagon (Fibonacci):", res["fibonacci_pentagon_residual"], " at golden theta:",
      res["pentagon_residual_at_theta_golden"], flush=True)

# ---------------------------------------------------------------- (3) classical confluence of the WP2 rule
import networkx as nx  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common.rewriting import History, R_WOLFRAM2D, R_ALT2  # noqa: E402


def canon(edges):
    G = nx.DiGraph()
    cnt = {}
    for a, b in edges:
        cnt[(a, b)] = cnt.get((a, b), 0) + 1
    for (a, b), c in cnt.items():
        G.add_edge(a, b, m=str(c))
    for v in list(G.nodes):
        G.nodes[v]["s"] = str(cnt.get((v, v), 0))
    return nx.weisfeiler_lehman_graph_hash(G, edge_attr="m", node_attr="s", iterations=4)


def successors(edges, rule):
    H = History(edges)
    out = []
    for es, b in H.matches(rule):
        H2 = History(edges)
        H2.apply(rule, es, dict(b), 0)
        out.append([(H2.tail[e], H2.head[e]) for e in H2.alive_ids()])
    return out


def confluence_test(rule, init, depth=4, k=2, max_pairs=150):
    level = {canon(init): init}
    sizes = [1]
    stats = {"pairs": 0, "joinable_within_k": 0}
    for d in range(depth):
        nxt = {}
        for h, st in level.items():
            succ = successors(st, rule)
            hs = [canon(s) for s in succ]
            for s, hh in zip(succ, hs):
                nxt.setdefault(hh, s)
            # critical pairs: distinct successors of the same state
            uniq = list({hh: s for hh, s in zip(hs, succ)}.items())
            for (h1, s1), (h2, s2) in itertools.combinations(uniq, 2):
                if stats["pairs"] >= max_pairs:
                    break
                stats["pairs"] += 1
                R1, R2 = {h1}, {h2}
                F1, F2 = [s1], [s2]
                for _ in range(k):
                    F1 = [x for y in F1 for x in successors(y, rule)][:200]
                    F2 = [x for y in F2 for x in successors(y, rule)][:200]
                    R1 |= {canon(x) for x in F1}; R2 |= {canon(x) for x in F2}
                if R1 & R2:
                    stats["joinable_within_k"] += 1
        level = nxt
        sizes.append(len(level))
    stats["distinct_states_per_step"] = sizes
    stats["fraction_joinable"] = stats["joinable_within_k"] / max(stats["pairs"], 1)
    return stats


res["classical_confluence"] = {
    "wolfram-2d (WP2 rule)": confluence_test(R_WOLFRAM2D, [(0, 0), (0, 0)]),
    "alt-star-rule": confluence_test(R_ALT2, [(0, 0), (0, 0)]),
}
print(json.dumps(res["classical_confluence"], indent=1))
json.dump(res, open(os.path.join(OUT, "confluence.json"), "w"), indent=2)
