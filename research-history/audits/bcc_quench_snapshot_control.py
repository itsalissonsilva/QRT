"""Compare a probe on frozen and evolving links after the published damped BCC quench."""
from pathlib import Path
import runpy

import numpy as np
from scipy.sparse import bsr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.optimize import brentq

SOURCE = (Path(__file__).resolve().parents[2] / "investigations/numerical-experiments/bcc-lattice"
          / "code" / "run_coupled_bcc_experiment.py")
model = runpy.run_path(str(SOURCE))


def initial_quench(lattice):
    center = np.full(3, 16.)
    source = lattice.make_positive_wavepacket(center, np.array([np.pi / 8, 0, 0]), sigma=2.5)
    links = np.ones((4, lattice.N))
    momentum = np.zeros_like(links)
    return source, links, momentum


def coupled_step(lattice, state, dt):
    def rates(psi, links, momentum, *probe):
        speed = momentum / 0.2
        force = -12 * speed - 10 * (links - 1) - 40 * lattice.bond_expectations(psi)
        derivatives = (-1j * lattice.apply_H(psi, links), speed, force)
        if probe:
            # The test packet senses the links without an extra source force.
            derivatives += (-1j * lattice.apply_H(probe[0], links),)
        return derivatives

    def stage(derivatives, step):
        return tuple(x + step * dx for x, dx in zip(state, derivatives))

    a = rates(*state)
    b = rates(*stage(a, dt / 2))
    c = rates(*stage(b, dt / 2))
    d = rates(*stage(c, dt))
    return tuple(x + dt * (v + 2 * w + 2 * y + z) / 6
                 for x, v, w, y, z in zip(state, a, b, c, d))


def live_arrival(lat, state, probe, dt):
    phase = np.exp(2j * np.pi * lat.coords[:, 0] / lat.L)
    state += (probe,)
    prev = 7.
    for step in range(1, int(9 / dt) + 1):
        state = coupled_step(lat, state, dt)
        z = (abs(state[3])**2).sum(axis=1) @ phase
        x = (np.angle(z) % (2 * np.pi)) * lat.L / (2 * np.pi)
        if prev < 25 <= x:
            return (step - 1 + (25 - prev) / (x - prev)) * dt
        prev = x
    raise RuntimeError("Probe did not reach x=25")


def sparse_hamiltonian(lat, links):
    sites = np.arange(lat.N)
    neighbors = [sites]
    incident = np.zeros(lat.N)
    blocks = []
    for a in range(4):
        forward, backward = lat.nbr[a], lat.inv_nbr[a]
        neighbors.extend([forward, backward])
        j = links[a]
        blocks.extend([j[:, None, None] * lat.T_a[a],
                       j[backward, None, None] * lat.T_a_dag[a]])
        incident += j + j[backward]
    blocks.insert(0, incident[:, None, None] * lat.B_W)
    ptr = np.arange(0, 9 * lat.N + 1, 9)
    return bsr_matrix((np.stack(blocks, axis=1).reshape(-1, 4, 4),
                       np.column_stack(neighbors).ravel(), ptr),
                      shape=(4 * lat.N, 4 * lat.N)).tocsr()


def arrival(lat, links, probe):
    h = sparse_hamiltonian(lat, links)
    assert np.max(abs(h @ probe.ravel() - lat.apply_H(probe, links).ravel())) < 1e-12
    generator = -1j * h
    # All endpoints are near x=25, well away from the branch cut at x=0.
    phase = np.exp(2j * np.pi * lat.coords[:, 0] / lat.L)
    t0 = 7.0
    start = expm_multiply(generator * t0, probe.ravel(), traceA=0)
    def offset(t):
        state = expm_multiply(generator * (t - t0), start, traceA=0)
        prob = (abs(state.reshape(-1, 4))**2).sum(axis=1)
        x = (np.angle(prob @ phase) % (2 * np.pi)) * lat.L / (2 * np.pi)
        return x - 25
    return brentq(offset, t0, 8.25, xtol=1e-10)


if __name__ == "__main__":
    lat = model["ConnectedBCCLattice"](32)
    probe = lat.make_positive_wavepacket(np.array([7., 16., 16.]),
                                         np.array([3 * np.pi / 16, 0, 0]), sigma=2.6)
    flat_time = arrival(lat, np.ones((4, lat.N)), probe)
    print("Flat reference time", flat_time, flush=True)
    for dt in [0.024, 0.012]:
        state = initial_quench(lat)
        for _ in range(round(1.68 / dt)):
            state = coupled_step(lat, state, dt)
        print("Quench step, sum and minimum of J - 1", dt, np.sum(state[1] - 1),
              np.min(state[1] - 1), flush=True)
        if dt == 0.012:
            frozen_time = arrival(lat, state[1], probe)
            print("Frozen quench arrival, delay", frozen_time, frozen_time - flat_time, flush=True)
        live_time = live_arrival(lat, state, probe, dt)
        print("Live step, arrival, delay, percent", dt, live_time, live_time - flat_time,
              100 * (live_time / flat_time - 1), flush=True)
