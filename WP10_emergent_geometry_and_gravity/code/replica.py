"""WP10G: replica partition functions, area coefficients and their q-dependence in the principal model.

Z_n / Z_1^n = Tr rho_A^n for the half-space vacuum of the 3D lattice field, from symplectic spectra of the
transverse-momentum blocks.  Area coefficients s_n = (1/(n-1)) log-terms per unit lattice area.

Exact invariance (canonical rescaling): (m, J) -> (lam m, lam J) and J -> mu J leave X_A P_A, hence every
Renyi entropy, unchanged.  A uniform conformal change of q multiplies the reconstructed proper area of a cut
by e^{2c} but leaves S unchanged: the entropic "Newton constant" defined by S = A_proper/(4 G) scales as
e^{2c}, i.e. it is a field set by the proper lattice spacing, not a constant of the effective geometry.
"""
import json
from pathlib import Path
import numpy as np
from induced_action import REG, shat, MU2

RES = Path(__file__).resolve().parent / "results"


def chain_symplectic(mass2, Nh, reg="nn", m_scale=1.0, J_scale=1.0):
    N = 2 * Nh
    j1, j2 = REG[reg]
    V = J_scale * (np.diag((2 * j1 + 2 * j2) * np.ones(N)) - j1 * (np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
                   - j2 * (np.diag(np.ones(N - 2), 2) + np.diag(np.ones(N - 2), -2))) + np.diag(mass2 * m_scale * np.ones(N))
    Mi = 1 / np.sqrt(m_scale)
    w, U = np.linalg.eigh(V * Mi * Mi)
    Om = np.sqrt(w)
    X = 0.5 * Mi * Mi * (U / Om) @ U.T
    P = 0.5 * m_scale * (U * Om) @ U.T
    A = slice(Nh, N)
    ev = np.linalg.eigvals(X[A, A] @ P[A, A]).real
    return np.sqrt(np.clip(ev, 0.25, None))


def renyi(nu, n):
    nu = nu[nu > 0.5 + 1e-13]
    if n == 1:
        return float(np.sum((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)))
    return float(np.sum(np.log((nu + 0.5) ** n - (nu - 0.5) ** n)) / (n - 1))


def area_coefficients(L=48, Nh=60, reg="nn", ns=(1, 2, 3)):
    k = 2 * np.pi * np.arange(L) / L
    s = shat(k, reg)
    tot = {n: 0.0 for n in ns}; cache = {}
    for a in range(L):
        for b in range(L):
            key = round(s[a] + s[b], 12)
            if key not in cache:
                nu = chain_symplectic(s[a] + s[b] + MU2, Nh, reg)
                cache[key] = {n: renyi(nu, n) for n in ns}
            for n in ns:
                tot[n] += cache[key][n]
    return {f"s_{n}": tot[n] / L ** 2 for n in ns}


def invariance():
    base = renyi(chain_symplectic(0.3, 40), 1)
    resc = renyi(chain_symplectic(0.3, 40, m_scale=2.7, J_scale=2.7), 1)           # (m, J) -> lam (m, J), mass term mu^2 m
    speed = renyi(chain_symplectic(0.3 * 1.9, 40, J_scale=1.9), 1)                  # J -> mu J with mass2 -> mu mass2
    return dict(S_base=base, S_mJ_rescaled=resc, S_speed_rescaled=speed,
                max_abs_dev=max(abs(base - resc), abs(base - speed)))


def run():
    out = dict(nn=area_coefficients(reg="nn"), imp=area_coefficients(reg="imp"), invariance=invariance())
    for r in ("nn", "imp"):
        out[r]["G_entropy_from_s1"] = 1 / (4 * out[r]["s_1"])
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    RES.mkdir(exist_ok=True)
    (RES / "replica.json").write_text(json.dumps(run(), indent=2) + "\n", encoding="utf-8")
