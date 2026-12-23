"""Exact finite-cutoff propagation of two relative-angle rotors and a two-level carrier."""
from pathlib import Path
import json

import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
EDGE = 1.4*X + .16*Z
REST = .95*Z
COUPLING = .25
T = np.pi/2
EDGE_NORM = np.linalg.norm(EDGE, 2)


def run(inertia, phase, cutoff_sigma=8):
    width = np.sqrt(inertia)
    radius = int(np.ceil(cutoff_sigma*width + 2*T*COUPLING*EDGE_NORM)) + 3
    k = inertia + np.arange(-radius, radius + 1)
    energy = (k**2-inertia**2)/(2*inertia)
    envelope = np.exp(-((k-inertia)/width)**2/4)
    envelope /= np.linalg.norm(envelope)
    rotor = envelope*np.exp(-1j*(k-inertia)*phase)
    # A fixed input carrier is common to every rotor preparation.
    carrier = np.array([1., 0.], dtype=complex)
    times = np.linspace(0, T, 65)
    n = len(k)
    cosine = sparse.diags([.5, .5], offsets=[-1, 1], shape=(n, n), format="csr")
    h = (sparse.kron(sparse.diags(energy), sparse.eye(2)) +
         sparse.kron(sparse.eye(n), REST + EDGE) +
         COUPLING*sparse.kron(cosine, EDGE)).tocsr()
    vector = np.kron(rotor, carrier)
    states = expm_multiply(-1j*h, vector, start=0, stop=T, num=len(times),
                           traceA=-1j*h.diagonal().sum()).reshape(-1, n, 2)
    free = np.exp(-1j*times[:,None]*energy) * rotor
    solution = solve_ivp(lambda t,v: -1j*(REST+(1+COUPLING*np.cos(t+phase))*EDGE)@v,
                         (0, T), carrier, t_eval=times, method="DOP853", rtol=2e-12, atol=2e-14)
    assert solution.success
    ideal = solution.y.T
    reference = free[:,:,None]*ideal[:,None,:]
    norm_errors = np.linalg.norm((states-reference).reshape(len(times), -1), axis=1)
    reduced = np.einsum("tka,tkb->tab",states,states.conj())
    ideal_density = ideal[:,:,None]*ideal[:,None,:].conj()
    distances = np.abs(np.linalg.eigvalsh(reduced-ideal_density)).sum(axis=1)/2
    # The ideal free rotor gives <e^(i theta)> directly, independent of carrier dynamics.
    free_phase = np.sum(free[:,1:].conj()*free[:,:-1], axis=1)
    free_rms = np.sqrt(np.maximum(0,2*(1-np.real(np.exp(-1j*(phase+times))*free_phase))))
    overlap = envelope[:-1]*envelope[1:]
    initial_width = np.sqrt(2*(1-overlap.sum()))
    spread = np.sqrt(overlap @ (k[:-1]+.5-inertia)**2)
    analytic_bound = COUPLING*EDGE_NORM*(T*initial_width+T*T*spread/(2*inertia))
    live_phase = np.einsum("tkb,tkb->t", states[:,1:].conj(), states[:,:-1])
    edge_probability = np.max(np.sum(abs(states[:,[0,-1],:])**2,axis=(1,2)))
    assert np.max(abs(np.trace(reduced,axis1=1,axis2=2)-1)) < 1e-10
    assert norm_errors.max() < analytic_bound and edge_probability < 1e-12
    return dict(inertia=inertia, phase=phase, momentum_sigma=width, cutoff_sigma=cutoff_sigma,
                k_radius=radius, free_phase_rms_final=free_rms[-1], initial_phase_rms=initial_width,
                joint_norm_error_final=norm_errors[-1], joint_norm_error_max=norm_errors.max(),
                duhamel_norm_bound=analytic_bound, carrier_trace_distance_final=distances[-1],
                carrier_trace_distance_max=distances.max(), max_rotor_recoil_first_moment=np.max(abs(live_phase-free_phase)),
                maximum_boundary_probability=edge_probability,
                carrier_final_Z=np.trace(reduced[-1]@Z).real,
                target_final_Z=np.trace(ideal_density[-1]@Z).real)


def main():
    with threadpool_limits(limits=1):
        cases = [run(inertia, phase) for inertia in (4, 16, 64, 256, 1024) for phase in (0., np.pi/2)]
        controls = [run(64, phase, 10) for phase in (0., np.pi/2)]
    output = dict(duration=T, dimensionless_edge_matrix=EDGE.tolist(), rest_matrix=REST.tolist(),
                  coupling=COUPLING, cases=cases, enlarged_cutoff=controls)
    (ROOT/"results"/"autonomous_rotor.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n", encoding="utf-8")
    for item in cases:
        print(item["inertia"], item["phase"], item["carrier_trace_distance_final"],
              item["joint_norm_error_final"], item["duhamel_norm_bound"], item["carrier_final_Z"])


if __name__ == "__main__":
    main()
