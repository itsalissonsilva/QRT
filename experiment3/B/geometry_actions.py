"""WP3B-B1/B2: spectral prices, intrinsic volumes and Regge actions.

(1) Alternating spectral functional on a 3D simplicial complex K with edge lengths l:
        S_spec[K] = sum_T delta(T) - sum_F delta(F) + sum_e delta(e)      (delta(v) = 0)
    where delta(sigma) = price of a shared bit on the vertices of sigma, evaluated as the mean
    width V_1 of the flat simplex with those edge lengths ([EG] Thm 5.3 on flats).
    Identity (proved in the report):
        2 pi S_spec = sum_{interior e} l_e eps_e + sum_{boundary e} l_e (pi - sum_T theta_{e,T})
    i.e. the 3D Euclidean Regge action with the Hartle-Sorkin boundary term.  Checked here on
    random curved (non-embeddable) complexes; Schlafli: dS_spec/dl_e = eps_e/(2 pi).
(2) Parameter blindness of history functionals: flattening ranks of a state produced by a
    fixed history of parametrised gates are constant on a Zariski-open set of parameters.
"""
import itertools
import json
import os

import numpy as np
from scipy.spatial import Delaunay

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)


def tet_dihedrals(L):
    """Dihedral angles of a tetrahedron from its 6 edge lengths L[(i,j)] (i<j in 0..3) via the
    Gram matrix of a realisation (raises if not realisable)."""
    D2 = np.zeros((4, 4))
    for (i, j), l in L.items():
        D2[i, j] = D2[j, i] = l * l
    # coordinates by classical MDS
    J = np.eye(4) - np.ones((4, 4)) / 4
    Bm = -0.5 * J @ D2 @ J
    w, V = np.linalg.eigh(Bm)
    if w.min() < -1e-9 * abs(w).max():
        raise ValueError("not realisable")
    X = V[:, -3:] * np.sqrt(np.clip(w[-3:], 0, None))
    ang = {}
    for i, j in itertools.combinations(range(4), 2):
        k, m = [t for t in range(4) if t not in (i, j)]
        e = X[j] - X[i]
        e /= np.linalg.norm(e)
        u = X[k] - X[i]; u -= (u @ e) * e
        v = X[m] - X[i]; v -= (v @ e) * e
        ang[(i, j)] = np.arccos(np.clip(u @ v / (np.linalg.norm(u) * np.linalg.norm(v)), -1, 1))
    return ang


def complex_from_points(n=30, m=2):
    """Kuhn (Freudenthal) triangulation of an m^3 cube grid with jittered vertices: 6 well-shaped
    tetrahedra per cube, no slivers; interior edges exist for m >= 2."""
    idx = {p: k for k, p in enumerate(itertools.product(range(m + 1), repeat=3))}
    P = np.array(list(idx.keys()), float) + 0.08 * rng.uniform(-1, 1, (len(idx), 3))
    tets = []
    for c in itertools.product(range(m), repeat=3):
        for perm in itertools.permutations(range(3)):
            v = np.array(c)
            verts = [idx[tuple(v)]]
            for ax in perm:
                v = v.copy(); v[ax] += 1
                verts.append(idx[tuple(v)])
            tets.append(verts)
    tets = np.array(tets)
    edges = {tuple(sorted(e)) for t in tets for e in itertools.combinations(t, 2)}
    lengths = {e: float(np.linalg.norm(P[e[0]] - P[e[1]])) for e in edges}
    return tets, lengths


