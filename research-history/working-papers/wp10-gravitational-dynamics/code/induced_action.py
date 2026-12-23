"""WP10E-G: induced (one-loop) action of the coupling field q in the principal lattice model.

Principal model (lattice spacing 1, hbar = 1):
    H = H_Q(q, p) + sum_x pi_x^2 / (2 m_x[q]) + sum_<xy> J_xy[q] (phi_x - phi_y)^2 / 2 + mu^2 sum_x m_x phi_x^2 / 2
q is a set of local couplings (site masses, link couplings, local clock rate).  No metric is declared.
The matter principal symbol defines the optical inverse metric G^{ab}(x) = sum_links J e^a e^b / m_x.
H_Q is ultralocal: p^2/(2M) + U(q) (no gradient, Einstein-Hilbert or Regge term).

Computed here, all from the matter sector at fixed lattice regulator:
 (a) static induced energy E_0[q] = (1/2) sum omega to second order in z-modulated q (exact mode sums,
     separable in transverse momentum), for three sectors:
       conformal  : m = e^{3 sigma}, J_a = e^{sigma}      (Laplace-Beltrami of e^{2 sigma} delta)
       TT         : sqrt(g) g^{ab} for g = diag(1+h, 1-h, 1)
       lapse      : H = sum n_x h_x  (m = 1/n, J = n), n = 1 + h  (local clock rate, g_00 = -n^2)
     e2(k) = [E0(+eps) + E0(-eps) - 2 E0(0)] / (2 eps^2 V <c^2>),  fitted as a0 + a2 khat^2 + a4 khat^4.
     Covariance predicts (E_0 = int sqrt(h) [rho + B R + ...] for the ultrastatic sectors, linear in N):
       a2_TT / a2_conf = -1/4  and  e2_lapse == 0.
 (b) Born-Oppenheimer kinetic metric for homogeneous slow link modulations h_a(t):
       M_ab = (1/V) sum_k s_a s_b / (32 omega_k^5),  s_a = 2 - 2 cos k_a,
     compared with the ADM form K_ab K^ab - lambda K^2  ->  lambda_eff = -beta/(alpha - beta).
     M is a Gram matrix with positive weights, hence positive semidefinite, hence lambda_eff <= 1/3.
 (c) half-space entanglement entropy per unit area s of the same lattice vacuum (transverse blocks).
 (d) Newton-like constants without cross-calibration:
       G_TT = 1/(32 pi a2_TT),  G_conf = -1/(8 pi a2_conf),  G_entropy = 1/(4 s)
     (E0^(2) = a2_conf int (grad sigma)^2 = (a2_TT/2) int (d h_ij)^2; static EH energy -(1/16 pi G) int sqrt(h) R
      gives -(1/8 pi G) int (grad sigma)^2 and +(1/64 pi G) int (d h_ij)^2).
     Zeroth order: a covariant vacuum energy rho int sqrt(h) gives a0_conf = 9 rho/2, a0_TT = -rho/2, a0_lapse = 0.
"""
import json
from pathlib import Path
import numpy as np

RES = Path(__file__).resolve().parent / "results"
MU2 = 0.01
REG = {"nn": (1.0, 0.0), "imp": (4.0 / 3.0, -1.0 / 12.0)}


def shat(k, reg):
    j1, j2 = REG[reg]
    return j1 * (2 - 2 * np.cos(k)) + j2 * (2 - 2 * np.cos(2 * k))


def E0_zprofile(m, Jx, Jy, Jz, L, mu2=MU2, wmass=None, reg="nn", Jz2=None):
    """Zero-point energy of the lattice field on L x L x Nz (periodic) with z-dependent couplings.
    m, Jx, Jy: site arrays (Nz); Jz: link z -> z+1 (Nz, periodic); Jz2: link z -> z+2 (improved regulator)."""
    Nz = len(m)
    j1, j2 = REG[reg]
    k = 2 * np.pi * np.arange(L) / L
    sx = shat(k, reg)[:, None] * np.ones(L)[None, :]
    sy = sx.T
    sx = sx.ravel(); sy = sy.ravel()
    K = np.zeros((L * L, Nz, Nz))
    idx = np.arange(Nz)
    wm = m if wmass is None else wmass
    diag = j1 * (Jz + np.roll(Jz, 1))[None, :] + Jx[None, :] * sx[:, None] + Jy[None, :] * sy[:, None] + mu2 * wm[None, :]
    K[:, idx, idx] = diag
    K[:, idx, (idx + 1) % Nz] -= j1 * Jz[None, :]
    K[:, (idx + 1) % Nz, idx] -= j1 * Jz[None, :]
    if j2 != 0.0:
        K[:, idx, idx] += j2 * (Jz2 + np.roll(Jz2, 2))[None, :]
        K[:, idx, (idx + 2) % Nz] -= j2 * Jz2[None, :]
        K[:, (idx + 2) % Nz, idx] -= j2 * Jz2[None, :]
    d = 1 / np.sqrt(m)
    K = K * d[None, :, None] * d[None, None, :]
    w = np.linalg.eigvalsh(K)
    return 0.5 * np.sqrt(np.clip(w, 0, None)).sum()


