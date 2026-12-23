"""WP9C/D: cut measures, compatibility, and the arrival-time wall construction.

Arrival-time walls: for sources c and times t, the wall W_{c,t} = {x : a_c(x) <= t} with the
counting measure on (c, t) (continuous t in the continuum calibration).  Then
  d(x,y) = sum_c |a_c(x) - a_c(y)|,     H(S) = sum_c (max_S a_c - min_S a_c),
a measured wall space; H restricted to pairs equals d; prices P(Delta_S(q)) = H(S) log q.
"""
from common9 import *
from scipy.spatial import ConvexHull

S3 = np.sqrt(3)
CONFIGS2 = {
    "triangle": np.array([[0, 0], [1, 0], [0.5, S3 / 2]]),
    "quadrilateral": np.array([[0, 0], [1.2, 0], [1.0, 0.9], [-0.1, 0.7]]),
    "triangle_interior": np.array([[0, 0], [1, 0], [0.5, S3 / 2], [0.5, S3 / 6]]),
    "collinear": np.array([[0, 0], [0.4, 0], [1.0, 0]]),
}
CONFIGS3 = {
    "regular_tetrahedron": np.array([[0, 0, 0], [1, 0, 0], [0.5, S3 / 2, 0], [0.5, S3 / 6, np.sqrt(2 / 3)]]),
    "irregular_3d": np.array([[0, 0, 0], [1.3, 0.1, 0], [0.2, 0.9, 0.1], [0.4, 0.3, 1.1], [0.6, 0.5, 0.3]]),
}


def mean_width_exact(S):
    S = np.asarray(S, float)
    if S.shape[1] == 2:
        if np.linalg.matrix_rank(S - S[0]) < 2:
            return float(np.ptp(S @ (S[-1] - S[0]) / np.linalg.norm(S[-1] - S[0])))
        h = ConvexHull(S)
        return float(h.area / 2)            # in 2D, ConvexHull.area is the perimeter
    h = ConvexHull(S)
    # V_1 = (1/2pi) sum_edges l_e (pi - theta_e), theta_e interior dihedral angle
    faces = h.simplices; normals = h.equations[:, :3]
    edges = {}
    for f, nrm in zip(faces, normals):
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[0], f[2])):
            key = tuple(sorted((a, b)))
            edges.setdefault(key, []).append(nrm)
    tot = 0.0
    for (a, b), ns in edges.items():
        if len(ns) != 2:
            continue
        cosang = np.clip(np.dot(ns[0], ns[1]), -1, 1)
        ext = np.arccos(cosang)                      # angle between outward normals = pi - interior
        if ext < 1e-9:
            continue                                  # coplanar triangulation edge
        tot += np.linalg.norm(S[a] - S[b]) * ext
    return float(tot / (2 * np.pi))


def mds(D, k):
    n = len(D)
    Jc = np.eye(n) - np.ones((n, n)) / n
    B = -0.5 * Jc @ (D ** 2) @ Jc
    w, v = np.linalg.eigh(B)
    idx = np.argsort(w)[::-1]
    w, v = w[idx], v[:, idx]
    X = v[:, :k] * np.sqrt(np.clip(w[:k], 0, None))
    return X, w


def wall_valuations(arr, S_idx):
    """arr: (num_sources, num_points) arrival times.  Returns pairwise d and multipartite H."""
    sub = arr[:, S_idx]
    H = float(np.sum(sub.max(1) - sub.min(1)))
    n = len(S_idx)
    D = np.array([[np.sum(np.abs(sub[:, a] - sub[:, b])) for b in range(n)] for a in range(n)])
    return D, H