def functionals(tets, lengths):
    faces = {}
    for t in tets:
        for f in itertools.combinations(sorted(t), 3):
            faces[f] = faces.get(f, 0) + 1
    theta_sum = {e: 0.0 for e in lengths}
    W_T = 0.0
    for t in tets:
        t = sorted(t)
        Lloc = {(a, b): lengths[(t[a], t[b])] for a, b in itertools.combinations(range(4), 2)}
        ang = tet_dihedrals(Lloc)
        for (a, b), th in ang.items():
            e = (t[a], t[b])
            theta_sum[e] += th
            W_T += lengths[e] * (np.pi - th) / (2 * np.pi)
    W_F = sum(0.5 * (lengths[(f[0], f[1])] + lengths[(f[1], f[2])] + lengths[(f[0], f[2])]) for f in faces)
    W_E = sum(lengths.values())
    S_spec = W_T - W_F + W_E
    # boundary edges: contained in a boundary face (face with one tetrahedron)
    bnd_edges = {tuple(sorted(e)) for f, c in faces.items() if c == 1 for e in itertools.combinations(f, 2)}
    regge = 0.0
    eps = {}
    for e, l in lengths.items():
        if e in bnd_edges:
            regge += l * (np.pi - theta_sum[e])
        else:
            eps[e] = 2 * np.pi - theta_sum[e]
            regge += l * eps[e]
    return S_spec, regge / (2 * np.pi), eps


res = {"identity_checks": []}
for trial in range(6):
    tets, lengths = complex_from_points(24)
    # flat (embedded) complex: all deficits vanish
    s, r, eps = functionals(tets, lengths)
    row = {"flat": {"S_spec": s, "Regge+HS/2pi": r, "max|deficit|": float(max(abs(v) for v in eps.values())) if eps else 0}}
    # curved complex: perturb all lengths by up to 3% (keeps tetrahedra realisable here)
    s2 = None
    for tries in range(200):
        pert = {e: l * (1 + 0.01 * rng.uniform(-1, 1)) for e, l in lengths.items()}
        try:
            s2, r2, eps2 = functionals(tets, pert)
            break
        except ValueError:
            continue
    if s2 is None:
        continue
    row["curved"] = {"S_spec": s2, "Regge+HS/2pi": r2, "max|deficit|": float(max(abs(v) for v in eps2.values())) if eps2 else 0}
    # Schlafli: derivative of S_spec w.r.t. an interior edge length equals eps_e / 2pi
    if eps2:
        e0 = max(eps2, key=lambda e: abs(eps2[e]))
        h = 1e-6
        pp = dict(pert); pp[e0] += h
        pm = dict(pert); pm[e0] -= h
        dS = (functionals(tets, pp)[0] - functionals(tets, pm)[0]) / (2 * h)
        row["schlafli"] = {"dS_spec/dl": dS, "eps/2pi": eps2[e0] / (2 * np.pi)}
    res["identity_checks"].append(row)
dev = max(abs(r["curved"]["S_spec"] - r["curved"]["Regge+HS/2pi"]) for r in res["identity_checks"])
sch = max(abs(r["schlafli"]["dS_spec/dl"] - r["schlafli"]["eps/2pi"]) for r in res["identity_checks"] if "schlafli" in r)
res["max_identity_deviation"] = float(dev)
res["max_schlafli_deviation"] = float(sch)
print("identity max dev", dev, " schlafli max dev", sch, flush=True)

# ---------------------------------------------------------------- (2) parameter blindness
X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1.])


def U2(theta, phi):
    from scipy.linalg import expm
    return expm(-1j * (theta * (np.kron(X, X) + np.kron(Y, Y)) + phi * np.kron(Z, Z)) / 2)


def history_state(theta, phi, n=6, layers=3):
    psi = np.zeros(2 ** n, complex); psi[int("01" * (n // 2), 2)] = 1
    for t in range(layers):
        for i in range(t % 2, n - 1, 2):
            G = np.kron(np.kron(np.eye(2 ** i), U2(theta, phi)), np.eye(2 ** (n - i - 2)))
            psi = G @ psi
    return psi


ranks = {}
for th in (1e-3, 0.01, 0.3, 0.7, np.pi / 4, 1.3):
    psi = history_state(th, 0.37)
    r = []
    for cut in range(1, 6):
        s = np.linalg.svd(psi.reshape(2 ** cut, -1), compute_uv=False)
        r.append(int((s > 1e-12 * s[0]).sum()))
    ranks[f"{th:.4f}"] = r
res["flattening_ranks_vs_gate_angle(n=6, 3 brickwork layers)"] = ranks
print(ranks)
json.dump(res, open(os.path.join(OUT, "geometry_actions.json"), "w"), indent=2, default=float)
