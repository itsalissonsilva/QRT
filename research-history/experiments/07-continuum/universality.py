"""Species-velocity universality: two analytically controlled models (WP7D).

Model A (exact negative, 1+1 dimensions).  Two Gaussian (Tomonaga-Luttinger) bosons,
H = 1/2 int [Pi^T Pi + (d phi)^T N (d phi)],  N = [[v1^2, g], [g, v2^2]] > 0.
Every term has scaling dimension two, so v1, v2, g are exactly marginal: the
normal-mode velocities u_pm^2 = eig(N) do not flow.  A single light cone occurs
iff v1 = v2 and g = 0; an interaction g != 0 splits even equal bare velocities.

Model B (conditional positive, 3+1 dimensions, one loop).  A Dirac fermion of
velocity v and a real scalar of velocity c with Yukawa coupling g phi psibar psi.
Velocities are defined, before any computation, as the ratio of the spatial to the
temporal coefficient of the 1PI two-point function at Euclidean renormalisation
scale mu (equivalently the dispersion slope at |p| ~ mu).  With L = ln(Lambda/mu):
    fermion: Gamma = i g0 p0 (1 + g^2 a L) + i v g.p (1 + g^2 b L)
    scalar:  Gamma = p0^2 + c^2 p^2 + (g^2 / (4 pi^2 v^3)) (p0^2 + v^2 p^2) L
with a, b the angular integrals below (r = c/v).  This script evaluates them,
checks the Lorentz-invariant limits against the standard anomalous dimensions,
derives the linearised flow of delta = ln(c/v), and integrates it together with
the standard one-loop running dg^2/dL = -5 g^4/(8 pi^2).
"""
from common7 import *
from scipy.integrate import quad, solve_ivp


# ---------- Model A ----------
def gaussian_mode_velocities(v1, v2, g):
    n = np.array([[v1 * v1, g], [g, v2 * v2]])
    w = np.linalg.eigvalsh(n)
    if w.min() <= 0:
        raise ValueError("unstable quadratic form")
    return np.sqrt(w)


def lattice_check(v1, v2, g, sites=400):
    """Independent check: harmonic chain discretisation, small-k slope of the two branches."""
    k = 2 * np.pi * 3 / sites                       # small lattice momentum
    lap = 2 * (1 - np.cos(k))                       # discrete -d^2 symbol (unit spacing)
    n = np.array([[v1 * v1, g], [g, v2 * v2]])
    w = np.sqrt(np.linalg.eigvalsh(n * lap))
    return w / k * (k / 2) / np.sin(k / 2)          # remove the lattice dispersion factor


# ---------- Model B ----------
def angular(fun, r):
    return quad(lambda t: np.sin(t) ** 2 * fun(t) / (np.cos(t) ** 2 + r * r * np.sin(t) ** 2), 0, np.pi,
                epsabs=1e-13, epsrel=1e-13)[0]


PREF = 1 / (4 * np.pi ** 3)        # 4 pi / (2 pi)^4, multiplies 1/v^3


def a_coef(r, v=1.0):
    return PREF / v ** 3 * angular(lambda t: np.sin(t) ** 2 - np.cos(t) ** 2, r)


def b_coef(r, v=1.0):
    return PREF / v ** 3 * angular(lambda t: np.cos(t) ** 2 + np.sin(t) ** 2 / 3, r)


def a_closed(r, v=1.0):
    """Closed form: a(r) = 1 / (4 pi^2 v^3 r (1+r)^2)."""
    return 1 / (4 * np.pi ** 2 * v ** 3 * r * (1 + r) ** 2)


def b_closed(r, v=1.0):
    """Closed form: b(r) = (2r+1) / (12 pi^2 v^3 r (1+r)^2);  b - a = (r-1) / (6 pi^2 v^3 r (1+r)^2)."""
    return (2 * r + 1) / (12 * np.pi ** 2 * v ** 3 * r * (1 + r) ** 2)


def flow_rhs(L, y):
    """y = (ln v, ln c, g^2); nonlinear one-loop velocity flow, LI coupling running."""
    lv, lc, g2 = y
    v, c = np.exp(lv), np.exp(lc)
    r = c / v
    dlv = g2 * (b_coef(r, v) - a_coef(r, v))
    lam = g2 / (4 * np.pi ** 2 * v ** 3)
    dlc = 0.5 * lam * (v * v / (c * c) - 1)
    dg2 = -5 * g2 * g2 / (8 * np.pi ** 2)
    return [dlv, dlc, dg2]


