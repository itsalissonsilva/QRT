"""Ground state, receiver entropies and a transmitted wave packet on a lumped line."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, minimize_scalar


LENGTH = 20.0
MASS = 0.30
SOURCE_STEP = 0.001


def proper(x, warp):
    return x + warp * LENGTH * (1 - np.cos(2 * np.pi * x / LENGTH)) / (2 * np.pi)


def quadrature(nodes):
    return 0.5 * (nodes[2:] - nodes[:-2])


def integrated_piecewise(left, right, upper):
    above = np.maximum(right - LENGTH / 2, 0) - np.maximum(left - LENGTH / 2, 0)
    return right - left + (upper - 1) * above


def line(n, regulator, warp, impedance):
    grid = np.linspace(0, LENGTH, n + 1)
    if regulator == "proper":
        s = grid
        x = np.array([brentq(lambda z: proper(z, warp) - si, 0, LENGTH) for si in s])
    else:
        x = grid
        s = proper(x, warp)
    dual = (s[:-1] + s[1:]) / 2
    capacitance = integrated_piecewise(dual[:-1], dual[1:], 1 / impedance)
    inductance = integrated_piecewise(s[:-1], s[1:], impedance)
    return s, x, capacitance, inductance


def modes(s, capacitance, inductance, strength):
    stiffness = 1 / inductance
    g = np.exp(-0.5 * ((s[1:-1] - 9) / 1.0) ** 2)
    diag = (stiffness[:-1] + stiffness[1:]) / capacitance + MASS**2 + strength * g
    off = -stiffness[1:-1] / np.sqrt(capacitance[1:] * capacitance[:-1])
    vals, eigenvectors = eigh_tridiagonal(diag, off)
    return np.sqrt(vals), eigenvectors


def entropy(symplectic):
    occupation = np.maximum(np.asarray(symplectic) - 0.5, 0.0)
    return float(np.sum((occupation + 1) * np.log1p(occupation) -
                        occupation * np.log(np.maximum(occupation, 1e-300))))


def receivers(nodes, capacitance, omega, eig):
    measure = quadrature(nodes)
    z = (nodes[None, 1:-1] - np.array([[8.7], [11.2]])) / 1.17
    profiles = np.maximum(1 - z**2, 0.0) ** 3
    profiles /= np.sqrt((profiles**2) @ measure)[:, None]
    assert np.allclose((profiles * measure) @ profiles.T, np.eye(2))
    xs = (profiles * (measure / np.sqrt(capacitance))) @ eig
    ps = (profiles * np.sqrt(capacitance)) @ eig
    cov_x = 0.5 * (xs / omega) @ xs.T
    cov_p = 0.5 * (ps * omega) @ ps.T
    factor = np.linalg.cholesky(cov_x)
    nu = np.sqrt(np.linalg.eigvalsh(factor.T @ cov_p @ factor))
    assert min(nu) > 0.5 - 1e-11
    marginal = np.sqrt(np.diag(cov_x) * np.diag(cov_p))
    sa, sb = map(entropy, marginal)
    sab = entropy(nu)
    return {"S_A_given_B": sab - sb, "mutual_information": sa + sb - sab,
            "replica_ratio_n2": float((2 * marginal[1]) / np.prod(2 * nu))}


def pulse(nodes, capacitance, omega, eig):
    k, width, launch = 6.0, 0.80, 3.65
    carrier = np.hypot(k, MASS)
    velocity = k / carrier
    d = nodes[1:-1] - launch
    phi = np.exp(-d**2 / (2 * width**2) + 1j * k * d)
    phi_dot = (velocity * d / width**2 - 1j * carrier) * phi
    start = eig.T @ (np.sqrt(capacitance) * phi)
    rate = (eig.T @ (np.sqrt(capacitance) * phi_dot)) / omega
    arrivals = []
    peaks = []
    for probe in [6.5, 12.2]:
        upper = np.searchsorted(nodes, probe)
        lower = upper - 1
        hi = (probe - nodes[lower]) / (nodes[upper] - nodes[lower])
        readout = ((1 - hi) * eig[lower - 1] / np.sqrt(capacitance[lower - 1]) +
                   hi * eig[upper - 1] / np.sqrt(capacitance[upper - 1]))
        initial, change = readout * start, readout * rate

        def negative_amplitude(t):
            return -abs(initial @ np.cos(omega * t) + change @ np.sin(omega * t))

        expected = (probe - launch) / velocity
        peak = minimize_scalar(negative_amplitude, bounds=(expected - 0.8, expected + 2.2),
                               method="bounded", options={"xatol": 1e-10})
        assert expected - 0.79 < peak.x < expected + 2.19
        arrivals.append(float(peak.x))
        peaks.append(float(-peak.fun))
    return {"delay": arrivals[1] - arrivals[0], "amplitude_ratio": peaks[1] / peaks[0],
            "peaks_at": arrivals}


def run(n, regulator, warp, impedance):
    s, x, c, ind = line(n, regulator, warp, impedance)
    record = {"intervals": n, "regulator": regulator, "warp": warp, "impedance_right": impedance,
              "s_at_material_8_7": float(proper(8.7, warp)), "min_delay_step": float(np.min(np.diff(s))),
              "max_delay_step": float(np.max(np.diff(s)))}
    receiver_runs = {}
    energies = {}
    for strength in [0.0, -SOURCE_STEP, SOURCE_STEP]:
        omega, vectors = modes(s, c, ind, strength)
        energies[strength] = float(np.sum(omega) / 2)
        receiver_runs[strength] = {label: receivers(coord, c, omega, vectors)
                                    for label, coord in [("proper", s), ("material", x)]}
        if strength == 0:
            # At 80 intervals the narrow carrier packet is under-resolved on the warped mesh.
            record["pulse"] = pulse(s, c, omega, vectors) if n >= 160 else None
    record["zero_point_energy"] = energies[0]
    record["zero_point_source_slope"] = (energies[SOURCE_STEP] - energies[-SOURCE_STEP]) / (2 * SOURCE_STEP)
    for label, obs in receiver_runs[0].items():
        record[label + "_receiver"] = obs.copy()
        for key in obs:
            record[label + "_receiver"]["d_" + key] = (
                receiver_runs[SOURCE_STEP][label][key] - receiver_runs[-SOURCE_STEP][label][key]
            ) / (2 * SOURCE_STEP)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace the sibling JSON with this run")
    args = parser.parse_args()
    configs = [("proper", 0, 1), ("proper", 0.46, 1), ("material", 0.46, 1),
               ("proper", 0.46, 1.8)]
    rows = [run(n, *cfg) for n in [80, 160, 320, 640] for cfg in configs]
    base, transported, material, defect = rows[-4:]
    for start in range(0, len(rows), 4):
        straight, warped = rows[start:start + 2]
        for key in ["proper_receiver", "pulse", "zero_point_energy", "zero_point_source_slope"]:
            assert straight[key] == warped[key], key
    for key in ["mutual_information", "S_A_given_B", "d_S_A_given_B", "d_mutual_information"]:
        assert abs(material["proper_receiver"][key] - base["proper_receiver"][key]) < 0.0002
    assert abs(material["proper_receiver"]["d_S_A_given_B"] - material["material_receiver"]["d_S_A_given_B"]) > 0.01
    reference_delay = 5.7 * np.hypot(6, MASS) / 6
    assert abs(base["pulse"]["delay"] - reference_delay) < 0.06
    assert abs(defect["pulse"]["amplitude_ratio"] - 2 * 1.8 / 2.8) < 0.04
    result = {"proper_length": LENGTH, "mass": MASS, "source_step": SOURCE_STEP,
              "reference_packet_delay": reference_delay, "rows": rows}
    if args.write:
        Path(__file__).with_name("line.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rows[-4:], indent=2))


if __name__ == "__main__":
    main()
