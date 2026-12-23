"""Entropy and recoil of a bipartition of a native spinful edge with two rotors."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "../emergent-geometry/common-state-sector" / "code"))
from controller import PORTS, one_edge
from autonomous_rotor import COUPLING, T

MASS = 0.95
PHASE = np.pi / 2
BETA = np.diag([1., 1., -1., -1.])
EDGE = one_edge(PORTS[0])
REST = MASS * np.kron(np.eye(2), BETA)


def probabilities_entropy(probabilities):
    values = np.maximum(0., probabilities)
    return float(-np.sum(xlogy(values, values)))


def entropy(matrix):
    return probabilities_entropy(np.linalg.eigvalsh(matrix))


def conditional_inputs(gain):
    """Two states with the same initial total energy and a different edge force."""
    energies, modes = np.linalg.eigh(REST + gain * EDGE)
    seed = np.eye(8)[:, 0]
    top = modes[:, np.isclose(energies, energies[-1])]
    positive = top @ (top.conj().T @ seed)
    positive /= np.linalg.norm(positive)
    occupied = modes[:, energies < 0.]
    negative = occupied @ (occupied.conj().T @ (EDGE @ positive))
    negative /= np.linalg.norm(negative)
    return np.column_stack((positive-negative, positive+negative)) / np.sqrt(2)


def regional_blocks(psi):
    # The right rotor labels k orthogonally, so no left cross-k blocks survive.
    k_count = len(psi)
    block = np.zeros((k_count, 5, 5), dtype=complex)
    left = psi[:, :4]
    right = psi[:, 4:]
    block[:, 0, 0] = np.sum(abs(right)**2, axis=1)
    block[:, 1:, 1:] = left[:, :, None] * left[:, None, :].conj()
    return block


def entropies(block):
    regional = entropy(block)
    controller = probabilities_entropy(np.trace(block,axis1=1,axis2=2).real)
    matter = entropy(block.sum(axis=0))
    return dict(total=regional, controller=controller, matter=matter,
                mutual_information=controller+matter-regional)


def modular_pairing(reference, tangent):
    vals, vecs = np.linalg.eigh(reference)
    diagonal = np.einsum("...ij,...ij->...j", vecs.conj(), tangent @ vecs).real
    # Both matrices live on the joint support of the two reference branches.
    supported = vals > 2e-14 * np.max(vals, axis=-1, keepdims=True)
    assert np.sum(abs(diagonal[~supported])) < 1e-10
    return float(-np.sum(diagonal[supported] * np.log(vals[supported])))


def response(blocks):
    theta = .35
    step = 1e-5
    derivative = blocks[1] - blocks[0]
    ref = (1-theta)*blocks[0] + theta*blocks[1]
    before, after = (entropies(ref + h*derivative) for h in (-step, step))
    slopes = {key:(after[key]-before[key])/(2*step) for key in before}
    traces = lambda m: np.trace(m,axis1=1,axis2=2).real[:,None,None]
    first_laws = dict(total=modular_pairing(ref, derivative),
                      controller=modular_pairing(traces(ref), traces(derivative)),
                      matter=modular_pairing(ref.sum(axis=0), derivative.sum(axis=0)))
    assert max(abs(slopes[k]-v) for k,v in first_laws.items()) < 1e-7
    target = ref + .1*derivative
    delta_entropy = entropies(target)["total"]-entropies(ref)["total"]
    relative_entropy = modular_pairing(ref, target)-entropy(target)
    assert relative_entropy > 0.
    assert abs(.1*first_laws["total"] - delta_entropy - relative_entropy) < 2e-12
    return dict(weight_plus=theta, entropy=entropies(ref), signed_derivatives=slopes,
                reference_modular_pairings=first_laws, finite_weight_change=.1,
                finite_region_entropy_change=delta_entropy, finite_relative_entropy=relative_entropy)


def observables(psi, k):
    weights = np.sum(abs(psi)**2,axis=1)
    assert abs(weights.sum()-1) < 2e-10
    shifted = np.vdot(psi[1:], psi[:-1])
    block = regional_blocks(psi)
    return dict(mean_right_momentum=float(weights@k), mean_cos=float(shifted.real),
                mean_sin=float(shifted.imag), mean_gain=float(1+COUPLING*shifted.real),
                mean_edge_energy=float(np.vdot(psi, psi @ EDGE.T).real),
                edge_probability=float(weights[0]+weights[-1]), entropy=entropies(block))


def rotor_run(inertia, widths=8):
    radius = int(np.ceil(widths*np.sqrt(inertia)))+6
    k = inertia + np.arange(-radius, radius+1)
    kinetic = (k*k-inertia*inertia)/(2*inertia)
    amplitude = np.exp(-(k-inertia)**2/(4*inertia) - 1j*(k-inertia)*PHASE)
    amplitude /= np.linalg.norm(amplitude)
    cosine = sparse.diags([.5,.5], [-1,1], shape=(len(k),len(k)), format="csr")
    gain = 1 + COUPLING*np.vdot(amplitude,cosine@amplitude).real
    inputs = conditional_inputs(gain)
    fields = (amplitude[:, None, None]*inputs[None]).reshape(len(k)*8,2)
    ham = (sparse.kron(sparse.diags(kinetic),np.eye(8))
           + sparse.kron(sparse.eye(len(k)),REST+EDGE)
           + COUPLING*sparse.kron(cosine,EDGE)).tocsr()
    energy = np.sum(fields.conj()*(ham@fields), axis=0).real + inertia/2
    times = np.linspace(0,T,17)
    evolved = expm_multiply(-1j*ham, fields, start=0,stop=T,num=len(times),
                            traceA=-1j*ham.diagonal().sum())
    states = evolved.reshape(len(times),len(k),8,2)
    cases = []
    for i in range(2):
        first = observables(states[0,:,:,i], k)
        final = observables(states[-1,:,:,i], k)
        final_energy = float(np.vdot(evolved[-1,:,i],ham@evolved[-1,:,i]).real+inertia/2)
        assert abs(final_energy-energy[i]) < 1e-8
        cases.append(dict(initial=first, final=final, energy_initial=float(energy[i]),
                          energy_final=final_energy,
                          initial_momentum_slope=COUPLING*first["mean_sin"]*first["mean_edge_energy"]))
    assert abs(energy[1]-energy[0]) < 1e-12
    assert max(c["final"]["edge_probability"] for c in cases) < 1e-14
    final_blocks = [regional_blocks(states[-1,:,:,i]) for i in range(2)]
    paired = response(final_blocks)
    # Independent physical partial trace for a pure branch: Schmidt rows
    # are (left rotor, vacuum + four occupied spin states), columns the right analog.
    if inertia == 4:
        dim = 5*len(k)
        schmidt = np.zeros((dim,dim), complex)
        for j, spinor in enumerate(states[-1,:,:,0]):
            schmidt[5*j+1:5*j+5,5*j] = spinor[:4]
            schmidt[5*j,5*j+1:5*j+5] = spinor[4:]
        direct = probabilities_entropy(np.linalg.svd(schmidt, compute_uv=False)**2)
        assert abs(direct-cases[0]["final"]["entropy"]["total"]) < 1e-11
    else:
        direct = None
    return dict(inertia=inertia, cutoff_widths=widths, radius=radius, branches=cases,
                equal_energy_difference=float(energy[1]-energy[0]),
                final_gain_difference=cases[1]["final"]["mean_gain"]-cases[0]["final"]["mean_gain"],
                final_momentum_difference=cases[1]["final"]["mean_right_momentum"]-cases[0]["final"]["mean_right_momentum"],
                final_regional_response=paired, direct_schmidt_entropy_minus=direct)


def hidden_labels():
    # A complete interior bond and a complete exterior bond, both at fixed offset.
    # Four endpoints are sufficient to realize the complete regional trace.
    size, offset = 8, 3
    labels = np.arange(size)
    character = (-1.)**labels
    bells = np.zeros((2,size,size),complex)
    for l in (0,1):
        bells[l,labels,(labels+offset)%size] = character**l/np.sqrt(size)
    mask = (labels[None,:]-labels[:,None]) % size == offset
    projectors = np.array([np.outer(b.ravel(),b.ravel().conj()) for b in bells])
    samples = []
    for prob in (.125,.25,.375):
        alpha = np.arcsin(np.sqrt(prob))
        parity_product = character[:,None,None,None] * character[None,None,:,None]
        start = np.einsum("ab,cd->abcd",bells[0],bells[0])
        state = (np.exp(1j*alpha*parity_product)*start).reshape(size**2,size**2)
        direct = np.sqrt(1-prob)*np.outer(bells[0],bells[0]) + 1j*np.sqrt(prob)*np.outer(bells[1],bells[1])
        np.testing.assert_allclose(state,direct,atol=1e-13)
        reg = state @ state.conj().T
        np.testing.assert_allclose(reg,(1-prob)*projectors[0]+prob*projectors[1],atol=1e-13)
        marginal = np.einsum("abcb->ac",reg.reshape((size,)*4))
        outside_offset_prob = np.sum(abs(state[~mask.reshape(-1),:])**2)
        result = dict(probability=prob, entropy=entropy(reg), derivative=modular_pairing(reg,projectors[1]-projectors[0]),
                      single_end_error=float(np.max(abs(marginal-np.eye(size)/size))),
                      wrong_offset_probability=float(outside_offset_prob))
        assert abs(result["derivative"] - np.log((1-prob)/prob)) < 1e-12
        samples.append(result)
    return samples


def main():
    with threadpool_limits(limits=1):
        results = [rotor_run(i) for i in (4,16,64,256)]
        check = rotor_run(16,10)
        labels = hidden_labels()
    data = dict(time=T, phase=PHASE, mass=MASS, coupling=COUPLING, sharp_label_examples=labels,
                rotor=results, enlarged_cutoff=check)
    dest = ROOT/"results"/"rotor_entropy.json"
    dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for r in results:
        print(r["inertia"], r["final_gain_difference"],r["final_momentum_difference"],
              r["final_regional_response"]["signed_derivatives"])


if __name__ == "__main__":
    main()
