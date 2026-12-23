"""Independent finite-matrix controls for the December 1 QRT follow-up audit."""

from itertools import combinations_with_replacement
from pathlib import Path
import argparse
import runpy

import numpy as np
from scipy import linalg


ROOT = Path(__file__).resolve().parents[2]


def edge_slopes(energies, vectors, rows):
    """Compress the modular Hamiltonian to the two degenerate edge eigenspaces."""
    occupied = energies < 0
    local = vectors[rows]
    filled = local[:, occupied]
    corr = filled @ filled.conj().T
    nu, modes = np.linalg.eigh(corr)
    nu = np.clip(nu, 1e-13, 1 - 1e-13)
    modular = (modes * np.log((1 - nu) / nu)) @ modes.conj().T
    hole_edge = energies[occupied][-1]
    particle_edge = energies[~occupied][0]
    edges = []
    for level in (hole_edge, particle_edge):
        block = local[:, np.abs(energies - level) < 1e-9]
        edges.append(block.conj().T @ modular @ block)
    hole, particle = edges
    h, p = (np.linalg.eigvalsh(block) for block in edges)
    selected = (particle[0, 0] - hole[-1, -1]).real
    return (len(h), len(p)), selected, (p[0] - h[-1], p[-1] - h[0]), p.mean() - h.mean()


def check_bcc_entropy():
    source = ROOT / "investigations/numerical-experiments/bcc-lattice/code/run_coupled_bcc_experiment.py"
    model = runpy.run_path(str(source))
    lattice = model["ConnectedBCCLattice"](L=10, r_W=0.5)
    hamiltonian = lattice.build_dense_H(np.ones((4, lattice.N)), antiperiodic_x=True)
    sites = np.flatnonzero(np.all(lattice.coords < 4, axis=1))
    rows = (4 * sites[:, None] + np.arange(4)).ravel()
    for name, solve in (("NumPy", np.linalg.eigh), ("SciPy EVR", lambda h: linalg.eigh(h, driver="evr"))):
        values, vectors = solve(hamiltonian)
        multiplicities, selected, bounds, average = edge_slopes(values, vectors, rows)
        print(f"{name}: edge multiplicities {multiplicities}, selected slope {selected:.9f}, "
              f"range [{bounds[0]:.9f}, {bounds[1]:.9f}], averaged slope {average:.9f}")


def check_packet_zero_modes(propagate):
    controls = runpy.run_path(str(ROOT / "research-history/audits/bcc_quench_snapshot_control.py"))
    lat = controls["model"]["ConnectedBCCLattice"](32)
    source, links, momentum = controls["initial_quench"](lat)
    probe = lat.make_positive_wavepacket(np.array([7., 16., 16.]),
                                         np.array([3 * np.pi / 16, 0., 0.]), sigma=2.6)
    assert np.linalg.norm(lat.bloch_matrix(np.zeros(3), J0=1.0)) < 1e-13

    def remove_constant_mode(name, packet):
        mean = packet.mean(axis=0)
        print(f"{name} zero-energy probability {lat.N * np.vdot(mean, mean).real:.9f}", flush=True)
        projected = packet - mean
        return projected / np.linalg.norm(projected)

    source = remove_constant_mode("Source", source)
    probe = remove_constant_mode("Probe", probe)
    if propagate:
        flat_time = controls["arrival"](lat, links, probe)
        print(f"Projected flat arrival {flat_time:.9f}", flush=True)
        state = (source, links, momentum)
        dt = 0.012
        for _ in range(round(1.68 / dt)):
            state = controls["coupled_step"](lat, state, dt)
        frozen = controls["arrival"](lat, state[1], probe)
        live = controls["live_arrival"](lat, state, probe, dt)
        print(f"Projected frozen arrival {frozen:.9f}, delay {frozen-flat_time:.9f}")
        print(f"Projected live arrival {live:.9f}, delay {live-flat_time:.9f}, "
              f"percent {100 * (live / flat_time - 1):.6f}")


