"""WP10B: local spectral Regge curvature in 3D from operational pair arrivals (S^3 stereographic patch).

Microscopic model: 3D harmonic lattice discretising the Laplace-Beltrami operator of g = e^{2 sigma} delta,
sigma = log(2/(1+r^2)) (round unit S^3, sectional curvature 1, R = 6): masses e^{3 sigma}, link couplings
e^{sigma(midpoint)}.  The reconstruction receives arrival times of influence between mesh vertices only.

Each simplex of a Kuhn mesh receives local valuations P(sigma) = V_1(sigma; operational edge lengths) (a
local cut realisation; WP9 Thm 6.1 makes any such realisation give the same alternating sum).  We compare
the alternating spectral functional and its interior deficit part with the same quantities from exact
geodesic lengths and with the continuum value (1/2) int R dV.  Deficit angles never enter the valuations.
"""
import itertools, json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "WP9_spectral_relational_curvature" / "code"))
from regge_sections import V1_simplex, dihedral   # noqa: E402

sig = lambda x, y, z: np.log(2.0 / (1.0 + x * x + y * y + z * z))


def sim3(src, delta, half, T):
    ax = np.arange(-half, half + delta / 2, delta)
    X, Y, Z = np.meshgrid(src[0] + ax, src[1] + ax, src[2] + ax, indexing="ij")
    m = np.exp(3 * sig(X, Y, Z))
    Jx = np.exp(sig(X[:-1] + delta / 2, Y[:-1], Z[:-1]))
    Jy = np.exp(sig(X[:, :-1], Y[:, :-1] + delta / 2, Z[:, :-1]))
    Jz = np.exp(sig(X[:, :, :-1], Y[:, :, :-1], Z[:, :, :-1] + delta / 2))
    dt = 0.35 * delta * np.exp(sig(*src)) * 0.9
    w = 1.5 * delta
    vel = np.exp(-((X - src[0]) ** 2 + (Y - src[1]) ** 2 + (Z - src[2]) ** 2) / (2 * w * w)) / m
    phi = np.zeros_like(X); prev = phi - dt * vel
    peak = np.zeros_like(X); tpk = np.zeros_like(X)
    for n in range(int(T / dt)):
        f = np.zeros_like(phi)
        d = Jx * (phi[1:] - phi[:-1]); f[:-1] += d; f[1:] -= d
        d = Jy * (phi[:, 1:] - phi[:, :-1]); f[:, :-1] += d; f[:, 1:] -= d
        d = Jz * (phi[:, :, 1:] - phi[:, :, :-1]); f[:, :, :-1] += d; f[:, :, 1:] -= d
        new = 2 * phi - prev + dt * dt * f / (delta * delta * m)
        prev, phi = phi, new
        a = np.abs(phi); u = a > peak; peak[u] = a[u]; tpk[u] = (n + 1) * dt
    return ax, tpk


def exact_len(P, Q, k=41):
    s = np.linspace(0, 1, k)
    pts = P[None] + s[:, None] * (Q - P)[None]
    return float(np.trapezoid(np.exp(sig(pts[:, 0], pts[:, 1], pts[:, 2])), s) * np.linalg.norm(Q - P))


def kuhn(n):
    tets = []
    for i, j, k in itertools.product(range(n - 1), repeat=3):
        base = np.array([i, j, k])
        for perm in itertools.permutations(range(3)):
            v = base.copy(); path = [tuple(v)]
            for a in perm:
                v = v.copy(); v[a] += 1; path.append(tuple(v))
            tets.append(tuple(path))
    return tets


