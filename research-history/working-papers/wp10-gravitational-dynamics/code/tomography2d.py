"""WP10A: operational metric tomography on curved calibrations (2D spatial sections).

Microscopic model: a quantum harmonic lattice  H = sum_x pi_x^2/(2 m_x) + sum_<xy> (phi_x-phi_y)^2/(2 delta^2).
The commutator [phi_x(t), pi_c(0)] = i G_xc(t) obeys the linear Heisenberg equation
m_x d^2 G/dt^2 = (Lattice Laplacian) G, so the Gaussian (quadratic) spectral influence of c on x is a
function of |G_xc(t)|.  Masses m_x = e^{2 sigma(x)} encode a hidden conformally flat metric
g = e^{2 sigma} delta (2D Laplace-Beltrami with unit couplings).  The reconstruction receives only arrival
times a_c(x) of influence (time of peak |G|) from several sources, and the lattice adjacency (as a chart).

(1) Inverse eikonal: optical inverse metric G^{ab} from G^{ab} p_a p_b = 1, p = grad a_c (least squares,
    >= 3 sources in 2D).  Insensitive to constant arrival offsets (thresholds) because it uses gradients.
(2) Curvature, method A: Gaussian curvature of the reconstructed metric (Brioschi formula).
(3) Curvature, method B: Regge deficits on a coarse mesh with edge lengths from operational pair arrivals
    (sources at mesh vertices, local windows), with source-specific arrival offsets removed.
"""
import json
from pathlib import Path
import numpy as np

RES = Path(__file__).resolve().parent / "results"
REGGE = True
DELTA = 0.015


def save(name, data):
    RES.mkdir(exist_ok=True)
    (RES / f"{name}.json").write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(RES / f"{name}.json")


METRICS = {
    "flat": dict(sigma=lambda x, y: 0 * x, K=lambda x, y: 0 * x, box=2.4, region=0.6, rsrc=1.4),
    "sphere": dict(sigma=lambda x, y: np.log(2 / (1 + x * x + y * y)), K=lambda x, y: 1 + 0 * x, box=2.4, region=0.6, rsrc=1.4),
    "hyperbolic": dict(sigma=lambda x, y: np.log(2 / (1 - np.minimum(x * x + y * y, 0.97))), K=lambda x, y: -1 + 0 * x, box=0.95, region=0.3, rsrc=0.7),
    "cone": dict(sigma=lambda x, y: -0.2 * 0.5 * np.log(x * x + y * y + 0.05 ** 2), K=None, box=2.4, region=0.6, rsrc=1.4,
                 total_curvature=2 * np.pi * 0.2),
    "bump": dict(sigma=lambda x, y: 0.3 * np.exp(-(x * x + y * y) / 0.3 ** 2), K=None, box=2.4, region=0.6, rsrc=1.4),
    # anisotropic Riemannian control: y-couplings 1.6x stronger -> G^{ab} = diag(1, 1.6), K = 0
    "anisotropic": dict(sigma=lambda x, y: 0 * x, K=lambda x, y: 0 * x, box=2.4, region=0.6, rsrc=1.4, aniso=1.6),
}


def K_conformal(sig, x, y, h=1e-4):
    lap = (sig(x + h, y) + sig(x - h, y) + sig(x, y + h) + sig(x, y - h) - 4 * sig(x, y)) / h ** 2
    return -np.exp(-2 * sig(x, y)) * lap


