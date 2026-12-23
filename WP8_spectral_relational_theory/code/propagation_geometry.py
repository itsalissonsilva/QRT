"""Relational propagation geometry from spectral influence (WP8E/F).

For Clifford circuits the influence measure is exactly computable at large size:
  chi_{j<-o}(t) = (1/3) #{Q in {X,Y,Z} : j in supp(W_t Q_o W_t^dag)},
(Proposition in the manuscript; chi in {0,1/3,2/3,1}).  We define arrival times
  t_eta(o,j) = min{t : chi_{j<-o}(t) >= eta}
and test, WITHOUT using coordinates in the reconstruction: growth dimension of influence
balls, agreement with graph distance, anisotropy, Euclidean four-point tests, all-to-all
controls.  A qubit version of the Dirac quantum walk is simulated exactly to compare the
influence support with the Dirac light cone and with a faster species.
"""
from spectral_core import *

# ---------------------------------------------------------------- binary symplectic Cliffords
def _elementary(op, a, b):
    """4x4 GF(2) matrix on (x_a, x_b, z_a, z_b) for conjugation P -> G P G^dag."""
    M = np.eye(4, dtype=np.uint8)
    xa, xb, za, zb = 0, 1, 2, 3
    if op == "H0":
        M[[xa, za]] = M[[za, xa]]
    elif op == "H1":
        M[[xb, zb]] = M[[zb, xb]]
    elif op == "S0":
        M[za, xa] ^= 1
    elif op == "S1":
        M[zb, xb] ^= 1
    elif op == "CX":
        M[xb, xa] ^= 1
        M[za, zb] ^= 1
    elif op == "XC":
        M[xa, xb] ^= 1
        M[zb, za] ^= 1
    return M


def random_two_qubit_clifford(rng, length=24):
    M = np.eye(4, dtype=np.uint8)
    ops = ["H0", "H1", "S0", "S1", "CX", "XC"]
    for _ in range(length):
        M = (_elementary(ops[rng.integers(6)], 0, 1) @ M) % 2
    return M


def apply_gate(paulis, M, a, b, n):
    """paulis: array (k, 2n) of binary vectors; update columns of qubits a, b."""
    cols = [a, b, n + a, n + b]
    sub = paulis[:, cols]
    paulis[:, cols] = (sub @ M.T) % 2


def support(p, n):
    return (p[:n] | p[n:]).astype(bool)


def evolve_supports(n, layers, origin, rng, T):
    """Forward-evolve X_o, Z_o through T steps; each step = list of layers of (a, b) bonds."""
    P = np.zeros((2, 2 * n), dtype=np.uint8)
    P[0, origin] = 1          # X_o
    P[1, n + origin] = 1      # Z_o
    chi_t = []
    for t in range(T):
        for bonds in layers(t):
            for (a, b) in bonds:
                apply_gate(P, random_two_qubit_clifford(rng), a, b, n)
        sx, sz = support(P[0], n), support(P[1], n)
        sy = support(P[0] ^ P[1], n)
        chi_t.append((sx.astype(int) + sy + sz) / 3.0)
    return np.array(chi_t)          # (T, n)


def arrival(chi_t, eta):
    T, n = chi_t.shape
    arr = np.full(n, np.inf)
    for t in range(T):
        hit = (chi_t[t] >= eta - 1e-12) & ~np.isfinite(arr)
        arr[hit] = t + 1
    return arr


def chain_layers(L):
    ev = [(i, i + 1) for i in range(0, L - 1, 2)]
    od = [(i, i + 1) for i in range(1, L - 1, 2)]
    return lambda t: [ev, od]


def grid_layers(L):
    idx = lambda x, y: x * L + y
    h0 = [(idx(x, y), idx(x + 1, y)) for x in range(0, L - 1, 2) for y in range(L)]
    h1 = [(idx(x, y), idx(x + 1, y)) for x in range(1, L - 1, 2) for y in range(L)]
    v0 = [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(0, L - 1, 2)]
    v1 = [(idx(x, y), idx(x, y + 1)) for x in range(L) for y in range(1, L - 1, 2)]
    return lambda t: [h0, h1, v0, v1]