def run_mesh(n, h, delta_frac, rng=None):
    nodes = (np.arange(n) - (n - 1) / 2) * h
    pos = lambda v: np.array([nodes[v[0]], nodes[v[1]], nodes[v[2]]])
    offs = [o for o in itertools.product((-1, 0, 1), repeat=3) if o != (0, 0, 0)]
    delta = h * delta_frac
    arrivals = {}; offset = {}
    for v in itertools.product(range(n), repeat=3):
        src = pos(v)
        ax, tpk = sim3(src, delta, 2.15 * h, T=2.3 * h * np.exp(sig(*src)) + 6 * delta)
        c = len(ax) // 2
        idx = lambda o: tuple(int(round(c + oi * h / delta)) for oi in o)
        rec = {}
        for o in offs:
            q = (v[0] + o[0], v[1] + o[1], v[2] + o[2])
            if all(0 <= qi < n for qi in q):
                rec[q] = tpk[idx(o)]
        o2 = []
        for a in range(3):
            for sgn in (1, -1):
                e1 = [0, 0, 0]; e1[a] = sgn; e2 = [0, 0, 0]; e2[a] = 2 * sgn
                if all(0 <= v[i] + e2[i] < n for i in range(3)):
                    o2.append(2 * tpk[idx(e1)] - tpk[idx(e2)])
        offset[v] = float(np.median(o2)) if o2 else None
        arrivals[v] = rec
    glob_off = np.median([o for o in offset.values() if o is not None])
    for v in offset:
        if offset[v] is None:
            offset[v] = glob_off
    tets = kuhn(n)
    edges = sorted({tuple(sorted(e)) for t in tets for e in itertools.combinations(t, 2)})
    Lop = {}; Lex = {}
    for (p, q) in edges:
        Lop[(p, q)] = 0.5 * ((arrivals[p][q] - offset[p]) + (arrivals[q][p] - offset[q]))
        Lex[(p, q)] = exact_len(pos(p), pos(q))
    vid = {v: i for i, v in enumerate(itertools.product(range(n), repeat=3))}
    T = [tuple(sorted(vid[v] for v in t)) for t in tets]
    def lenmap(L):
        return {tuple(sorted((vid[p], vid[q]))): L[(p, q)] for (p, q) in edges}
    out = {}
    for name, L in (("operational", lenmap(Lop)), ("exact", lenmap(Lex))):
        simp = sorted({f for t in T for k in (2, 3, 4) for f in itertools.combinations(t, k)})
        alt = sum((-1) ** (len(s) - 2) * V1_simplex(s, L) for s in simp)
        inc = {}
        for t in T:
            for e in itertools.combinations(t, 2):
                inc.setdefault(e, []).append(t)
        tri_inc = {}
        for t in T:
            for f in itertools.combinations(t, 3):
                for e in itertools.combinations(f, 2):
                    tri_inc.setdefault(e, set()).add(f)
        interior = 0.0; ndef = []
        for e, ts in inc.items():
            chi = len(tri_inc[e]) - len(ts)
            if chi == 0:
                eps = 2 * np.pi - sum(dihedral(t, e, L) for t in ts)
                interior += L[e] * eps; ndef.append(eps)
        out[name] = dict(alternating=float(alt), interior_l_eps=float(interior),
                         mean_interior_deficit=float(np.mean(ndef)), n_interior_edges=len(ndef))
    # continuum interior reference: (1/2) int R dV over the region spanned by interior-edge stars ~ inner box
    g = np.linspace(nodes[1], nodes[-2], 25)
    Xg, Yg, Zg = np.meshgrid(g, g, g, indexing="ij")
    vol = np.trapezoid(np.trapezoid(np.trapezoid(np.exp(3 * sig(Xg, Yg, Zg)), g), g), g)
    rel = [abs(Lop[e] - Lex[e]) / Lex[e] for e in edges]
    return dict(n=n, h=h, delta=delta, operational=out["operational"], exact=out["exact"],
                half_int_R_dV_inner_box=float(0.5 * 6 * vol),
                length_rel_err_median=float(np.median(rel)), length_rel_err_max=float(np.max(rel)))


def run():
    rows = []
    for n, h, df in ((5, 0.2, 1 / 10), (6, 0.16, 1 / 10)):
        r = run_mesh(n, h, df)
        print(json.dumps(r)[:600], flush=True)
        rows.append(r)
    return dict(rows=rows)


if __name__ == "__main__":
    (HERE / "results").mkdir(exist_ok=True)
    out = run()
    (HERE / "results" / "regge3d.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