def run():
    out = {}
    # Model A
    rows = []
    for v1, v2, g in ((1.0, 1.0, 0.0), (1.0, 1.0, 0.3), (1.0, 1.5, 0.0), (1.0, 1.5, 0.4), (1.0, 1.2, -0.5)):
        u = gaussian_mode_velocities(v1, v2, g)
        rows.append(dict(v1=v1, v2=v2, g=g, u_minus=float(u[0]), u_plus=float(u[1]),
                         lattice_u=[float(x) for x in sorted(lattice_check(v1, v2, g))],
                         common_cone=bool(abs(u[1] - u[0]) < 1e-12)))
    out["model_A_exact_1p1"] = dict(rows=rows, statement=(
        "Exactly marginal Gaussian couplings: normal-mode velocities are scale independent; "
        "one cone iff v1=v2 and g=0. Interaction splits equal bare velocities: u^2 = v^2 +- g."))

    # Model B coefficients
    a1, b1 = a_coef(1.0), b_coef(1.0)
    gamma_psi_expected = 1 / (32 * np.pi ** 2)     # standard LI Yukawa: gamma_psi = g^2/(32 pi^2)
    out["model_B_LI_checks"] = dict(
        a_at_r1=a1, b_at_r1=b1, a_minus_b_at_r1=a1 - b1,
        twice_gamma_psi_expected=2 * gamma_psi_expected,
        scalar_coefficient=1 / (4 * np.pi ** 2), twice_gamma_phi_expected=2 / (8 * np.pi ** 2))
    h = 1e-4
    dba = ((b_coef(1 + h) - a_coef(1 + h)) - (b_coef(1 - h) - a_coef(1 - h))) / (2 * h)
    out["model_B_linearisation"] = dict(
        d_bminusa_dr_at_1_numeric=dba, d_bminusa_dr_at_1_exact=1 / (24 * np.pi ** 2),
        decay_rate_coefficient=1 / (4 * np.pi ** 2) + 1 / (24 * np.pi ** 2),
        decay_rate_exact=7 / (24 * np.pi ** 2),
        log_exponent=7 / 15,
        statement="d delta/dL = -(7/(24 pi^2)) (g^2/v^3) delta + O(delta^2, g^4); "
                  "with g^2(L) = g0^2/(1+5 g0^2 L/(8 pi^2)): delta(L) = delta0 (1+5 g0^2 L/(8 pi^2))^(-7/15).")
    table = []
    for r in (0.5, 0.8, 1.0, 1.25, 2.0):
        table.append(dict(r=r, a=a_coef(r), b=b_coef(r), b_minus_a=b_coef(r) - a_coef(r),
                          closed_form_error=max(abs(a_coef(r) - a_closed(r)), abs(b_coef(r) - b_closed(r)))))
    out["model_B_coefficients"] = table
    # Integrate the nonlinear flow from c/v = 1.2 and compare with the linear power law.
    traj = []
    for g0sq in (0.5, 2.0):
        sol = solve_ivp(flow_rhs, (0, 200), [0.0, np.log(1.2), g0sq], rtol=1e-10, atol=1e-12,
                        dense_output=True)
        for L in (0, 10, 43.7, 100, 200):
            lv, lc, g2 = sol.sol(L)
            lin = np.log(1.2) * (1 + 5 * g0sq * L / (8 * np.pi ** 2)) ** (-7 / 15)
            traj.append(dict(g0_squared=g0sq, L=L, v=float(np.exp(lv)), c=float(np.exp(lc)),
                             delta=float(lc - lv), delta_linear_powerlaw=float(lin), g_squared=float(g2)))
    out["model_B_flow"] = dict(trajectory=traj, note=(
        "L = ln(Lambda/mu); L = 43.7 corresponds to Lambda/mu = 1e19. Flow stops below the "
        "particle masses; only logarithmic approach to a common velocity, whose value is not predicted."))
    return out


if __name__ == "__main__":
    save("universality", run())