def sector_config(sector, c, cmid, eps, c2mid=None):
    if sector == "conformal":
        s, smid = eps * c, eps * cmid
        return np.exp(3 * s), np.exp(s), np.exp(s), np.exp(smid), None, np.exp(eps * c2mid)
    if sector == "TT":
        def enc(h):
            sg = np.sqrt((1 + h) * (1 - h))
            return sg, sg / (1 + h), sg / (1 - h), sg
        m, jx, jy, _ = enc(eps * c)
        _, _, _, jz = enc(eps * cmid)
        _, _, _, jz2 = enc(eps * c2mid)
        return m, jx, jy, jz, None, jz2
    if sector == "lapse":      # H = sum_x n_x [pi^2/2 + mu^2 phi^2/2] + sum_links n_link (grad phi)^2/2 : linear in n
        n, nmid = 1 + eps * c, 1 + eps * cmid
        return 1 / n, n, n, nmid, n, 1 + eps * c2mid
    raise ValueError(sector)


def e2_curve(sector, L=32, Nz=64, eps=0.02, js=(0, 1, 2, 3, 4, 5, 6, 8), reg="nn"):
    z = np.arange(Nz)
    ones = np.ones(Nz)
    E00 = E0_zprofile(ones, ones, ones, ones, L, reg=reg, Jz2=ones)
    V = L * L * Nz
    out = []
    for j in js:
        kk = 2 * np.pi * j / Nz
        c = np.cos(kk * z); cmid = np.cos(kk * (z + 0.5)); c2mid = np.cos(kk * (z + 1.0))
        mp_, jxp, jyp, jzp, wp, j2p = sector_config(sector, c, cmid, eps, c2mid)
        mm_, jxm, jym, jzm, wm_, j2m = sector_config(sector, c, cmid, -eps, c2mid)
        Ep = E0_zprofile(mp_, jxp, jyp, jzp, L, wmass=wp, reg=reg, Jz2=j2p)
        Em = E0_zprofile(mm_, jxm, jym, jzm, L, wmass=wm_, reg=reg, Jz2=j2m)
        c2 = np.mean(c ** 2)
        out.append(dict(j=j, k=kk, khat2=float(2 - 2 * np.cos(kk)),
                        e2=float((Ep + Em - 2 * E00) / (2 * eps * eps * V * c2))))
    kh = np.array([o["khat2"] for o in out if o["j"] > 0]); e = np.array([o["e2"] for o in out if o["j"] > 0])
    A = np.stack([np.ones_like(kh), kh, kh ** 2], 1)
    coef, *_ = np.linalg.lstsq(A, e, rcond=None)
    return dict(sector=sector, reg=reg, L=L, Nz=Nz, eps=eps, curve=out, rho_vac=float(E00 / V), a0=float(coef[0]), a2=float(coef[1]), a4=float(coef[2]),
                e2_uniform=float([o["e2"] for o in out if o["j"] == 0][0]))


def bo_kinetic(L=64, mu2=MU2, reg="nn"):
    k = 2 * np.pi * np.arange(L) / L
    s = shat(k, reg)
    SX, SY, SZ = np.meshgrid(s, s, s, indexing="ij")
    w = np.sqrt(SX + SY + SZ + mu2)
    S = [SX, SY, SZ]
    M = np.array([[np.sum(S[a] * S[b] / (32 * w ** 5)) for b in range(3)] for a in range(3)]) / L ** 3
    alpha = float(np.mean(np.diag(M))); beta = float(np.mean(M[~np.eye(3, dtype=bool)]))
    ev = np.linalg.eigvalsh(M)
    return dict(L=L, M=M.tolist(), alpha=alpha, beta=beta, eigenvalues=ev.tolist(),
                lambda_eff=float(-beta / (alpha - beta)), lambda_GR=1.0, positivity_bound=1 / 3,
                continuum_isotropic_lambda=-0.5)