def matching_layers(n, rng):
    def layers(t):
        out = []
        for _ in range(2):
            perm = rng.permutation(n)
            out.append([(int(perm[2 * k]), int(perm[2 * k + 1])) for k in range(n // 2)])
        return out
    return layers


def growth_fit(arr, tmin, tmax, log_time=True):
    ts = np.arange(tmin, tmax + 1)
    N = np.array([np.sum(arr <= t) for t in ts], float)
    x = np.log(ts) if log_time else ts
    slope = np.polyfit(x, np.log(N), 1)[0]
    return float(slope), N.tolist()


# ---------------------------------------------------------------- qubit Dirac automaton
def dirac_qca(L, ma, shift=1):
    """2 qubits per cell (R_x, L_x), qubit order (R_0, L_0, R_1, L_1, ...).  One step:
    right movers shift by +shift cells, left movers by -shift (qubit permutation), then the coin
    exp(-i ma (XX+YY)/2) on each cell, which equals exp(-i ma X) on the one-excitation sector."""
    n = 2 * L
    d = 2 ** n
    perm_q = list(range(n))
    for x in range(L):
        perm_q[2 * x] = 2 * ((x + shift) % L)
        perm_q[2 * x + 1] = 2 * ((x - shift) % L) + 1
    P = np.zeros((d, d), complex)
    for b in range(d):
        bits = [(b >> (n - 1 - k)) & 1 for k in range(n)]
        nb = [0] * n
        for k in range(n):
            nb[perm_q[k]] = bits[k]
        P[sum(v << (n - 1 - k) for k, v in enumerate(nb)), b] = 1
    coin = expm(-1j * ma * (np.kron(X, X) + np.kron(Y, Y)) / 2)
    C = kron(*[coin] * L)
    return C @ P


def ring_dist(i, j, L):
    return min((i - j) % L, (j - i) % L)


def run():
    out = {}
    rng = np.random.default_rng(8301)
    # 1D chain
    L1 = 241; T1 = 50
    chi1 = evolve_supports(L1, chain_layers(L1), L1 // 2, rng, T1)
    arr1 = arrival(chi1, 1 / 3)
    dist1 = np.abs(np.arange(L1) - L1 // 2)
    fin = np.isfinite(arr1) & (dist1 > 0)
    v1 = np.polyfit(arr1[fin], dist1[fin], 1)[0]
    dim1, _ = growth_fit(arr1, 10, T1)
    out["chain"] = dict(n=L1, steps=T1, growth_dimension=dim1, front_speed_sites_per_step=float(v1),
                        lightcone_violations=int(np.sum((chi1 > 0) & (dist1[None, :] > 2 * (np.arange(T1)[:, None] + 1)))),
                        corr_arrival_vs_distance=float(np.corrcoef(arr1[fin], dist1[fin])[0, 1]),
                        ball_sizes=[int(np.sum(arr1 <= t)) for t in range(1, T1 + 1)])
    # 2D grid
    L2 = 41; T2 = 18; n2 = L2 * L2
    o = (L2 // 2) * L2 + L2 // 2
    chi2 = evolve_supports(n2, grid_layers(L2), o, rng, T2)
    arr2 = arrival(chi2, 1 / 3)
    xs, ys = np.divmod(np.arange(n2), L2)
    dx, dy = xs - L2 // 2, ys - L2 // 2
    man = np.abs(dx) + np.abs(dy); euc = np.sqrt(dx ** 2 + dy ** 2); che = np.maximum(abs(dx), abs(dy))
    fin2 = np.isfinite(arr2) & (man > 0)
    dim2, _ = growth_fit(arr2, 4, T2)
    corr = {name: float(np.corrcoef(arr2[fin2], m[fin2])[0, 1]) for name, m in (("manhattan", man), ("euclidean", euc), ("chebyshev", che))}
    # anisotropy: arrival along axis vs along diagonal at equal Euclidean radius R
    aniso = []
    for R in (6, 8, 10, 12):
        axis = np.mean([arr2[(L2 // 2 + sx * R) * L2 + L2 // 2] for sx in (-1, 1)] +
                       [arr2[(L2 // 2) * L2 + L2 // 2 + sy * R] for sy in (-1, 1)])
        k = int(round(R / np.sqrt(2)))
        diag = np.mean([arr2[(L2 // 2 + sx * k) * L2 + L2 // 2 + sy * k] for sx in (-1, 1) for sy in (-1, 1)])
        aniso.append(dict(R=R, axis=float(axis), diagonal=float(diag), ratio=float(diag / axis)))
    out["grid"] = dict(n=n2, steps=T2, growth_dimension=dim2, correlations=corr, anisotropy=aniso,
                     ball_sizes=[int(np.sum(arr2 <= t)) for t in range(1, T2 + 1)])
    # four-point (square) test from four corner origins, arrival-time distances between corners
    side = 8
    corners = [(L2 // 2 - side // 2, L2 // 2 - side // 2), (L2 // 2 + side // 2, L2 // 2 - side // 2),
               (L2 // 2 + side // 2, L2 // 2 + side // 2), (L2 // 2 - side // 2, L2 // 2 + side // 2)]
    cid = [cx * L2 + cy for cx, cy in corners]
    D = np.zeros((4, 4))
    for a in range(4):
        ch = evolve_supports(n2, grid_layers(L2), cid[a], rng, T2)
        ar = arrival(ch, 1 / 3)
        for b in range(4):
            D[a, b] = ar[cid[b]] if a != b else 0.0
    Ds = (D + D.T) / 2
    sides = [Ds[0, 1], Ds[1, 2], Ds[2, 3], Ds[3, 0]]; diags = [Ds[0, 2], Ds[1, 3]]
    # Cayley-Menger / classical MDS test: Euclidean embeddable iff -1/2 J D^2 J is PSD
    Jc = np.eye(4) - np.ones((4, 4)) / 4
    Bm = -0.5 * Jc @ (Ds ** 2) @ Jc
    out["grid_square_test"] = dict(side_mean=float(np.mean(sides)), diagonal_mean=float(np.mean(diags)),
                                   diag_over_side=float(np.mean(diags) / np.mean(sides)),
                                   euclidean_value=float(np.sqrt(2)), manhattan_value=2.0, chebyshev_value=1.0,
                                   gram_min_eigenvalue=float(np.linalg.eigvalsh(Bm).min()))
    # all-to-all random matchings (no low-dimensional geometry)
    nA = 1024; TA = 12
    chiA = evolve_supports(nA, matching_layers(nA, rng), 0, rng, TA)
    arrA = arrival(chiA, 1 / 3)
    NA = [int(np.sum(arrA <= t)) for t in range(1, TA + 1)]
    slope_log, _ = growth_fit(arrA, 2, 6, log_time=False)
    out["all_to_all"] = dict(n=nA, ball_sizes=NA, exponential_rate_per_step=slope_log,
                             max_arrival=float(np.max(arrA[np.isfinite(arrA)])), reached=int(np.isfinite(arrA).sum()))
    # qubit Dirac automaton: exact spectral influence between cells
    Lc = 5
    dq = []
    for shift in (1, 2):
        for ma in (0.3,):
            U1 = dirac_qca(Lc, ma, shift)
            for t in (1, 2):
                Ut = np.linalg.matrix_power(U1, t)
                P = Process.unitary(Ut, [4] * Lc)
                for j in (0,):
                    row = {}
                    for i in range(Lc):
                        row[str(i)] = chi_gen(P, i, j)
                    dq.append(dict(shift=shift, ma=ma, t=t, j=j, chi_by_input=row,
                                   support_radius=max(ring_dist(i, j, Lc) for i in range(Lc) if row[str(i)] > 1e-10)))
    out["dirac_qca"] = dq
    # one-particle sector of the same automaton = Dirac walk; front speed of the transition density
    fronts = []
    for a in (0.2, 0.1, 0.05):
        m = 0.7; tphys = 2.0; n_steps = int(round(tphys / a)); Lw = 2 * n_steps + 21
        shiftR = np.roll(np.eye(Lw), 1, axis=0); shiftL = np.roll(np.eye(Lw), -1, axis=0)
        S = np.kron(shiftR, np.diag([1, 0])) + np.kron(shiftL, np.diag([0, 1]))
        Uw = np.kron(np.eye(Lw), expm(-1j * m * a * X)) @ S
        psi = np.zeros(2 * Lw, complex); psi[2 * (Lw // 2)] = 1 / np.sqrt(2); psi[2 * (Lw // 2) + 1] = 1 / np.sqrt(2)
        for _ in range(n_steps):
            psi = Uw @ psi
        dens = (abs(psi.reshape(Lw, 2)) ** 2).sum(1) / a
        xpos = (np.arange(Lw) - Lw // 2) * a
        thr = 0.05
        front = float(np.max(np.abs(xpos[dens >= thr])))
        fronts.append(dict(a=a, t=tphys, front_position=front, speed=front / tphys,
                           support_radius=float(np.max(np.abs(xpos[dens > 1e-14])))))
    out["dirac_walk_front"] = fronts
    return out


if __name__ == "__main__":
    save("propagation_geometry", run())
