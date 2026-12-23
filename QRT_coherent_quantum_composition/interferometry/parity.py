"""Two-path parity exchange, dimer susceptibility and a released carrier preparation."""

import json
from itertools import combinations
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
I = np.eye(3)
N = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
L = np.linalg.norm(N[0] - N[1])
EDGES = list(combinations(range(4), 2))
B = np.array([(N[i] - N[j]) / L for i, j in EDGES])
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
GAMMA = np.array([np.kron(SIGMA[0], p) for p in SIGMA])
BETA = np.kron(SIGMA[2], np.eye(2))
AXES = np.array(
    [
        *I,
        (I[0] + I[1]) / np.sqrt(2),
        (I[0] + I[2]) / np.sqrt(2),
        (I[1] + I[2]) / np.sqrt(2),
    ]
)
P = 0.20
S = 2 * np.sqrt(P * (1 - P))
V0 = 4 * S * L
GAP = 0.35
MASS = 0.02
X = np.zeros((3, 8, 8))
for j in range(3):
    X[j, 0, 2 * (j + 1) + 1] = X[j, 2 * (j + 1) + 1, 0] = 1.0


def psi(n):
    state = np.zeros(8)
    state[0] = np.sqrt(1 - P)
    state[[3, 5, 7]] = np.sqrt(P) * n
    return state


def spectral_dimer(n, omega, force):
    state = psi(n)
    h = GAP * (np.eye(8) - np.outer(state, state))
    values, basis = np.linalg.eigh(h)
    force_op = np.tensordot(force, X, axes=1)
    cross = basis[:, 1:].T @ force_op @ state
    interval = values[1:] - values[0]
    delta = basis[:, 1:] @ (interval / (omega**2 - interval**2) * cross)
    slope = 2 * np.einsum("i,mij,j->m", state, X, delta)
    matter = state.reshape(4, 2)
    # The matter marginal at the reference has support span(|0>,|n>).
    # This ground-state-to-excitation tangent opens other weights only at second order.
    z = np.r_[0, n]
    log_rho = np.diag([np.log(1 - P), 0.0, 0.0, 0.0]) + np.log(P) * np.outer(z, z)
    yield_slope = -2 * np.sum((log_rho @ matter) * delta.reshape(4, 2))
    return slope, yield_slope


def pair_stresses(omega, lattice=False):
    energy = omega / 2
    radius = np.sqrt(energy**2 - MASS**2) / V0
    stress = np.zeros((6, 3, 3))
    drives = np.zeros((6, 4, 3))
    z, w = leggauss(8)
    for cos, weight in zip(z, w):
        for phi in np.arange(12) * 2 * np.pi / 12:
            direction = np.array(
                [
                    np.sqrt(1 - cos * cos) * np.cos(phi),
                    np.sqrt(1 - cos * cos) * np.sin(phi),
                    cos,
                ]
            )
            if lattice:

                def shell_equation(rho, ray):
                    pole_vector = 2 * S * L * np.sin(B @ (rho * ray)) @ B
                    return pole_vector @ pole_vector + MASS**2 - energy**2

                k = (
                    brentq(shell_equation, 0, 1.1 * radius, args=(direction,))
                    * direction
                )
                hop_weight = np.sin(B @ k)
                pole_vector = 2 * S * L * hop_weight @ B
                velocity_matrix = 2 * S * L * (B.T * np.cos(B @ k)) @ B
            else:
                k = radius * direction
                hop_weight = B @ k
                pole_vector = V0 * k
                velocity_matrix = V0 * I
            h = np.tensordot(pole_vector, GAMMA, axes=1) + MASS * BETA
            neg = (np.eye(4) - h / energy) / 2
            pos = np.eye(4) - neg
            for j, u in enumerate(AXES):
                pulse = (k @ u) * np.tensordot(velocity_matrix @ u, GAMMA, axes=1)
                current = np.array(
                    [np.trace(neg @ g @ pos @ pulse).real for g in GAMMA]
                )
                coeff = weight / 24
                translation_current = velocity_matrix.T @ current
                stress[j] += (
                    coeff
                    * (
                        np.outer(translation_current, k)
                        + np.outer(k, translation_current)
                    )
                    / 2
                )
                for link_weight, (a, ap) in zip(hop_weight, EDGES):
                    v = 2 * coeff * link_weight * current
                    drives[j, a] += v
                    drives[j, ap] -= v
    if not lattice:
        np.testing.assert_allclose(
            drives, 3 / (4 * S) * np.einsum("sij,aj->sai", stress, N), atol=2e-13
        )
    return stress, drives


