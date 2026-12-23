"""Physical replicas for a coherent exchange and its subdivisions. All logarithms are natural."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm


IDENTITY = np.eye(2, dtype=complex)
PAULI_X = np.array([[0, 1], [1, 0]], dtype=complex)
PAULI_Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
PAULI_Z = np.diag([1., -1.])
LOWER = np.array([[0, 1], [0, 0]], dtype=complex)


def joint_isometry(depths):
    """Coherent vacuum reset bins. The system is the leading tensor factor."""
    isometry = IDENTITY.copy()
    for depth in depths:
        if depth <= 0:
            raise ValueError("Each elementary optical depth must be positive")
        c = np.exp(-depth/2)
        s = np.sqrt(-np.expm1(-depth))
        old = isometry.reshape(2, -1, 2)
        out = np.zeros((2, old.shape[1], 2, 2), dtype=complex)
        out[0, :, 0] = old[0]
        out[1, :, 0] = c*old[1]
        out[0, :, 1] = s*old[1]
        isometry = out.reshape(-1, 2)
    return isometry


def emitted_mode(depths):
    mode = np.zeros((2**len(depths), 2), dtype=complex)
    mode[0, 0] = 1
    cumulative = 0.0
    total = np.sum(depths)
    for i, depth in enumerate(depths):
        weight = np.exp(-cumulative/2)*np.sqrt(-np.expm1(-depth)/-np.expm1(-total))
        mode[2**(len(depths)-1-i), 1] = weight
        cumulative += depth
    return mode


def marginal(state, keep):
    qubits = int(np.log2(state.shape[0]))
    discard = [j for j in range(qubits) if j not in keep]
    axes = list(keep) + discard
    total = state.reshape([2]*(2*qubits)).transpose(axes + [j+qubits for j in axes])
    dim = 2**len(keep)
    return np.trace(total.reshape(dim, -1, dim, 2**len(discard)), axis1=1, axis2=3)


def entropy(state):
    val = np.linalg.eigvalsh(state)
    nz = val[val > 2e-14]
    return -float(nz@np.log(nz))


def purity(state):
    return float(np.trace(state@state).real)


def input_state(source):
    # Same gap and temperature, thermal spin at a changed native field orientation.
    a = 0.72 + source
    return (IDENTITY + 0.68*(np.cos(a)*PAULI_Z + np.sin(a)*PAULI_X))/2


def cut_observables(depths, source):
    v = joint_isometry(depths)
    total = v@input_state(source)@v.conj().T
    target = marginal(total, [0])
    inside = marginal(total, [0, 1])
    return np.array([entropy(total)-entropy(target), entropy(inside)-entropy(target),
                     purity(total)/purity(target), purity(inside)/purity(target)])


def source_slope(depths):
    step = 1e-5
    return (cut_observables(depths, step)-cut_observables(depths,-step))/(2*step)


def source_first_law(depth):
    v = joint_isometry([depth])
    reference = marginal(v@input_state(0)@v.conj().T, [0])
    theta = 0.72
    derivative = 0.34*(-np.sin(theta)*PAULI_Z + np.cos(theta)*PAULI_X)
    reduced_derivative = marginal(v@derivative@v.conj().T, [0])
    values, basis = np.linalg.eigh(reference)
    return float(-np.sum(np.log(values)*np.diag(basis.conj().T@reduced_derivative@basis).real))


def check_exact():
    tau = 1.4
    direct = joint_isometry([tau])
    rows = []
    for depths in ([0.21, 1.19], [0.98, 0.42], [0.24, 0.65, 0.16, 0.35]):
        actual = joint_isometry(depths)
        predicted = np.kron(IDENTITY, emitted_mode(depths))@direct
        row = dict(depths=depths, dilation_error=float(np.linalg.norm(actual-predicted)),
                   isometry_error=float(np.linalg.norm(actual.conj().T@actual-IDENTITY)),
                   conditional_and_replica=cut_observables(depths,0).tolist(),
                   source_slopes=source_slope(depths).tolist())
        if len(depths)==2:
            s = depths[0]
            diagonal_excited = 0.37
            early = diagonal_excited*(-np.expm1(-s))
            late = diagonal_excited*(np.exp(-s)-np.exp(-tau))
            fisher = (diagonal_excited*np.exp(-s))**2*(1/early + 1/late)
            row.update(early_click=early, late_click=late, timing_fisher=float(fisher))
        rows.append(row)
    target = source_first_law(tau)
    assert all(row["dilation_error"] < 1e-13 for row in rows)
    assert all(abs(row["source_slopes"][0]+target)<1e-8 for row in rows)
    return dict(rows=rows, matter_modular_source_slope=target,
                direct_conditional_and_replica=cut_observables([tau],0).tolist())


def superoperator(operation):
    columns = []
    for j in range(4):
        basis = np.eye(4,dtype=complex)[:,j].reshape(2,2,order="F")
        columns.append(operation(basis).ravel(order="F"))
    return np.stack(columns,axis=1)


def choi(matrix):
    state = np.empty((4,4),dtype=complex)
    for i in range(2):
        for j in range(2):
            state[2*i:2*i+2,2*j:2*j+2] = matrix[:,i+2*j].reshape(2,2,order="F")/2
    return state


def driven():
    tau = 1.4
    drive = 0.83*PAULI_X/2 + 0.27*PAULI_Z/2
    loss = LOWER.conj().T@LOWER
    ham = superoperator(lambda r: -1j*(drive@r - r@drive))
    relax = superoperator(lambda r: LOWER@r@LOWER.conj().T-(loss@r+r@loss)/2)
    direct = expm(tau*(ham+relax))
    def output(mat,source):
        return (mat@input_state(source).ravel(order="F")).reshape(2,2,order="F")
    def statistics(mat):
        source = 1e-5
        # All inputs have equal entropy, and each completion is isometric.
        ent = entropy(input_state(0))-entropy(output(mat,0))
        slope = (entropy(output(mat,-source))-entropy(output(mat,source)))/(2*source)
        replica = purity(input_state(0))/purity(output(mat,0))
        return np.array([ent,slope,replica])
    reference = statistics(direct)
    rows = []
    for count in (2,4,8,16,32,64):
        # Nonuniform positive mesh with fixed elapsed interaction.
        widths = 1 + 0.4*np.sin(2*np.pi*(np.arange(count)+0.25)/count)
        widths *= tau/widths.sum()
        total = np.eye(4,dtype=complex)
        for h in widths:
            half = expm(.5*h*ham)
            total = half@expm(h*relax)@half@total
        diff = choi(total-direct)
        tr = np.linalg.svd(diff,compute_uv=False).sum()
        row = dict(intervals=count, max_depth=float(widths.max()), choi_trace_distance=float(tr/2),
                   conditional_and_slope_and_replica=statistics(total).tolist(),
                   error=(statistics(total)-reference).tolist())
        rows.append(row)
    assert rows[-1]["choi_trace_distance"] < rows[-2]["choi_trace_distance"]/3.5
    return dict(generator_commutator_norm=float(np.linalg.norm(ham@relax-relax@ham)),
                direct=reference.tolist(), rows=rows)


def physical_receiver():
    total = 1.4
    rows = []
    for groups in (1,2,4,8):
        for elementary in (1,4,16,64):
            delta = total/groups
            h = delta/elementary
            amplitudes = np.sqrt(-np.expm1(-h))*np.exp(-h*np.arange(elementary)/2)
            uniform = amplitudes.sum()**2/elementary/(-np.expm1(-delta))
            formula = np.tanh(delta/4)/(elementary*np.tanh(h/4))
            assert abs(uniform-formula) < 2e-14
            rows.append(dict(groups=groups, bins_per_group=elementary, captured=float(uniform),
                             continuum=float(4*np.tanh(delta/4)/delta)))
    return rows


def coherent_route():
    depths=([.21,1.19],[.98,.42])
    raw=[joint_isometry(d) for d in depths]
    matched=[]
    for d,v in zip(depths,raw):
        mode=emitted_mode(d)[:,1].real
        exit_mode=np.array([0.,1.,0.,0.])
        axis=mode-exit_mode
        rotation=np.eye(4)-2*np.outer(axis,axis)/(axis@axis)
        matched.append(np.kron(IDENTITY,rotation)@v)
    def dark_probability(pair,state):
        overlap=np.trace(pair[0]@state@pair[1].conj().T).real
        return float((1-overlap)/2)
    mixed=input_state(0)
    excited=np.diag([0.,1.])
    r=0.32
    route_entropy=-(1-r)*np.log1p(-r)-r*np.log(r)
    # Direct trace with the statistical route register retained.
    joint=matched[0]@mixed@matched[0].conj().T
    flagged=np.kron(np.diag([1-r,r]),joint)
    loss=entropy(flagged)-entropy(joint)
    assert np.isclose(route_entropy,loss)
    assert abs(dark_probability(matched,excited))<1e-14
    return dict(unmatched_dark_excited=dark_probability(raw,excited),
                unmatched_dark_thermal=dark_probability(raw,mixed),
                matched_dark_excited=dark_probability(matched,excited),
                isometry_match=float(np.linalg.norm(matched[0]-matched[1])),
                mixed_route_probability=r,record_entropy=loss,
                joint_purity_ratio=purity(flagged)/purity(joint),
                route_detuning_derivative=-r*(1-r)*np.log((1-r)/r))


def swap_pullback(v, keep):
    # Acting on the two copies along selected output-qubit axes avoids a dense swap matrix.
    outputs=int(np.log2(v.shape[0]))
    copies=np.kron(v,v).reshape([2]*(2*outputs)+[4])
    axes=list(range(2*outputs+1))
    for j in keep:
        axes[j],axes[j+outputs]=axes[j+outputs],axes[j]
    return copies.reshape(-1,4).conj().T@copies.transpose(axes).reshape(-1,4)


def swap_test():
    direct=joint_isometry([1.4])
    a=joint_isometry([.21,1.19])
    b=joint_isometry([.98,.42])
    def residual(x,y):
        return float(np.linalg.norm(x-y,ord=2))
    total=residual(swap_pullback(a,[0,1,2]),swap_pullback(direct,[0,1]))
    target=residual(swap_pullback(a,[0]),swap_pullback(direct,[0]))
    interior=residual(swap_pullback(a,[0,1]),swap_pullback(b,[0,1]))
    assert max(total,target)<1e-14 and interior>.01
    return dict(complete_operator_residual=total,output_operator_residual=target,
                early_bin_operator_residual=interior)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true",help="regenerate the archived numerical measurements")
    args = parser.parse_args()
    data = dict(exact=check_exact(), coherent_route=coherent_route(),swap_pullback=swap_test(),
                noncommuting=driven(), uniform_receiver=physical_receiver())
    rendered = json.dumps(data,indent=2,allow_nan=False)+"\n"
    if args.write:
        Path(__file__).with_suffix(".json").write_text(rendered,encoding="utf-8")
    print(rendered,end="")
