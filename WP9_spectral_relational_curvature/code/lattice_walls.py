"""WP9E: arrival-time walls from spectral influence in Clifford circuits (calibration + controls).

chi_{x<-c}(t) > 0  <=>  x in supp(U_t Q_c U_t^dag)  (exact Clifford formula of WP8), so the
arrival time a_c(x) = min{t : chi_{x<-c}(t) > 0} is computed by binary symplectic simulation.
Translation-invariant circuits on a torus give a_c(x) = A(x - c) from one source; random
circuits are averaged over several sources (statistical homogeneity).
"""
from common9 import *
sys.path.insert(0, str(HERE.parents[1] / "WP8_spectral_relational_theory" / "code"))
from propagation_geometry import random_two_qubit_clifford, apply_gate, support   # noqa: E402
from cuts_geometry import mds, mean_width_exact                                     # noqa: E402


def torus_layers(L):
    idx = lambda x, y: (x % L) * L + (y % L)
    h0 = [(idx(x, y), idx(x + 1, y)) for x in range(0, L, 2) for y in range(L)]
    h1 = [(idx(x, y), idx(x + 1, y)) for x in range(1, L, 2) for y in range(L)]
    v0 = [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(0, L, 2)]
    v1 = [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(1, L, 2)]
    return [h0, h1, v0, v1]


def arrival_from(L, origin, T, rng, fixed_gate=None):
    n = L * L
    P = np.zeros((2, 2 * n), dtype=np.uint8); P[0, origin] = 1; P[1, n + origin] = 1
    arr = np.full(n, np.inf)
    layers = torus_layers(L)
    for t in range(T):
        for bonds in layers:
            for (a, b) in bonds:
                M = fixed_gate if fixed_gate is not None else random_two_qubit_clifford(rng)
                apply_gate(P, M, a, b, n)
        sup = support(P[0], n) | support(P[1], n)
        hit = sup & ~np.isfinite(arr)
        arr[hit] = t + 1
    arr[origin] = 0
    arr[~np.isfinite(arr)] = T + 1          # not reached within T steps
    return arr


def displacement_table(L, arrs_with_origins):
    """Average A(dx, dy) over sources (torus displacement)."""
    A = np.zeros((L, L)); cnt = np.zeros((L, L))
    for origin, arr in arrs_with_origins:
        ox, oy = divmod(origin, L)
        for s in range(L * L):
            x, y = divmod(s, L)
            A[(x - ox) % L, (y - oy) % L] += arr[s]; cnt[(x - ox) % L, (y - oy) % L] += 1
    return A / cnt


def wall_test(A, L, pts, rmin, rmax):
    """Sources at torus displacements with A-arrival in [rmin, rmax] from the configuration centre."""
    pts = np.asarray(pts)
    src = []
    for dx in range(-L // 2, L // 2):
        for dy in range(-L // 2, L // 2):
            a0 = A[dx % L, dy % L]
            if rmin <= a0 <= rmax:
                src.append((dx, dy))
    arr = np.array([[A[(px - sx) % L, (py - sy) % L] for (px, py) in pts] for (sx, sy) in src])
    n = len(pts)
    D = np.array([[np.sum(np.abs(arr[:, a] - arr[:, b])) for b in range(n)] for a in range(n)])
    H = float(np.sum(arr.max(1) - arr.min(1)))
    Xr, eig = mds(D, 2)
    Wpred = mean_width_exact(Xr)
    return dict(sources=len(src), H=H, W_pred_from_pairs=Wpred, rel_err=float(abs(H - Wpred) / Wpred),
                mds_eig_ratio=float(eig[2] / eig[0]) if eig[0] > 0 else None,
                min_eig=float(eig.min()), diag_over_side=float(np.mean([D[0, 2], D[1, 3]]) / np.mean([D[0, 1], D[1, 2], D[2, 3], D[3, 0]])))


def run():
    rng = np.random.default_rng(9401)
    L, T = 48, 20
    out = {}
    cache = RESULTS / "lattice_tables.npz"
    if cache.exists():
        z = np.load(cache); Arand, Adet = z["Arand"], z["Adet"]
    else:
        origins = [0, (L // 2) * L + L // 2, 7 * L + 31]
        rand = [(o, arrival_from(L, o, T, rng)) for o in origins]
        Arand = displacement_table(L, rand)
        gate = random_two_qubit_clifford(np.random.default_rng(5))
        det = [(0, arrival_from(L, 0, T, rng, fixed_gate=gate))]
        Adet = displacement_table(L, det)
        np.savez(cache, Arand=Arand, Adet=Adet)
    sq = [(0, 0), (6, 0), (6, 6), (0, 6)]                     # square, side 6 sites
    out["random_clifford_square"] = wall_test(Arand, L, sq, 10, 16)
    out["deterministic_clifford_square"] = wall_test(Adet, L, sq, 10, 16)
    # front shape: axis versus diagonal arrival at equal Euclidean radius 12
    def shape(A):
        ax = np.mean([A[12, 0], A[0, 12], A[-12 % L, 0], A[0, -12 % L]])
        dg = np.mean([A[8, 8], A[-8 % L, 8], A[8, -8 % L], A[-8 % L, -8 % L]])
        return dict(axis=float(ax), diagonal=float(dg), ratio=float(dg / ax))
    out["front_shape"] = dict(random=shape(Arand), deterministic=shape(Adet))
    # all-to-all control: n = 128 qubits, random matchings, arrival times from every source
    n = 128; TA = 10
    arrA = np.zeros((n, n))
    for c in range(n):
        P = np.zeros((2, 2 * n), dtype=np.uint8); P[0, c] = 1; P[1, n + c] = 1
        arr = np.full(n, np.inf); arr[c] = 0
        rr = np.random.default_rng(1000)      # same circuit for every source
        for t in range(TA):
            for _ in range(2):
                perm = rr.permutation(n)
                for k in range(n // 2):
                    apply_gate(P, random_two_qubit_clifford(rr), int(perm[2 * k]), int(perm[2 * k + 1]), n)
            sup = support(P[0], n) | support(P[1], n)
            hit = sup & ~np.isfinite(arr); arr[hit] = t + 1
        arrA[c] = arr
    arrA[~np.isfinite(arrA)] = TA + 1
    D = np.array([[np.sum(np.abs(arrA[:, a] - arrA[:, b])) for b in range(n)] for a in range(n)])
    Xr, eig = mds(D, 3)
    pos = eig[eig > 0]
    out["all_to_all"] = dict(top3_variance_fraction=float(np.sum(eig[:3]) / np.sum(pos)),
                             negative_eig_mass=float(-np.sum(eig[eig < 0]) / np.sum(pos)),
                             mean_pair_distance=float(D[np.triu_indices(n, 1)].mean()),
                             cv_pair_distance=float(D[np.triu_indices(n, 1)].std() / D[np.triu_indices(n, 1)].mean()))
    # random 4-point subsets: H versus mean width predicted from a 2D MDS of their own distances
    errs = []
    for _ in range(50):
        S = rng.choice(n, 4, replace=False)
        sub = arrA[:, S]
        Dd = np.array([[np.sum(np.abs(sub[:, a] - sub[:, b])) for b in range(4)] for a in range(4)])
        H = float(np.sum(sub.max(1) - sub.min(1)))
        X3, e3 = mds(Dd, 3)
        errs.append(abs(H - mean_width_exact(X3 + 1e-9 * rng.normal(size=X3.shape))) / H)
    out["all_to_all"]["four_point_prediction_rel_err_mean"] = float(np.mean(errs))
    return out


if __name__ == "__main__":
    save("lattice_walls", run())
