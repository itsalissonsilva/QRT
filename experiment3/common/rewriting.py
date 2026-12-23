"""General binary-edge rewriting engine with explicit causal (dependency) bookkeeping.

A rule is (lhs, rhs) with lhs/rhs lists of (u, v) variable pairs; variables in rhs that do
not occur in lhs denote fresh vertices.  Matches bind lhs variables to vertices and lhs
patterns to *distinct* edges.  Each generation applies a maximal set of non-overlapping
matches chosen in a (random or canonical) order.  Optional edge labels ('matter') with a
second rule set that competes for the same relations.

Recorded: events (generation, consumed edges, produced edges, parents = creators of
consumed edges), so the causal graph is the dependency DAG of events.
"""
from __future__ import annotations

from collections import defaultdict

import numpy as np
import scipy.sparse as sp


class Rule:
    def __init__(self, lhs, rhs, name="", lhs_labels=None, rhs_labels=None, p_accept=1.0):
        self.lhs, self.rhs, self.name = lhs, rhs, name
        self.p_accept = p_accept
        self.lhs_labels = lhs_labels or [None] * len(lhs)  # None = any label
        self.rhs_labels = rhs_labels or [0] * len(rhs)
        lv = {v for e in lhs for v in e}
        self.fresh = sorted({v for e in rhs for v in e if v not in lv})


R_WOLFRAM2D = Rule([("x", "y"), ("x", "z")], [("x", "z"), ("x", "w"), ("y", "w"), ("z", "w")], "wolfram-2d")
R_TREE = Rule([("x", "y")], [("x", "y"), ("y", "w")], "tree")
R_SUBDIV = Rule([("x", "y")], [("x", "w"), ("w", "y")], "subdivision-1d")
R_ALT = Rule([("x", "y"), ("y", "z")], [("x", "y"), ("y", "w"), ("w", "z"), ("z", "x")], "alt-path-rule")
R_ALT2 = Rule([("x", "y"), ("x", "z")], [("y", "z"), ("y", "w"), ("z", "w"), ("x", "w")], "alt-star-rule")