def simulate(sig, box, delta, src, T, window=None, aniso=1.0):
    """Return peak-arrival map over the grid for a source at src (coordinates)."""
    xs = np.arange(-box, box + delta / 2, delta)
    if window is not None:
        xs_x = xs[(xs > src[0] - window) & (xs < src[0] + window)]
        xs_y = xs[(xs > src[1] - window) & (xs < src[1] + window)]
    else:
        xs_x = xs_y = xs
    X, Y = np.meshgrid(xs_x, xs_y, indexing="ij")
    m = np.exp(2 * sig(X, Y))
    dt = 0.4 * delta * np.sqrt(m.min() / aniso)
    w = 1.5 * delta
    phi = np.zeros_like(X); vel = np.exp(-((X - src[0]) ** 2 + (Y - src[1]) ** 2) / (2 * w * w)) / m
    peak = np.zeros_like(X); tpk = np.zeros_like(X)
    steps = int(T / dt)
    phi_prev = phi - dt * vel
    if window is None:
        edge = np.minimum(np.minimum(X - xs_x[0], xs_x[-1] - X), np.minimum(Y - xs_y[0], xs_y[-1] - Y))
        gam = np.clip(1 - edge / (0.25 * box), 0, 1) ** 2 * 0.08
    else:
        gam = 0.0
    a_prev = np.zeros_like(X); before = np.zeros_like(X); after = np.zeros_like(X)
    pending = np.zeros(X.shape, bool)
    for n in range(steps):
        lap = np.zeros_like(phi)
        lap[1:-1, 1:-1] = (phi[2:, 1:-1] + phi[:-2, 1:-1] - 2 * phi[1:-1, 1:-1]
                           + aniso * (phi[1:-1, 2:] + phi[1:-1, :-2] - 2 * phi[1:-1, 1:-1])) / delta ** 2
        phi_new = phi + (1 - gam) * (phi - phi_prev) + dt * dt * lap / m
        phi_prev, phi = phi, phi_new
        a = np.abs(phi)
        upd = a > peak
        fin = pending & ~upd
        after[fin] = a[fin]; pending[fin] = False
        before[upd] = a_prev[upd]; peak[upd] = a[upd]; tpk[upd] = (n + 1) * dt; pending[upd] = True
        a_prev = a
    # sub-step parabolic refinement of the peak time (removes dt quantisation of the arrival map)
    den = before - 2 * peak + after
    ok = (~pending) & (den < 0)
    shift = np.zeros_like(tpk)
    shift[ok] = 0.5 * dt * (before[ok] - after[ok]) / den[ok]
    tpk = tpk + np.clip(shift, -dt, dt)
    return xs_x, xs_y, tpk, peak


def inverse_eikonal(arrs, delta):
    """arrs: list of arrival maps on a common grid. Returns G^{ab} maps and residuals."""
    grads = [np.gradient(a, delta) for a in arrs]
    A = np.stack([np.stack([g[0] ** 2, 2 * g[0] * g[1], g[1] ** 2], -1) for g in grads], -2)   # (nx,ny,ns,3)
    AtA = np.einsum("...ki,...kj->...ij", A, A); Atb = A.sum(-2)
    G = np.einsum("...ij,...j->...i", np.linalg.pinv(AtA, rcond=1e-10), Atb)
    res = np.sqrt(np.mean((np.einsum("...ki,...i->...k", A, G) - 1) ** 2, -1))
    M = np.stack([np.stack([G[..., 0], G[..., 1]], -1), np.stack([G[..., 1], G[..., 2]], -1)], -2)
    posdef = np.linalg.eigvalsh(M).min(-1) > 0
    return G, res, posdef


def polyfit2d(X, Y, Z, deg):
    """Least-squares polynomial fit of total degree deg (smoothness prior, no geometric input)."""
    cols = [(i, j) for i in range(deg + 1) for j in range(deg + 1 - i)]
    s = max(np.abs(X).max(), np.abs(Y).max())
    A = np.stack([(X / s).ravel() ** i * (Y / s).ravel() ** j for i, j in cols], 1)
    c, *_ = np.linalg.lstsq(A, Z.ravel(), rcond=None)
    return (A @ c).reshape(Z.shape)


def brioschi(E, F, Gm, h):
    """Gaussian curvature of ds^2 = E dx^2 + 2F dx dy + G dy^2 on a grid (Brioschi formula)."""
    d = lambda f, ax: np.gradient(f, h, axis=ax)
    Ex, Ey, Fx, Fy, Gx, Gy = d(E, 0), d(E, 1), d(F, 0), d(F, 1), d(Gm, 0), d(Gm, 1)
    Eyy = d(Ey, 1); Gxx = d(Gx, 0); Fxy = d(Fx, 1)
    M1 = np.stack([np.stack([-0.5 * Eyy + Fxy - 0.5 * Gxx, 0.5 * Ex, Fx - 0.5 * Ey], -1),
                   np.stack([Fy - 0.5 * Gx, E, F], -1), np.stack([0.5 * Gy, F, Gm], -1)], -2)
    M2 = np.stack([np.stack([0 * E, 0.5 * Ey, 0.5 * Gx], -1), np.stack([0.5 * Ey, E, F], -1),
                   np.stack([0.5 * Gx, F, Gm], -1)], -2)
    return (np.linalg.det(M1) - np.linalg.det(M2)) / (E * Gm - F * F) ** 2