def indices(degree):
    return [tuple(key.count(i) for i in range(4))
            for key in combinations_with_replacement(range(4), degree)]


def subtract(index, axis, count=1):
    return tuple(x - count if i == axis else x for i, x in enumerate(index))


def harmonic_matrices(coordinates, cutoff):
    """Map homogeneous harmonic polynomials on R^4 to symmetrized matrix products."""
    products = {(0, 0, 0, 0): np.eye(len(coordinates[0]))}
    for degree in range(cutoff + 1):
        keys = indices(degree)
        if degree:
            for key in keys:
                products[key] = sum(power * coordinates[i] @ products[subtract(key, i)]
                                    for i, power in enumerate(key) if power) / degree
        harmonics = np.eye(len(keys))
        if degree >= 2:
            lower = {key: i for i, key in enumerate(indices(degree - 2))}
            trace = np.zeros((len(lower), len(keys)))
            for col, key in enumerate(keys):
                for i, power in enumerate(key):
                    if power >= 2:
                        trace[lower[subtract(key, i, 2)], col] = power * (power - 1)
            harmonics = linalg.null_space(trace)
        result = np.column_stack([products[key].ravel() for key in keys]) @ harmonics
        yield linalg.orth(result, rcond=1e-9)


def check_matrix_rotations():
    source = ROOT / "investigations/microscopic-models/matrix-quantum-mechanics/code/verify_matrix_qm_qrt.py"
    sphere = runpy.run_path(str(source))["build_fuzzy_S3"](m=2)
    m, half, size = (sphere[k] for k in ("m", "d_half", "N"))
    swap = np.zeros((half, half))
    for na in range(m + 1):
        for nb in range(m + 2):
            swap[nb * (m + 1) + na, na * (m + 2) + nb] = 1
    parity = np.block([[np.zeros_like(swap), swap], [swap.T, np.zeros_like(swap)]])
    generators = []
    for left, right in zip(sphere["L_p"], sphere["R_p"]):
        generators.extend((linalg.block_diag(left, swap.T @ right @ swap),
                           linalg.block_diag(right, swap.T @ left @ swap)))
    coordinate = sphere["X"][3]
    difference = generators[4] - generators[5]
    rotated = difference @ coordinate - coordinate @ difference
    odd_part = (rotated - parity @ rotated @ parity) / 2
    print(f"Swap-even X4 residual {np.linalg.norm(parity @ coordinate @ parity - coordinate):.3e}, "
          f"rotation norm {np.linalg.norm(rotated):.9f}, odd fraction "
          f"{np.linalg.norm(odd_part) / np.linalg.norm(rotated):.9f}")

    basis = list(harmonic_matrices(sphere["X"], 2 * m + 1))
    identity = np.eye(size)
    rotations = [np.kron(g, identity) - np.kron(identity, g.T) for g in generators]
    max_leakage = 0.0
    max_casimir_error = 0.0
    for degree, q in enumerate(basis):
        casimir = np.zeros_like(q, dtype=complex)
        for rotation in rotations:
            action = rotation @ q
            casimir += rotation @ action
            max_leakage = max(max_leakage, np.linalg.norm(action - q @ (q.conj().T @ action)))
        expected = degree * (degree + 2) / 2
        max_casimir_error = max(max_casimir_error, np.linalg.norm(casimir - expected * q))
    print(f"Harmonic ranks {[q.shape[1] for q in basis]}, "
          f"joint rank {np.linalg.matrix_rank(np.hstack(basis), tol=1e-9)}, "
          f"max generator leakage {max_leakage:.3e}, max Casimir residual {max_casimir_error:.3e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--propagate", action="store_true",
                        help="repeat the live and frozen quenches with the flat zero mode removed")
    args = parser.parse_args()
    check_bcc_entropy()
    check_matrix_rotations()
    check_packet_zero_modes(args.propagate)
