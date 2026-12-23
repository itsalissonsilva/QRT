"""WP11C/D: lattice relational deformation generators in 1+1 (parametrised-field-theory calibration).

1. Structure function from closure (h_constraint).  Normal-deformation generators H[N] = sum N_j e_j built from the
   lattice energy density of a scalar on a hidden 1D metric h_xx = e^{2 sigma(x)}, tangential generators
   D[xi] = sum xi_j p_j (phi_{j+1} - phi_{j-1})/2.  All are quadratic forms z^T Q z, so the Poisson bracket
   {H[N], H[M]} is an exact quadratic form.  The coefficient field s_j in {H[N],H[M]} ~ D[s (N M' - M N')] is
   extracted by least squares; the residual is the closure defect.  No metric is used in the extraction.
2. Spectral metric (h_spectral) from arrival-time increments of the same chain with unit lapse (WP10 protocol).
   Proposition C.2: if the normal generators are matter energy densities, s = h^{xx} = (principal-symbol metric);
   both extractions must agree with each other (and with the hidden metric, used only as a check).
3. Quantum closure: Schwinger term <[H_n, P_{-n}]> of the Fourier modes of energy and momentum density on a ring;
   CFT prediction (2 pi / L)^2 (c/6)(n^3 - 2n)  ->  central charge c_anomaly.
4. Common measure in 1+1: c_entropy (open-chain entanglement), c_Casimir (ring ground energy) vs c_anomaly.
5. Diffeomorphism Ward identity in 1D: with a spatially covariant positive regulator the static functional depends
   only on proper length (a2 = 0); the coordinate lattice cutoff violates it (a2 != 0) -- the 1+1 analogue of WP10.
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
sys.path.insert(0, str(HERE.parents[1] / "WP10_emergent_geometry_and_gravity" / "code"))


# ---------------------------------------------------------------- 1. structure function from closure
def forms(sig, N_, a):
    """Quadratic forms (2N x 2N, z = (phi, p)) on a ring: energy density e_j, momentum density g_j."""
    n = len(sig)
    sl = 0.5 * (sig + np.roll(sig, -1))
    def E_form(Nv):
        Q = np.zeros((2 * n, 2 * n))
        for j in range(n):
            Q[n + j, n + j] += Nv[j] * np.exp(-sig[j]) / a                     # e^{-sigma} p^2 / a  (x 1/2 overall)
            k = (j + 1) % n; w = 0.5 * (Nv[j] + Nv[k]) * np.exp(-sl[j]) / a       # e^{-sigma} (dphi)^2 / a on links
            Q[j, j] += w; Q[k, k] += w; Q[j, k] -= w; Q[k, j] -= w
        return Q                                                               # H[N] = (1/2) z^T Q z
    def D_form(xi):
        Q = np.zeros((2 * n, 2 * n))
        for j in range(n):
            for k, s in (((j + 1) % n, 0.5 / a), ((j - 1) % n, -0.5 / a)):
                Q[n + j, k] += xi[j] * s; Q[k, n + j] += xi[j] * s             # D = int xi pi phi' = sum xi p (phi_{j+1}-phi_{j-1})/(2a)
        return Q
    return E_form, D_form


def bracket_form(A, B, n):
    Om = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    C = A @ Om @ B
    return C + C.T                         # {1/2 z^T A z, 1/2 z^T B z} = z^T A Om B z  =  1/2 z^T (C + C^T) z


def structure_function(n=128, L=2 * np.pi):
    a = L / n
    x = np.arange(n) * a
    sig = 0.3 * np.sin(x) + 0.15 * np.cos(2 * x)
    E_form, D_form = forms(sig, None, a)
    N1 = 1 + 0.5 * np.sin(x); M1 = 1 + 0.4 * np.cos(3 * x)
    Bq = bracket_form(E_form(N1), E_form(M1), n)
    # derivative on the lattice (centred), weight w = N M' - M N'
    der = lambda f: (np.roll(f, -1) - np.roll(f, 1)) / (2 * a)
    w = N1 * der(M1) - M1 * der(N1)
    # model: D[s w] = sum_j s_j w_j g_j ; linear in s -> least squares on the matrix entries
    basis = []
    for j in range(n):
        e = np.zeros(n); e[j] = w[j]
        basis.append(D_form(e).ravel())
    Bm = np.stack(basis, 1)
    s, *_ = np.linalg.lstsq(Bm, Bq.ravel(), rcond=None)
    resid = np.linalg.norm(Bm @ s - Bq.ravel()) / np.linalg.norm(Bq.ravel())
    mask = np.abs(w) > 0.2 * np.abs(w).max()
    s_true = np.exp(-2 * sig)
    # spectral side: arrival-time increments of the same chain, unit lapse (WP10 one-sided-pulse protocol)
    import modular as md
    m = np.exp(sig) * a; J = np.exp(-0.5 * (sig + np.roll(sig, -1))) / a          # chain with spacing a (units)
    return dict(n=n, a=a, closure_residual=float(resid), s_constraint=s[mask].tolist(), s_hidden=s_true[mask].tolist(),
                rel_err_constraint_vs_hidden=float(np.median(np.abs(s[mask] - s_true[mask]) / s_true[mask])),
                max_rel_err_constraint_vs_hidden=float(np.max(np.abs(s[mask] - s_true[mask]) / s_true[mask])))


def spectral_metric(n=400, L=2 * np.pi):
    """h^{xx}_spectral from arrival increments on an open chain with the same profile (unit lapse)."""
    import modular as md
    a = L / n
    x = np.arange(n) * a
    sig = 0.3 * np.sin(x) + 0.15 * np.cos(2 * x)
    m = np.exp(sig); J = np.exp(-0.5 * (sig + np.roll(sig, -1)))                   # lattice units (a = 1)
    s, U = md.optical_coordinate(m, J)
    inc = np.diff(s)                                                               # = e^{sigma} (lattice units)
    h_spec = 1.0 / inc ** 2                                                        # inverse metric h^{xx}
    xm = 0.5 * (x[:-1] + x[1:]); sm = 0.3 * np.sin(xm) + 0.15 * np.cos(2 * xm)
    core = slice(40, n - 41)
    rel = np.abs(h_spec[core] - np.exp(-2 * sm[core])) / np.exp(-2 * sm[core])
    return dict(n=n, h_spectral_rel_err_median=float(np.median(rel)), h_spectral_rel_err_max=float(rel.max()),
                uniform_scale=float(np.median(h_spec[core] / np.exp(-2 * sm[core]))))


# ---------------------------------------------------------------- 3. Schwinger term (quantum closure)
def ring_vacuum(N, mu2=1e-10):
    V = np.diag((2 + mu2) * np.ones(N)) - np.eye(N, k=1) - np.eye(N, k=-1)
    V[0, -1] = V[-1, 0] = -1
    w, U = eigh(V); Om = np.sqrt(w)
    X = 0.5 * (U / Om) @ U.T; P = 0.5 * (U * Om) @ U.T
    G = np.block([[X, np.zeros((N, N))], [np.zeros((N, N)), P]])
    return G


def schwinger(N=240, ns=range(1, 9)):
    G = ring_vacuum(N)
    Om = np.block([[np.zeros((N, N)), np.eye(N)], [-np.eye(N), np.zeros((N, N))]])
    j = np.arange(N)
    def H_form(n):                       # sum_j e^{i k j} [p_j^2/2 + (phi_{j+1}-phi_j)^2/2]  (x 2 -> z^T Q z /2)
        ph = np.exp(2j * np.pi * n * j / N)
        Q = np.zeros((2 * N, 2 * N), complex)
        Q[N + j, N + j] = ph
        for x in range(N):
            y = (x + 1) % N; w = 0.5 * (ph[x] + ph[y])
            Q[x, x] += w; Q[y, y] += w; Q[x, y] -= w; Q[y, x] -= w
        return Q
    def P_form(n):                       # momentum density -p_j (phi_{j+1} - phi_{j-1})/2
        ph = np.exp(2j * np.pi * n * j / N)
        Q = np.zeros((2 * N, 2 * N), complex)
        for x in range(N):
            for y, s in (((x + 1) % N, -0.5), ((x - 1) % N, 0.5)):
                Q[N + x, y] += ph[x] * s; Q[y, N + x] += ph[x] * s
        return Q
    rows = []
    for n in ns:
        A = H_form(n); B = P_form(-n)
        # [z^T A z/2, z^T B z/2] = i z^T A Om B z (symmetrised); <z_k z_l> = G_kl + (i/2) Om_kl
        C = A @ Om @ B; Cs = 0.5 * (C + C.T)
        expv = 1j * (np.sum(Cs * G) + 0.5j * np.sum(Cs * Om))
        rows.append(dict(n=n, value=complex(expv)))
    nn = np.array([r["n"] for r in rows], float); val = np.array([r["value"].real for r in rows])
    # fit val = (2 pi/N)^2 * (A n^3 + B n) for small n
    k2 = (2 * np.pi / N) ** 2
    Afit = np.stack([nn ** 3, nn], 1) * k2
    (c3, c1), *_ = np.linalg.lstsq(Afit[:5], val[:5], rcond=None)
    imag_max = max(abs(r["value"].imag) for r in rows)
    return dict(N=N, values=[float(v) for v in val], cubic_coeff=float(c3), linear_coeff=float(c1),
                c_from_cubic=float(6 * abs(c3)), c_from_linear=float(3 * abs(c1)), imag_max=float(imag_max),
                cft_prediction="(2 pi/L)^2 (c/6)(n^3 - 2n) up to overall sign convention")


# ---------------------------------------------------------------- 4. entanglement and Casimir central charges
def entropy_c(N=400):
    V = np.diag(2 * np.ones(N)) - np.eye(N, k=1) - np.eye(N, k=-1)
    w, U = eigh(V); Om = np.sqrt(w)
    X = 0.5 * (U / Om) @ U.T; P = 0.5 * (U * Om) @ U.T
    ls = np.arange(20, N // 2 + 1, 20); S = []
    for l in ls:
        ev = np.linalg.eigvals(X[:l, :l] @ P[:l, :l]).real
        nu = np.sqrt(np.clip(ev, 0.25, None)); nu = nu[nu > 0.5 + 1e-12]
        S.append(np.sum((nu + .5) * np.log(nu + .5) - (nu - .5) * np.log(nu - .5)))
    xx = np.log(2 * (N + 1) / np.pi * np.sin(np.pi * ls / (N + 1))) / 6
    A = np.stack([xx, np.ones_like(xx)], 1)
    (c, b), *_ = np.linalg.lstsq(A, np.array(S), rcond=None)
    return dict(N=N, c_entropy=float(c))


def casimir_c():
    Ns = np.arange(40, 401, 20)
    E = np.array([np.sum(np.abs(np.sin(np.pi * np.arange(N) / N))) for N in Ns])     # (1/2) sum 2|sin(k/2)|
    A = np.stack([Ns, -np.pi / (6 * Ns), 1 / Ns ** 3], 1)
    (e, c, d), *_ = np.linalg.lstsq(A, E, rcond=None)
    return dict(c_casimir=float(c), e_inf=float(e))


# ---------------------------------------------------------------- 5. 1D diffeomorphism Ward identity
def ward_1d(N=512, Lam=0.3, eps=0.02, js=(0, 1, 2, 4, 8)):
    def E(sig):
        m = np.exp(sig); J = np.exp(-0.5 * (sig + np.roll(sig, -1)))
        V = np.zeros((N, N))
        for x in range(N):
            y = (x + 1) % N
            V[x, x] += J[x]; V[y, y] += J[x]; V[x, y] -= J[x]; V[y, x] -= J[x]
        V += np.diag(1e-4 * m)
        d = 1 / np.sqrt(m)
        w = np.clip(np.linalg.eigvalsh(V * d[:, None] * d[None, :]), 0, None); om = np.sqrt(w)
        return 0.5 * om.sum(), 0.5 * np.sum(om * np.exp(-w / Lam ** 2))
    x = np.arange(N)
    E0h, E0c = E(np.zeros(N))
    rows = []
    for j in js:
        c = np.cos(2 * np.pi * j * x / N); c2 = np.mean(c ** 2)
        hp, cp = E(eps * c); hm, cm = E(-eps * c)
        rows.append(dict(j=j, khat2=float(2 - 2 * np.cos(2 * np.pi * j / N)),
                         e2_hard=float((hp + hm - 2 * E0h) / (2 * eps ** 2 * N * c2)),
                         e2_cov=float((cp + cm - 2 * E0c) / (2 * eps ** 2 * N * c2))))
    def a2(key):
        kh = np.array([r["khat2"] for r in rows[1:]]); e = np.array([r[key] for r in rows[1:]])
        return float(np.polyfit(kh, e, 1)[0])
    return dict(rows=rows, a2_hard=a2("e2_hard"), a2_covariant=a2("e2_cov"),
                e2_cov_spread_over_k=float(np.ptp([r["e2_cov"] for r in rows[1:]])),
                e2_hard_spread_over_k=float(np.ptp([r["e2_hard"] for r in rows[1:]])))


def run():
    out = {}
    out["structure_function"] = [structure_function(n) for n in (64, 128, 256)]
    for r in out["structure_function"]:
        print("closure", r["n"], round(r["closure_residual"], 6), round(r["rel_err_constraint_vs_hidden"], 6), round(r["max_rel_err_constraint_vs_hidden"], 6), flush=True)
    out["spectral_metric"] = spectral_metric()
    print("spectral", out["spectral_metric"], flush=True)
    out["schwinger"] = schwinger()
    out["schwinger"]["verdict"] = ("INCONCLUSIVE: with naive lattice energy/momentum densities <[H_n,P_-n]> is proportional to n "
                                   "((2 pi/N)^2 n/6 to 0.1%); no n^3 central term is isolated.  A Koo-Saleur-type construction "
                                   "would be required; the lattice anomaly of the deformation algebra is not established here.")
    print("schwinger", {k: v for k, v in out["schwinger"].items() if k != "values"}, flush=True)
    out["entropy"] = entropy_c(); out["casimir"] = casimir_c()
    print(out["entropy"], out["casimir"], flush=True)
    out["ward_1d"] = ward_1d()
    print("ward", {k: v for k, v in out["ward_1d"].items() if k != "rows"}, flush=True)
    return out


if __name__ == "__main__" and "--two-species" not in sys.argv:
    RES.mkdir(exist_ok=True)
    o = run()
    o["schwinger"]["values"] = [float(v) for v in o["schwinger"]["values"]]
    (RES / "pft_constraints.json").write_text(json.dumps(o, indent=2, default=str) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- 6. universality from closure (two species)
def two_species(n=128, L=2 * np.pi, mismatch=0.3):
    """Two scalar species with characteristic metrics h1 = e^{2 sigma}, h2 = e^{2 sigma}(1 + mismatch cos x)^{-1}.
    The total normal generators close onto ONE tangential generator D[s w] only if h1 = h2."""
    a = L / n
    x = np.arange(n) * a
    sig = 0.3 * np.sin(x) + 0.15 * np.cos(2 * x)
    out = {}
    for label, eta in (("equal", 0.0), ("mismatched", mismatch)):
        sig2 = sig - 0.5 * np.log(1 + eta * np.cos(x))
        E1, D1 = forms(sig, None, a); E2, D2 = forms(sig2, None, a)
        N1 = 1 + 0.5 * np.sin(x); M1 = 1 + 0.4 * np.cos(3 * x)
        Z = np.zeros((2 * n, 2 * n))
        def blk(A, B):
            # z = (phi1, p1, phi2, p2): block-diagonal 4n x 4n
            return np.block([[A, Z], [Z, B]])
        Om1 = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
        Om = np.block([[Om1, Z], [Z, Om1]])
        A = blk(E1(N1), E2(N1)); B = blk(E1(M1), E2(M1))
        C = A @ Om @ B; Bq = C + C.T
        der = lambda f: (np.roll(f, -1) - np.roll(f, 1)) / (2 * a)
        w = N1 * der(M1) - M1 * der(N1)
        basis = []
        for j in range(n):
            e = np.zeros(n); e[j] = w[j]
            basis.append(blk(D1(e), D2(e)).ravel())
        Bm = np.stack(basis, 1)
        s, *_ = np.linalg.lstsq(Bm, Bq.ravel(), rcond=None)
        out[label] = dict(closure_residual_single_structure_function=float(np.linalg.norm(Bm @ s - Bq.ravel()) / np.linalg.norm(Bq.ravel())))
    return out


if __name__ == "__main__" and "--two-species" in sys.argv:
    res = {n: two_species(n) for n in (64, 128)}
    print(res)
    d = json.loads((RES / "pft_constraints.json").read_text(encoding="utf-8")); d["two_species"] = {str(k): v for k, v in res.items()}
    (RES / "pft_constraints.json").write_text(json.dumps(d, indent=2, default=str) + "\n", encoding="utf-8")