def parity_vectors(vectors):
    blocks = np.tensordot(vectors, GAMMA, axes=1)
    gauges = []
    q = []
    split = np.hstack([np.eye(4), np.eye(4)]) / np.sqrt(2)
    odd = np.hstack([np.eye(4), -np.eye(4)]) / np.sqrt(2)
    for a, b in EDGES:
        trans = np.zeros((8, 8), complex)
        trans[:4, :4] = blocks[a]
        trans[4:, 4:] = blocks[b]
        block = 2j * odd @ trans @ split.conj().T
        sv = np.linalg.svd(block, compute_uv=False)
        np.testing.assert_allclose(sv, sv.mean(), atol=3e-14)
        gauges.append(sv.mean())
        q.append([np.trace(g @ block).imag / 4 for g in GAMMA])
    return np.array(q), np.array(gauges)


def coordinates(h):
    return np.r_[np.diag(h), np.sqrt(2) * h[[0, 0, 1], [1, 2, 2]]]


def full(r):
    return np.diag(r[:3]) + np.array(
        [[0, r[3], r[4]], [r[3], 0, r[5]], [r[4], r[5], 0]]
    ) / np.sqrt(2)


def geometry(x, k_scale):
    q, g = parity_vectors(x)
    direction_rows = np.array([coordinates(np.outer(b, b)) for b in B])
    price = full(np.linalg.solve(direction_rows, (S * L / g) ** 2))

    def energy(k, mass=0):
        h = np.tensordot(2 * np.sin(B @ k) @ q, GAMMA, axes=1) + mass * BETA
        return np.linalg.eigvalsh(h)[-1]

    inv = np.diag([energy(k_scale * u) ** 2 / k_scale**2 for u in I])
    for i, j in combinations(range(3), 2):
        inv[i, j] = inv[j, i] = (
            energy(k_scale * (I[i] + I[j])) ** 2 / k_scale**2 - inv[i, i] - inv[j, j]
        ) / 2
    pole = V0**2 * np.linalg.inv(inv)
    # A massive wave with its own rest-gap calibration; group velocity is read from the band.
    clocks = []
    for mass in (0.008, 0.014):
        k = mass * np.array([0.62, -0.24, 0.76]) / V0
        delta = 1.0e-7
        v = np.array(
            [
                (energy(k + delta * u, mass) - energy(k - delta * u, mass))
                / (2 * delta)
                for u in I
            ]
        )
        fraction = (energy(k, mass) - k @ v) / energy(np.zeros(3), mass)
        clocks.append(float(fraction - np.sqrt(1 - v @ price @ v / V0**2)))
    return price, pole, np.array(clocks), g


def textures(omega):
    stress, force = pair_stresses(omega)
    # Add a sign-controlled carrier pulse that contains only xz stress.
    stress = np.concatenate([stress, (stress[4] - (stress[0] + stress[2]) / 2)[None]])
    force = np.concatenate([force, (force[4] - (force[0] + force[2]) / 2)[None]])
    rows = []
    cp, ct = 1 - S * S, 1 - P
    fc = 2 * GAP / (omega**2 - GAP**2)
    conversion = fc * 3 / (4 * S * S)
    for source, (t, f) in enumerate(zip(stress, force)):
        raw = [spectral_dimer(n, omega, v) for n, v in zip(N, f)]
        dx = np.array([p[0] for p in raw])
        y = np.array([p[1] for p in raw])
        deformation = 3 * dx.T @ N / (4 * S)
        predicted = np.zeros_like(t)
        diag = np.diag(np.diag(t))
        scalar = np.trace(t) * I / 3
        predicted = conversion * (
            cp * scalar + ct * (diag - scalar) + (ct + 2 * cp) * (t - diag) / 3
        )
        np.testing.assert_allclose(deformation, predicted, atol=2e-14)
        eps = 0.002
        gp, pp, cp1, _ = geometry(S * N + eps * dx, 1e-5)
        gm, pm, cm1, _ = geometry(S * N - eps * dx, 1e-5)
        dh = (gp - gm) / (2 * eps)
        pdh = (pp - pm) / (2 * eps)
        rel = np.linalg.norm(dh - pdh) / np.linalg.norm(dh)
        assert rel < 2e-6
        np.testing.assert_allclose(dh, -deformation - deformation.T, atol=5e-8)
        rows.append(
            {
                "source": source,
                "stress": t.tolist(),
                "frame_derivative": deformation.tolist(),
                "price_strain": dh.tolist(),
                "pole_strain": pdh.tolist(),
                "relative_difference": rel,
                "max_clock_minus_price_slope": float(
                    np.max(abs(cp1 - cm1)) / (2 * eps)
                ),
                "available_bank_slope_per_copy": y.tolist(),
            }
        )
    return {
        "omega": omega,
        "rank": int(np.linalg.matrix_rank([coordinates(t) for t in stress[:6]])),
        "leading_frame_per_stress": [
            conversion * cp,
            conversion * ct,
            conversion * (ct + 2 * cp) / 3,
        ],
        "rows": rows,
    }


