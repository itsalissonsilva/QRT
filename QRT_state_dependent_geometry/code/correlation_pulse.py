"""Autonomous evolution of a localized pair covariance on the archived oscillator crystal."""

from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import block_diag, eigh, expm
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "QRT_weak_field_prediction" / "code"))
from geometry import edge_lengths, reconstruct

VLOCAL = 0.75
QMAX = 0.45
MEAN = 0.4
REGION = np.array(list(product(range(-2, 1), range(-1, 2), range(-1, 2))))
A = np.array([0, 0, 0])
B = np.array([1, 0, 0])
ARM = (1, 0, 0)


def symplectic(n):
    ey = np.eye(n)
    zero = np.zeros_like(ey)
    return np.block([[zero, ey], [-ey, zero]])


def modular(V):
    val, O = eigh(V)
    S = (O * np.sqrt(val)) @ O.T
    inv = (O / np.sqrt(val)) @ O.T
    spec, U = eigh(S @ (1j * symplectic(len(V) // 2)) @ S)
    nu = spec[len(spec) // 2 :]
    assert nu[0] > 0.5 + 1e-6

    def gibbs(v):
        return np.log1p(1 / (v - 0.5))

    G = inv @ ((U * (abs(spec) * gibbs(abs(spec)))) @ U.conj().T) @ inv
    assert np.max(abs(G.imag)) < 1e-10
    G = G.real
    c = float(np.sum(np.log(nu**2 - 0.25)) / 2)
    entropy = float(np.sum(xlogy(nu + 0.5, nu + 0.5) - xlogy(nu - 0.5, nu - 0.5)))
    np.testing.assert_allclose(0.5 * np.sum(G * V) + c, entropy, atol=5e-11)
    return G, c, entropy, nu


def kernels(L, t):
    f = 4 * np.sin(np.pi * np.fft.fftfreq(L)) ** 2
    om = np.sqrt(1 + 0.25 * (f[:, None, None] + f[None, :, None] + f[None, None, :]))
    C = np.cos(om * t)
    Bk = np.sin(om * t) / om
    D = -om * np.sin(om * t)

    def real(a):
        return np.fft.ifftn(a).real

    return (real(C), real(Bk), real(D)), [
        real(h * VLOCAL) for h in (C * C + Bk * Bk, C * (D + Bk), D * D + C * C)
    ]


def initial_energy():
    # P²,X², and ΔX² are identical for all preparations; X-P cross terms
    # do not enter the archived Hamiltonian.
    return (VLOCAL + VLOCAL + MEAN**2) / 2 + 3 * 0.25 * VLOCAL


def snapshot(L, t, q, mean0=MEAN, region=REGION):
    (c, b, d), (xx, xp, pp) = kernels(L, t)
    origin = tuple(A)
    other = tuple(B)
    ca, cb = np.roll(c, origin, axis=(0, 1, 2)), np.roll(c, other, axis=(0, 1, 2))
    ba, bb = np.roll(b, origin, axis=(0, 1, 2)), np.roll(b, other, axis=(0, 1, 2))
    var = xx[0, 0, 0] + 2 * q * (ca * bb + ba * cb)
    sine = np.exp(-var / 2) * np.sin(mean0 * np.cos(t))
    edges = edge_lengths(sine)
    geo = reconstruct(edges)
    omega = 1 + 0.25 * sine
    dif = tuple((region[:, None, :] - region[None, :, :]).transpose(2, 0, 1))
    M0 = np.block([[xx[dif], xp[dif]], [xp[dif], pp[dif]]])

    def col(center, top, bottom):
        ix = tuple((region - center).T)
        return np.r_[top[ix], bottom[ix]]

    xa, xb = col(A, c, d), col(B, c, d)
    pa, pb = col(A, b, c), col(B, b, c)
    delta = np.outer(xa, pb) + np.outer(xb, pa)
    delta += delta.T.copy()
    V = M0 + q * delta
    G, logZ, entropy, nu = modular(V)
    values = dict(
        S_osc=entropy,
        log_Z=logZ,
        min_symplectic_eigenvalue=float(nu.min()),
        central_R=float(geo["R"][origin]),
        peak_abs_R=float(np.max(abs(geo["R"]))),
        central_edge_length=float(edges[ARM][origin]),
        central_success_probability=float(1 / (2 * edges[ARM][origin])),
        coupled_clock=float(omega[origin]),
        unit_clock=1.0,
        local_optical_speed_factor=float(
            (omega[origin] + omega[other]) / 2 / edges[ARM][origin]
        ),
    )
    return values, V, G, delta, geo["R"], sine


def compare(L, t, q, mean0=MEAN):
    ref, _, G0, d0, _, _ = snapshot(L, t, 0.0, mean0)
    base, Vm, Gm, _, cm, _ = snapshot(L, t, -q, mean0)
    plus, Vp, Gp, _, cp, _ = snapshot(L, t, q, mean0)
    slope = float(0.5 * np.sum(G0 * d0))
    signed = (plus["S_osc"] - base["S_osc"]) / (2 * q)
    entropy_change = plus["S_osc"] - base["S_osc"]
    # Compare states at the same readout time. The means at that time coincide.
    D = 0.5 * np.sum(Gm * (Vp - Vm)) - entropy_change
    assert D > -2e-11
    return dict(
        L=L,
        time=t,
        q=q,
        mean_initial_x=mean0,
        minus=base,
        zero=ref,
        plus=plus,
        delta_R_at_kick=float(cp[0, 0, 0] - cm[0, 0, 0]),
        max_abs_delta_R=float(np.max(abs(cp - cm))),
        delta_S=float(entropy_change),
        delta_K_quadratic_F=float(np.linalg.norm(Gp - Gm)),
        relative_delta_K_quadratic=float(np.linalg.norm(Gp - Gm) / np.linalg.norm(Gm)),
        delta_normalization_centered=plus["log_Z"] - base["log_Z"],
        D_plus_given_minus=float(D),
        S_derivative_at_zero=slope,
        signed_S_secant=float(signed),
        plus_minus_energy_density_difference_initial=0.0,
        state_independent_probe_speed_change=0.0,
    )


def direct_check():
    L = 4
    N = L**3
    ids = np.arange(N).reshape((L,) * 3)
    D = np.eye(N) * 2.5
    for axis in range(3):
        for direction in (-1, 1):
            D[np.arange(N), np.roll(ids, direction, axis=axis).ravel()] -= 0.25
    U = expm(symplectic(N) @ block_diag(D, np.eye(N)) * 0.9)
    V0 = VLOCAL * np.eye(2 * N)
    a = ids[tuple(A)]
    b = ids[tuple(B)]
    V0[a, N + b] = V0[N + b, a] = V0[b, N + a] = V0[N + a, b] = QMAX
    selection = np.r_[ids[tuple(REGION.T)], N + ids[tuple(REGION.T)]]
    target = (U @ V0 @ U.T)[np.ix_(selection, selection)]
    _, measured, *_ = snapshot(L, 0.9, QMAX)
    return float(np.max(abs(target - measured)))


def save_observables():
    """Store the regional modular coefficients and the full price and curvature fields."""
    record = {"sites": REGION}
    for time_label, time in (("one", 1.0), ("crossing", np.pi / 2)):
        mean = np.r_[
            np.full(len(REGION), MEAN * np.cos(time)),
            np.full(len(REGION), -MEAN * np.sin(time)),
        ]
        record[time_label + "_mean"] = mean
        for label, q in (("minus", -QMAX), ("plus", QMAX)):
            summary, covariance, gibbs, _, curvature, sine = snapshot(24, time, q)
            prefix = time_label + "_" + label + "_"
            record.update(
                {
                    prefix + "covariance": covariance,
                    prefix + "gibbs": gibbs,
                    prefix + "log_Z": summary["log_Z"],
                    prefix + "regge_scalar": curvature,
                    prefix + "sine_mean": sine,
                }
            )
    np.savez_compressed(ROOT / "results" / "pulse_fields.npz", **record)


def main():
    with threadpool_limits(limits=1):
        times = [0.0, 0.5, 1.0, np.pi / 2, 2.0, 3.0]
        data = [compare(24, t, QMAX) for t in times]
        linear = [compare(24, 1.0, q) for q in (0.12, 0.06, 0.03, 0.015)]
        sizes = [compare(L, 1.0, QMAX) for L in (12, 18)]
        parity = compare(24, 1.0, QMAX, 0.0)
        direct = direct_check()
    assert (
        direct < 2e-12
        and data[0]["max_abs_delta_R"] < 1e-12
        and abs(data[0]["delta_S"]) < 1e-12
    )
    assert parity["max_abs_delta_R"] < 1e-12 and data[3]["max_abs_delta_R"] < 1e-12
    assert data[2]["max_abs_delta_R"] > 1e-4 and data[2]["delta_K_quadratic_F"] > 1e-4
    assert (
        abs(linear[-1]["signed_S_secant"] - linear[-1]["S_derivative_at_zero"]) < 1e-5
    )
    # The partially transposed Gaussian pair has minimum symplectic eigenvalue v-|q|.
    records = dict(
        v=VLOCAL,
        q=QMAX,
        pair_nu=float(np.sqrt(VLOCAL**2 - QMAX**2)),
        pair_partial_transpose_min=VLOCAL - QMAX,
        energy_density_initial=initial_energy(),
        protocols="opposite X_a P_b + P_a X_b correlations, all marginal covariances vI",
        direct_evolution_covariance_max_error=direct,
        snapshots=data,
        linear_controls=linear,
        box_controls=sizes,
        zero_mean_control=parity,
    )
    dest = ROOT / "results" / "correlation_pulse.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(
        json.dumps(records, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    with threadpool_limits(limits=1):
        save_observables()
    for row in data:
        print(
            round(row["time"], 5),
            row["delta_S"],
            row["delta_K_quadratic_F"],
            row["delta_R_at_kick"],
            row["max_abs_delta_R"],
        )


if __name__ == "__main__":
    main()