def chain_entropy(mass2, Nh, reg="nn"):
    N = 2 * Nh
    j1, j2 = REG[reg]
    V = (np.diag((2 * j1 + 2 * j2 + mass2) * np.ones(N)) - j1 * (np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
         - j2 * (np.diag(np.ones(N - 2), 2) + np.diag(np.ones(N - 2), -2)))
    w, U = np.linalg.eigh(V)
    Om = np.sqrt(w)
    X = 0.5 * (U / Om) @ U.T; P = 0.5 * (U * Om) @ U.T
    A = slice(Nh, N)
    ev = np.linalg.eigvals(X[A, A] @ P[A, A]).real
    nu = np.sqrt(np.clip(ev, 0.25, None))
    nu = nu[nu > 0.5 + 1e-12]
    return float(np.sum((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)))


def area_entropy(L=48, Nh=60, mu2=MU2, reg="nn"):
    k = 2 * np.pi * np.arange(L) / L
    s = shat(k, reg)
    tot = 0.0; cache = {}
    for a in range(L):
        for b in range(L):
            key = round(s[a] + s[b], 12)
            if key not in cache:
                cache[key] = chain_entropy(s[a] + s[b] + mu2, Nh, reg)
            tot += cache[key]
    return dict(L=L, Nh=Nh, s_per_area=tot / L ** 2)


def run():
    out = {}
    sec = {}
    for name in ("conformal", "TT", "lapse"):
        r = e2_curve(name)
        sec[name] = r
        print(name, {k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items() if k != "curve"}, flush=True)
    # finite-size check on the gradient coefficients
    fs = {name: e2_curve(name, L=48, Nz=96, js=(0, 1, 2, 3, 4, 6, 8))["a2"] for name in ("conformal", "TT")}
    out["sectors"] = sec
    out["finite_size_a2_L48"] = fs
    a2c, a2t = sec["conformal"]["a2"], sec["TT"]["a2"]
    rho = sec["conformal"]["rho_vac"]
    out["covariance_test"] = dict(ratio_TT_over_conformal=a2t / a2c, covariant_prediction=-0.25,
                                  a0_conformal=sec["conformal"]["a0"], a0_conformal_covariant=4.5 * rho,
                                  a0_TT=sec["TT"]["a0"], a0_TT_covariant=-0.5 * rho,
                                  a0_lapse=sec["lapse"]["a0"],
                                  lapse_e2_max_abs=max(abs(o["e2"]) for o in sec["lapse"]["curve"]),
                                  lapse_covariant_prediction=0.0)
    out["bo_kinetic"] = bo_kinetic()
    print("BO", out["bo_kinetic"], flush=True)
    out["entropy"] = area_entropy()
    print("entropy", out["entropy"], flush=True)
    s = out["entropy"]["s_per_area"]
    out["newton_constants"] = dict(
        G_TT=(1 / (32 * np.pi * a2t)), G_conformal=(-1 / (8 * np.pi * a2c)), G_entropy=1 / (4 * s),
        note="Each from an independent observable of the same lattice vacuum; no constant is calibrated to another.")
    # static response of each sector with an ultralocal bare potential U'' = 0
    out["static_response"] = {}
    for name in ("conformal", "TT", "lapse"):
        a0, a2 = sec[name]["a0"], sec[name]["a2"]
        kind = ("Yukawa, range %.3f" % np.sqrt(a2 / a0)) if (a0 > 0 and a2 > 0) else \
               ("unstable (negative long-wavelength stiffness)" if a0 < 0 else "unstable gradient (a2 < 0)")
        out["static_response"][name] = dict(a0=a0, a2=a2, behaviour_without_tuning=kind,
                                            tuned_U2=-a0, tuned_green_function_tail="1/(4 pi a2 r)" if a2 > 0 else None)
    print(json.dumps(out["covariance_test"]), json.dumps(out["newton_constants"]), flush=True)
    # second regulator: 4th-order improved Laplacian (same continuum limit, different UV completion)
    imp = {name: e2_curve(name, reg="imp") for name in ("conformal", "TT", "lapse")}
    bo_i = bo_kinetic(reg="imp"); ent_i = area_entropy(reg="imp")
    a2c_i, a2t_i = imp["conformal"]["a2"], imp["TT"]["a2"]
    out["regulator_improved"] = dict(
        a2_conformal=a2c_i, a2_TT=a2t_i, a0_conformal=imp["conformal"]["a0"], a0_TT=imp["TT"]["a0"],
        lapse_a0=imp["lapse"]["a0"], lapse_a2=imp["lapse"]["a2"], lapse_a4=imp["lapse"]["a4"],
        ratio_TT_over_conformal=a2t_i / a2c_i, lambda_eff=bo_i["lambda_eff"], s_per_area=ent_i["s_per_area"],
        G_TT=1 / (32 * np.pi * a2t_i), G_conformal=-1 / (8 * np.pi * a2c_i), G_entropy=1 / (4 * ent_i["s_per_area"]))
    out["regulator_dependence"] = dict(
        G_TT_over_G_entropy_nn=out["newton_constants"]["G_TT"] / out["newton_constants"]["G_entropy"],
        G_TT_over_G_entropy_imp=out["regulator_improved"]["G_TT"] / out["regulator_improved"]["G_entropy"])
    print("improved", json.dumps(out["regulator_improved"]), json.dumps(out["regulator_dependence"]), flush=True)
    return out


if __name__ == "__main__":
    RES.mkdir(exist_ok=True)
    out = run()
    (RES / "induced_action.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