def gauss_bonnet_disc(E, F, Gm, xs, rho, smooth=3, npts=720):
    """Method C: int_D K dA = 2 pi - oint k_g ds for the coordinate circle |x| = rho, using only the
    reconstructed metric and its FIRST derivatives (Christoffel symbols) along the curve."""
    from scipy.ndimage import gaussian_filter
    from scipy.interpolate import RegularGridInterpolator as RGI
    h = xs[1] - xs[0]
    comps = [gaussian_filter(q, smooth) for q in (E, F, Gm)]
    ders = [[np.gradient(q, h, axis=a) for a in (0, 1)] for q in comps]
    I = lambda f: RGI((xs, xs), f)
    t = np.linspace(0, 2 * np.pi, npts, endpoint=False)
    P = np.stack([rho * np.cos(t), rho * np.sin(t)], 1)
    g11, g12, g22 = (I(q)(P) for q in comps)
    dg = [[I(d)(P) for d in row] for row in ders]          # dg[comp][axis]
    def gcomp(i, j):
        return (g11, g12, g22)[{(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 2}[(i, j)]]
    def dgc(i, j, k):
        return dg[{(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 2}[(i, j)]][k]
    det = g11 * g22 - g12 ** 2
    ginv = [[g22 / det, -g12 / det], [-g12 / det, g11 / det]]
    v = np.stack([-rho * np.sin(t), rho * np.cos(t)], 0)
    acc = np.stack([-rho * np.cos(t), -rho * np.sin(t)], 0)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                Gam = sum(0.5 * ginv[a][d] * (dgc(d, c, b) + dgc(d, b, c) - dgc(b, c, d)) for d in range(2))
                acc[a] = acc[a] + Gam * v[b] * v[c]
    vv = sum(gcomp(i, j) * v[i] * v[j] for i in range(2) for j in range(2))
    kds = -np.sqrt(det) * (acc[0] * v[1] - acc[1] * v[0]) / vv
    return float(2 * np.pi - kds.mean() * 2 * np.pi)


def true_total_K(sig, rho, n=400):
    r = np.linspace(1e-4, rho, n); th = np.linspace(0, 2 * np.pi, 361)[:-1]
    R, TH = np.meshgrid(r, th, indexing="ij")
    X, Y = R * np.cos(TH), R * np.sin(TH)
    f = K_conformal(sig, X, Y) * np.exp(2 * sig(X, Y)) * R
    return float(np.trapezoid(f.mean(1) * 2 * np.pi, r))


def regge2d(sig, box, region, h, delta):
    """Operational pair distances on a coarse mesh -> Regge deficits."""
    nodes = np.arange(-region, region + h / 2, h)
    n = len(nodes)
    dist = {}
    offsets = {}
    for i in range(n):
        for j in range(n):
            src = (nodes[i], nodes[j])
            xs, ys, tpk, _ = simulate(sig, box, delta, src, T=2.6 * h * np.exp(sig(*src)) + 0.05, window=2.4 * h)
            look = lambda p: tpk[np.argmin(abs(xs - p[0])), np.argmin(abs(ys - p[1]))]
            offs = []
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= i + 2 * dx < n and 0 <= j + 2 * dy < n:
                    a1 = look((nodes[i + dx], nodes[j + dy])); a2 = look((nodes[i + 2 * dx], nodes[j + 2 * dy]))
                    offs.append(2 * a1 - a2)
            offsets[(i, j)] = float(np.median(offs))
            for dx, dy in ((1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)):
                if 0 <= i + dx < n and 0 <= j + dy < n:
                    dist[((i, j), (i + dx, j + dy))] = look((nodes[i + dx], nodes[j + dy]))
    L = {}
    for (p, q), a in dist.items():
        key = tuple(sorted((p, q)))
        L.setdefault(key, []).append(a - offsets[p])
    L = {k: float(np.mean(v)) for k, v in L.items()}
    # exact reference lengths: integrate e^sigma along the straight segment (short edges)
    def exact_len(p, q):
        s = np.linspace(0, 1, 41)
        P = np.array([nodes[p[0]], nodes[p[1]]]); Q = np.array([nodes[q[0]], nodes[q[1]]])
        pts = P[None] + s[:, None] * (Q - P)[None]
        return float(np.trapezoid(np.exp(sig(pts[:, 0], pts[:, 1])), s) * np.linalg.norm(Q - P))
    tris = []
    for i in range(n - 1):
        for j in range(n - 1):
            tris.append(((i, j), (i + 1, j), (i + 1, j + 1)))
            tris.append(((i, j), (i, j + 1), (i + 1, j + 1)))
    def angles(tri, lenf):
        a, b, c = tri
        lab, lbc, lca = lenf(a, b), lenf(b, c), lenf(c, a)
        A = np.arccos(np.clip((lab ** 2 + lca ** 2 - lbc ** 2) / (2 * lab * lca), -1, 1))
        B = np.arccos(np.clip((lab ** 2 + lbc ** 2 - lca ** 2) / (2 * lab * lbc), -1, 1))
        return {a: A, b: B, c: np.pi - A - B}
    op = lambda p, q: L[tuple(sorted((p, q)))]
    ex = lambda p, q: exact_len(p, q)
    out = {}
    for name, lf in (("operational", op), ("exact_lengths", ex)):
        ang = {}
        for t in tris:
            for v, a in angles(t, lf).items():
                ang[v] = ang.get(v, 0.0) + a
        defs = {v: 2 * np.pi - a for v, a in ang.items() if 0 < v[0] < n - 1 and 0 < v[1] < n - 1}
        out[name] = defs
    # continuum reference: integral of K over dual cells ~ K(v) * (area of dual cell)
    Kf = (lambda x, y: K_conformal(sig, x, y))
    ref = {}
    for v in out["exact_lengths"]:
        x, y = nodes[v[0]], nodes[v[1]]
        ref[v] = float(Kf(x, y) * np.exp(2 * sig(x, y)) * h * h)
    keys = sorted(out["exact_lengths"])
    return dict(sum_deficit_operational=float(sum(out["operational"][k] for k in keys)),
                sum_deficit_exact_lengths=float(sum(out["exact_lengths"][k] for k in keys)),
                sum_K_dA_reference=float(sum(ref[k] for k in keys)),
                corr_operational_vs_reference=float(np.corrcoef([out["operational"][k] for k in keys], [ref[k] for k in keys])[0, 1]) if np.std([ref[k] for k in keys]) > 1e-12 else None,
                max_abs_deficit_operational=float(max(abs(out["operational"][k]) for k in keys)),
                rms_deficit_error=float(np.sqrt(np.mean([(out["operational"][k] - ref[k]) ** 2 for k in keys]))),
                n_interior=len(keys))


def run():
    out = {}
    for name, spec in METRICS.items():
        sig, box, region = spec["sigma"], spec["box"], spec["region"]
        delta = DELTA if box > 1 else DELTA / 2.5
        R0 = spec["rsrc"]
        srcs = [(R0 * np.cos(t), R0 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 9)[:-1]]
        cache = RES / f"tomo_cache_{name}.npz"
        arrs = []
        if cache.exists():
            z = np.load(cache); arrs = list(z["arrs"]); xs = z["xs"]; srcs = []
        for s in srcs:
            pathT = np.max([np.trapezoid(np.exp(sig(*(np.array(s)[:, None] + np.linspace(0, 1, 200)[None] * (np.array(q) - np.array(s))[:, None]))), np.linspace(0, 1, 200)) * np.hypot(q[0] - s[0], q[1] - s[1]) for q in ((region, region), (-region, region), (region, -region), (-region, -region))])
            xs, ys, tpk, _ = simulate(sig, box, delta, s, T=1.15 * pathT * (1.0 if "aniso" not in spec else 1.0),
                                      aniso=spec.get("aniso", 1.0))
            arrs.append(tpk)
        if not cache.exists():
            np.savez_compressed(cache, arrs=np.array(arrs), xs=xs)
        sel = np.where(np.abs(xs) <= region + 1e-9)[0]
        sub = [a[np.ix_(sel, sel)] for a in arrs]
        # threshold-offset robustness: add a constant offset to every arrival map
        from scipy.ndimage import gaussian_filter
        sub = [gaussian_filter(a, 3)[np.ix_(sel, sel)] for a in arrs]
        G, res, pos = inverse_eikonal(sub, delta)
        G2, _, _ = inverse_eikonal([a + 0.37 for a in sub], delta)
        X, Y = np.meshgrid(xs[sel], xs[sel], indexing="ij")
        detG = G[..., 0] * G[..., 2] - G[..., 1] ** 2
        E = G[..., 2] / detG; F = -G[..., 1] / detG; Gm = G[..., 0] / detG     # metric = inverse of G^{ab}
        true = np.exp(2 * sig(X, Y))
        if "aniso" in spec:   # true metric diag(1, 1/aniso) * e^{2 sigma}; compare G^{ab} directly
            rec_aniso = dict(G_xx=float(np.median(G[..., 0])), G_xy=float(np.median(G[..., 1])), G_yy=float(np.median(G[..., 2])),
                             G_ratio=float(np.median(G[..., 2] / G[..., 0])), G_ratio_true=spec["aniso"])
            Gm = Gm * spec["aniso"]
        inner = (slice(5, -5), slice(5, -5))
        relerr = np.abs(np.stack([E - true, F, Gm - true], -1))[inner] / true[inner][..., None]
        # a uniform scale (lattice group-velocity factor) is unidentifiable: optical metric only
        scale = float(np.median((E + Gm)[inner] / (2 * true[inner])))
        relerr_s = np.abs(np.stack([E / scale - true, F / scale, Gm / scale - true], -1))[inner] / true[inner][..., None]
        Kt = K_conformal(sig, X, Y)
        core = (slice(8, -8), slice(8, -8))
        Kfit = {}
        for deg in (4, 6, 8):
            Ef, Ff, Gf = (polyfit2d(X, Y, q, deg) for q in (E, F, Gm))
            Kfit[deg] = brioschi(Ef, Ff, Gf, delta)
        Ks = Kfit[6]
        # Gauss-Bonnet total over the core (int K dA, area element sqrt(EG-F^2)) - compare with truth
        dA = np.sqrt(np.abs(E * Gm - F * F)) * delta * delta
        dAt = true * delta * delta
        rec = dict(metric_rel_err_median=float(np.median(relerr)), metric_rel_err_max=float(relerr.max()),
                   uniform_scale=scale, metric_rel_err_after_scale_median=float(np.median(relerr_s)),
                   eikonal_rms_residual=float(np.median(res[inner])),
                   positive_definite_fraction=float(pos[inner].mean()),
                   offset_invariance=float(np.abs(G2 - G)[inner].max()),
                   K_true_mean=float(Kt[core].mean()),
                   K_brioschi_mean={d: float(Kfit[d][core].mean()) for d in Kfit},
                   K_rms_err={d: float(np.sqrt(np.mean((Kfit[d] - Kt)[core] ** 2))) for d in Kfit},
                   int_K_dA_true=float((Kt * dAt)[core].sum()), int_K_dA_tomography=float((Ks * dA)[core].sum()))
        rhos = (0.15, 0.25) if box < 1 else (0.3, 0.5)
        rec["gauss_bonnet"] = {str(r): dict(tomography=gauss_bonnet_disc(E, F, Gm, xs[sel], r),
                                            exact_metric=gauss_bonnet_disc(true, 0 * true, true, xs[sel], r),
                                            true=true_total_K(sig, r)) for r in rhos}
        if "aniso" in spec:
            rec["anisotropic_G"] = rec_aniso
        if REGGE:
            hmesh = 0.1 if box > 1 else 0.05
            rec["regge"] = regge2d(sig, box, region, hmesh, 0.01 if box > 1 else 0.005)
        out[name] = rec
        print(name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in rec.items() if k != "regge"}, flush=True)
    return out


def finsler_control(delta=0.015, region=0.6, R0=1.4):
    """Support (strict light-cone) arrival of a generic nearest-neighbour circuit on the square lattice is the
    graph distance |x-c|_1.  Its speed function is not a quadratic form, so the inverse eikonal must fail and
    flag it (large residual), whereas the group-velocity arrival of the same lattice is isotropic."""
    xs = np.arange(-region, region + delta / 2, delta)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    srcs = [(R0 * np.cos(t), R0 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 9)[:-1]]
    out = {}
    for p in (2, 4, 1):
        arrs = [(np.abs(X - s[0]) ** p + np.abs(Y - s[1]) ** p) ** (1 / p) for s in srcs]
        grads = [np.gradient(a, delta) for a in arrs]
        A = np.stack([np.stack([g[0] ** 2, 2 * g[0] * g[1], g[1] ** 2], -1) for g in grads], -2)
        sv = np.linalg.svd(A, compute_uv=False)
        G, res, pos = inverse_eikonal(arrs, delta)
        out[f"p={p}"] = dict(eikonal_residual_median=float(np.median(res)), posdef_fraction=float(pos.mean()),
                             min_singular_value_median=float(np.median(sv[..., -1])))
    out["note"] = ("p=2: quadratic (Riemannian) control, residual ~0; p=4: smooth Finsler, residual flags the "
                   "non-quadratic speed function; p=1: support arrival of a nearest-neighbour circuit (graph "
                   "distance), gradients take only the four values (+-1,+-1): the quadratic fit is rank-deficient "
                   "(a one-parameter family fits exactly), so it is flagged by non-uniqueness, not by residual.")
    return out


if __name__ == "__main__":
    out = run()
    out["finsler_control"] = finsler_control()
    print(out["finsler_control"])
    save("tomography2d", out)