def euclidean_sources(dim, R, n, rng):
    """Sources uniform in a Euclidean ball of radius R (the influence ball of isotropic dynamics)."""
    u = rng.normal(size=(n, dim)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    r = R * rng.random(n) ** (1 / dim)
    return u * r[:, None]


def prediction_test(arr, pts, norm_pair):
    """Reconstruct geometry from pairwise d (MDS), predict W(S), compare with wall H(S)."""
    n = len(pts)
    D, H = wall_valuations(arr, list(range(n)))
    dim = pts.shape[1]
    Xr, eig = mds(D, dim)
    Wpred = mean_width_exact(Xr) if n > dim else float(np.max(D))
    return dict(H=H, W_pred_from_pairs=Wpred, rel_err=float(abs(H - Wpred) / Wpred),
                mds_eigs=[float(x) for x in eig[:dim + 2]])


def run():
    rng = np.random.default_rng(9301)
    out = {}
    # 1. Crofton normalisation by hyperplane Monte Carlo (pairs and multipartite from one measure)
    cro = {}
    for name, S in {**CONFIGS2, **CONFIGS3}.items():
        dim = S.shape[1]
        nH = 400000
        u = rng.normal(size=(nH, dim)); u /= np.linalg.norm(u, axis=1, keepdims=True)
        proj = S @ u.T
        cD = {2: np.pi / 2, 3: 2.0}[dim]            # 1/E|u_1|
        span = proj.max(0) - proj.min(0)
        W_mc = cD * float(np.mean(span))
        cro[name] = dict(W_exact=mean_width_exact(S), W_hyperplane_mc=W_mc)
    out["crofton"] = cro
    # 2. Underdetermination of cut measures by pairwise distances (four points)
    pts = range(4)
    singles = [frozenset([i]) for i in pts]
    balanced = [frozenset(c) for c in ([0, 1], [0, 2], [0, 3])]
    def dist(cuts, w):
        return {(i, j): sum(w for C in cuts if (i in C) != (j in C)) for i in pts for j in pts if i < j}
    def Hall(cuts, w):
        return sum(w for C in cuts if 0 < len(C) < 4)
    out["underdetermination"] = dict(dA=dist(singles, 0.5)[(0, 1)], dB=dist(balanced, 0.5)[(0, 1)],
                                     HA=Hall(singles, 0.5), HB=Hall(balanced, 0.5),
                                     tetrahedron=3 * np.arccos(-1 / 3) / np.pi,
                                     euclidean_singleton_weight=0.5 - (2 - 3 * np.arccos(-1 / 3) / np.pi),
                                     euclidean_balanced_weight=2 - 3 * np.arccos(-1 / 3) / np.pi)
    # 3. Moebius recovery of a cut measure from all-subset valuations
    n = 5
    allcuts = [frozenset(c) for r in range(1, n) for c in itertools.combinations(range(n), r) if 0 in c]
    mu = {C: rng.random() for C in allcuts}
    def Hval(T):
        return sum(m for C, m in mu.items() if (set(T) & C) and (set(T) - C))
    # oriented measure g(T) = sum over oriented cuts containing T; from H: mu(cuts not splitting T)
    total = sum(mu.values())
    rec = {}
    for C in allcuts:
        # mu_C = sum_{T superset of C} (-1)^{|T\C|} g(T), g(T) = mu(oriented sides containing T)
        val = 0.0
        rest = [k for k in range(n) if k not in C]
        for r in range(len(rest) + 1):
            for add in itertools.combinations(rest, r):
                T = set(C) | set(add)
                g = (total - Hval(T)) if len(T) > 0 else 2 * total      # unsplit cuts = cuts with T on one side
                # each unsplit unordered cut contributes once (T on exactly one side unless T empty)
                val += (-1) ** r * g
        rec[C] = val
    # with singleton-unsplit counting, the inversion returns mu_C for the side C (the other side's
    # contribution vanishes because it does not contain C)
    out["moebius_cut_recovery_max_err"] = float(max(abs(rec[C] - mu[C]) for C in allcuts if len(C) < n))
    # 4. Direct-sum obstruction with explicit tensors on parties (A,B,C,D); cuts C1=(AB|CD), C2=(AC|BD)
    def flat_rank(T, dims, left):
        perm = left + [k for k in range(4) if k not in left]
        M = T.reshape(dims).transpose(perm).reshape(int(np.prod([dims[k] for k in left])), -1)
        return int(np.linalg.matrix_rank(M, tol=1e-10))
    epr_AC = np.zeros((2, 1, 2, 1)); epr_AC[0, 0, 0, 0] = epr_AC[1, 0, 1, 0] = 1
    epr_AB = np.zeros((2, 2, 1, 1)); epr_AB[0, 0, 0, 0] = epr_AB[1, 1, 0, 0] = 1
    def dsum(T, U):
        dT, dU = T.shape, U.shape
        out_t = np.zeros(tuple(a + b for a, b in zip(dT, dU)))
        out_t[tuple(slice(0, a) for a in dT)] = T
        out_t[tuple(slice(a, a + b) for a, b in zip(dT, dU))] = U
        return out_t
    S_ = dsum(epr_AC, epr_AB)
    rT = [flat_rank(epr_AC, epr_AC.shape, [0, 1]), flat_rank(epr_AC, epr_AC.shape, [0, 2])]
    rU = [flat_rank(epr_AB, epr_AB.shape, [0, 1]), flat_rank(epr_AB, epr_AB.shape, [0, 2])]
    rS = [flat_rank(S_, S_.shape, [0, 1]), flat_rank(S_, S_.shape, [0, 2])]
    F = lambda r: float(np.sqrt(r[0] * r[1]))
    out["direct_sum_obstruction"] = dict(ranks_T=rT, ranks_U=rU, ranks_sum=rS, F_T_plus_F_U=F(rT) + F(rU),
                                         F_of_sum=F(rS), superadditive=bool(F(rS) >= F(rT) + F(rU)))
    # 5. Arrival-time walls, Euclidean continuum calibration: convergence with source radius R
    conv = {}
    for name, Spts in {**CONFIGS2, **CONFIGS3}.items():
        dim = Spts.shape[1]
        Sc = Spts - Spts.mean(0)
        rows = []
        for R in (3.0, 10.0, 30.0, 100.0):
            src = euclidean_sources(dim, R, 60000, rng)
            src = src[np.linalg.norm(src, axis=1) > 2.0]          # sources outside the test region
            arr = np.linalg.norm(src[:, None, :] - Sc[None, :, :], axis=2)
            res = prediction_test(arr, Sc, None)
            D, H = wall_valuations(arr, list(range(len(Sc))))
            scale = np.mean([D[a, b] / np.linalg.norm(Sc[a] - Sc[b]) for a in range(len(Sc)) for b in range(a)])
            rows.append(dict(R=R, H_over_scale=H / scale, W_true=mean_width_exact(Sc),
                             pair_metric_rel_dev=float(np.std([D[a, b] / np.linalg.norm(Sc[a] - Sc[b])
                                                               for a in range(len(Sc)) for b in range(a)]) / scale),
                             independent_prediction_rel_err=res["rel_err"]))
        conv[name] = rows
    out["arrival_walls_euclidean"] = conv
    # interior-site freeness: operational betweenness of the centroid
    Sc = CONFIGS2["triangle_interior"] - CONFIGS2["triangle_interior"].mean(0)
    fr = []
    for R in (3.0, 10.0, 30.0, 100.0):
        src = euclidean_sources(2, R, 60000, rng); src = src[np.linalg.norm(src, axis=1) > 2.0]
        arr = np.linalg.norm(src[:, None, :] - Sc[None, :, :], axis=2)
        H3 = float(np.sum(arr[:, :3].max(1) - arr[:, :3].min(1)))
        H4 = float(np.sum(arr.max(1) - arr.min(1)))
        between = float(np.mean((arr[:, 3] >= arr[:, :3].min(1)) & (arr[:, 3] <= arr[:, :3].max(1))))
        fr.append(dict(R=R, H_increase_rel=(H4 - H3) / H3, fraction_sources_with_betweenness=between))
    out["interior_freeness"] = fr
    return out


if __name__ == "__main__":
    save("cuts_geometry", run())