class History:
    def __init__(self, init_edges, init_labels=None):
        self.tail, self.head, self.label, self.creator, self.alive = [], [], [], [], []
        self.out = defaultdict(set)
        self.inn = defaultdict(set)
        self.nv = 1 + max(max(e) for e in init_edges)
        for k, (a, b) in enumerate(init_edges):
            self._add(a, b, (init_labels or [0] * len(init_edges))[k], -1)
        self.ev_gen, self.ev_parents, self.ev_rule, self.ev_in, self.ev_out = [], [], [], [], []

    def _add(self, a, b, lab, creator):
        eid = len(self.tail)
        self.tail.append(a); self.head.append(b); self.label.append(lab)
        self.creator.append(creator); self.alive.append(True)
        self.out[a].add(eid); self.inn[b].add(eid)
        return eid

    def _kill(self, e):
        self.alive[e] = False
        self.out[self.tail[e]].discard(e); self.inn[self.head[e]].discard(e)

    def matches(self, rule, rng=None):
        res = []
        p0 = rule.lhs[0]
        cand0 = [e for e in range(len(self.tail)) if self.alive[e]]
        if rng is not None:
            rng.shuffle(cand0)
        for e0 in cand0:
            if not self._lab_ok(e0, rule.lhs_labels[0]):
                continue
            b = {p0[0]: self.tail[e0]}
            if p0[1] in b and b[p0[1]] != self.head[e0]:
                continue
            b[p0[1]] = self.head[e0]
            if len(rule.lhs) == 1:
                res.append(((e0,), b))
                continue
            p1 = rule.lhs[1]
            if p1[0] in b:
                cands = self.out[b[p1[0]]]
            elif p1[1] in b:
                cands = self.inn[b[p1[1]]]
            else:
                cands = [e for e in range(len(self.tail)) if self.alive[e]]
            for e1 in list(cands):
                if e1 == e0 or not self.alive[e1] or not self._lab_ok(e1, rule.lhs_labels[1]):
                    continue
                bb = dict(b)
                ok = True
                for var, val in ((p1[0], self.tail[e1]), (p1[1], self.head[e1])):
                    if var in bb and bb[var] != val:
                        ok = False
                        break
                    bb[var] = val
                if ok:
                    res.append(((e0, e1), bb))
        return res

    def _lab_ok(self, e, lab):
        return lab is None or self.label[e] == lab

    def apply(self, rule, edges, b, gen):
        for v in rule.fresh:
            b[v] = self.nv
            self.nv += 1
        eid = len(self.ev_gen)
        self.ev_gen.append(gen)
        self.ev_parents.append([self.creator[e] for e in edges])
        self.ev_rule.append(rule.name)
        self.ev_in.append(list(edges))
        for e in edges:
            self._kill(e)
        outs = [self._add(b[u], b[v], lab, eid) for (u, v), lab in zip(rule.rhs, rule.rhs_labels)]
        self.ev_out.append(outs)

    def generation(self, rules, gen, rng=None):
        """Apply a maximal set of non-overlapping matches. rules: list (tried in random
        interleaved order if rng given, else in list order)."""
        allm = []
        for k, r in enumerate(rules):
            for m in self.matches(r, rng):
                allm.append((k, m))
        if rng is not None:
            rng.shuffle(allm)
        used = set()
        n = 0
        for k, (edges, b) in allm:
            if any(e in used for e in edges) or not all(self.alive[e] for e in edges):
                continue
            if rules[k].p_accept < 1.0 and rng is not None and rng.random() > rules[k].p_accept:
                used.update(edges)  # the relations are 'busy' this generation but nothing fires
                continue
            used.update(edges)
            self.apply(rules[k], edges, dict(b), gen)
            n += 1
        return n

    # ------------------------------------------------------------------ views
    def alive_ids(self):
        return np.array([e for e, a in enumerate(self.alive) if a])

    def spatial_graph(self, edge_ids=None):
        ids = self.alive_ids() if edge_ids is None else np.asarray(edge_ids)
        t = np.array(self.tail)[ids]; h = np.array(self.head)[ids]
        m = t != h
        A = sp.coo_matrix((np.ones(m.sum()), (t[m], h[m])), shape=(self.nv, self.nv)).tocsr()
        return ((A + A.T) > 0).astype(float)

    def causal_parents(self):
        return [[p for p in ps if p >= 0] for ps in self.ev_parents]

    def alive_after_prefix(self, order, k):
        """Relations alive after applying the first k events of a linear extension 'order'."""
        done = set(order[:k])
        produced, consumed = set(), set()
        for e in done:
            produced.update(self.ev_out[e]); consumed.update(self.ev_in[e])
        init = {e for e in range(len(self.tail)) if self.creator[e] < 0}
        return sorted((init | produced) - consumed)


def run(rule_list, init_edges, G, seed=None, init_labels=None, max_events=None):
    rng = np.random.default_rng(seed) if seed is not None else None
    H = History(init_edges, init_labels)
    for g in range(G):
        n = H.generation(rule_list, g, rng)
        if n == 0 or (max_events and len(H.ev_gen) >= max_events):
            break
    return H


def random_linear_extension(parents, rng):
    n = len(parents)
    children = [[] for _ in range(n)]
    indeg = np.zeros(n, int)
    for i, ps in enumerate(parents):
        for p in ps:
            children[p].append(i); indeg[i] += 1
    ready = [i for i in range(n) if indeg[i] == 0]
    order = []
    while ready:
        k = rng.integers(len(ready))
        v = ready.pop(k)
        order.append(v)
        for c in children[v]:
            indeg[c] -= 1
            if indeg[c] == 0:
                ready.append(c)
    return order