def lattice_check(omega):
    stress, force = pair_stresses(omega, lattice=True)
    predicted = 3 / (4 * S) * np.einsum("sij,aj->sai", stress, N)
    force_error = np.linalg.norm(force - predicted) / np.linalg.norm(force)
    assert force_error < 0.001
    # Probe three cubic sectors directly on the matched energy shell.
    combinations = np.array(
        [[1, 1, 1, 0, 0, 0], [1, -1, 0, 0, 0, 0], [-0.5, 0, -0.5, 0, 1, 0]]
    )
    gains = []
    for weights in combinations:
        drive = np.tensordot(weights, force, axes=1)
        target = np.tensordot(weights, stress, axes=1)
        dx = np.array([spectral_dimer(n, omega, f)[0] for n, f in zip(N, drive)])
        frame = 3 * dx.T @ N / (4 * S)
        gains.append(float(np.vdot(target, frame) / np.vdot(target, target)))
    rank = int(np.linalg.matrix_rank([coordinates(t) for t in stress]))
    assert rank == 6 and max(gains) < 0
    return {
        "omega": omega,
        "rank": rank,
        "relative_ir_force_error": float(force_error),
        "frame_per_crystal_kinetic_stress": gains,
    }


def main():
    cases = [textures(w) for w in (0.08, 0.12, 0.18)]
    assert all(c["rank"] == 6 for c in cases)
    # Finite deformation: squared inverse-gain price on each b versus inverse pole metric.
    finite = []
    dx = np.array(
        [[0.2, -0.3, 0.4], [-0.1, 0.07, 0.2], [0.12, 0.17, -0.33], [-0.17, 0.31, 0.05]]
    )
    for amplitude in (0.01, 0.02, 0.04, 0.08):
        x = S * N + amplitude * dx
        q, gain = parity_vectors(x)
        v = 2 * q.T @ B
        pole = V0**2 * np.linalg.inv(v.T @ v)
        gaps = [b @ pole @ b - (S * L / g) ** 2 for b, g in zip(B, gain)]
        assert min(gaps) > -1e-12
        finite.append({"amplitude": amplitude, "gaps": gaps, "max_gap": max(gaps)})
    payload = {
        "p": P,
        "order": S,
        "dimer_gap": GAP,
        "carrier_mass": MASS,
        "reference_velocity": V0,
        "resource_log_rank_slope_per_order": float(
            np.log((1 - P) / P) * np.sqrt(P * (1 - P)) / (1 - 2 * P)
        ),
        "models": "large-bank protected-band leading dilute-carrier response per density ratio and unit pair shell",
        "faces": N.tolist(),
        "cases": cases,
        "finite_nonidentity": finite,
        "regulated_stress": [lattice_check(w) for w in (0.08, 0.12, 0.18)],
    }
    (HERE / "parity.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    print(
        "Ranks, pure shear, finite gaps",
        [c["rank"] for c in cases],
        [c["rows"][-1]["price_strain"][0][2] for c in cases],
        [p["max_gap"] for p in finite],
    )


if __name__ == "__main__":
    main()
