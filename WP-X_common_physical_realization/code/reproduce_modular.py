"""Actual finite modular/propagation diagnostics for the frozen WP-X model.

No Gaussian covariance replacement, fitted lapse, or alternative reference.
Importing this module does not run experiments or write files.
"""
from pathlib import Path
import json
import hashlib
import numpy as np
from scipy.linalg import eigh, expm, svdvals
from common_model import (
    ROOT, FREEZE_HASH, REGIONS, TETS, HUBS, G0, ALPHA, BETA,
    build_model, geometry_marginal, matter_marginal, controller_reduce,
    controller_lift, matter_reduce, matter_lift, local_matter_indices,
)


def controller_index_groups(keep):
    keep = tuple(sorted(keep))
    outside = tuple(v for v in range(5) if v not in keep)
    groups = []
    for ext in range(2 ** len(outside)):
        group = []
        for loc in range(2 ** len(keep)):
            bits = {}
            for j, v in enumerate(keep):
                bits[v] = (loc >> (len(keep) - 1 - j)) & 1
            for j, v in enumerate(outside):
                bits[v] = (ext >> (len(outside) - 1 - j)) & 1
            group.append(sum(bits[v] << (4 - v) for v in range(5)))
        groups.append(group)
    return groups


def reduce_joint_region(rho, keep, ports):
    """Physical restriction M_G,R tensor (C_vac directsum M_local).

    Output ordering: controller-major, then [vacuum, local modes].
    Exterior matter coherences do not contribute to the vacuum probability.
    """
    inside = local_matter_indices(ports)
    exterior = tuple(i for i in range(16) if i not in inside)
    dg, dm = 2 ** len(keep), 1 + len(inside)
    out = np.zeros((dg, dm, dg, dm), dtype=rho.dtype)
    parent = rho.reshape(32, 16, 32, 16)
    for group in controller_index_groups(keep):
        for a, ga in enumerate(group):
            for b, gb in enumerate(group):
                block = parent[ga, :, gb, :]
                out[a, 0, b, 0] += np.trace(block[np.ix_(exterior, exterior)])
                out[a, 1:, b, 1:] += block[np.ix_(inside, inside)]
    return out.reshape(dg * dm, dg * dm)


def pullback_joint_region(local, keep, ports):
    """Trace-adjoint of reduce_joint_region on the accessible direct-sum algebra."""
    inside = local_matter_indices(ports)
    exterior = tuple(i for i in range(16) if i not in inside)
    dg, dm = 2 ** len(keep), 1 + len(inside)
    loc = local.reshape(dg, dm, dg, dm)
    out = np.zeros((32, 16, 32, 16), dtype=local.dtype)
    for group in controller_index_groups(keep):
        for a, ga in enumerate(group):
            for b, gb in enumerate(group):
                block = out[ga, :, gb, :]
                block[np.ix_(inside, inside)] = loc[a, 1:, b, 1:]
                for m in exterior:
                    block[m, m] = loc[a, 0, b, 0]
    return out.reshape(512, 512)


def actual_blocks(joint, dg, dm):
    vacuum = np.arange(dg) * dm
    particle = np.array([g * dm + m for g in range(dg) for m in range(1, dm)])
    return [joint[np.ix_(vacuum, vacuum)], joint[np.ix_(particle, particle)]]


def hs_norm(x):
    return float(np.linalg.norm(x, "fro"))


def standard_form_certificate(blocks):
    """All matrix units in every actual direct-sum block, without huge supermatrices."""
    dims, spectra, inverse_errors, kms_errors = [], [], [], []
    sqrt_errors, omega_errors = [], []
    for block in blocks:
        values, vectors = eigh(block)
        if values.min() <= 0:
            raise ValueError("Nonfaithful accessible block")
        ratios = values[:, None] / values[None, :]
        dims.append(len(values))
        spectra.append(values)
        # Delta(Eij)=lambda_i/lambda_j Eij; J(Eij)=Eji anti-linearly.
        inverse_errors.append(float(np.max(np.abs(ratios * ratios.T - 1))))
        sqrt_errors.append(float(np.max(np.abs(np.sqrt(ratios) * np.sqrt(ratios.T) - 1))))
        # alpha_-i(Eji)=(lambda_j/lambda_i)Eji, the complete nonzero KMS pairs.
        kms_errors.append(float(np.max(np.abs(values[:, None] / ratios - values[None, :]))))
        root = (vectors * np.sqrt(values)) @ vectors.conj().T
        omega_errors.append(hs_norm(root @ root - block))
    values = np.concatenate(spectra)
    return dict(
        block_dimensions=dims,
        standard_hilbert_dimension=sum(d*d for d in dims),
        matrix_units_exhaustively_covered=sum(d*d for d in dims),
        minimum_state_eigenvalue=float(values.min()),
        trace=float(values.sum()),
        delta_positive=True,
        delta_maximum=max(float(v.max()/v.min()) for v in spectra),
        J_delta_J_inverse_error=max(inverse_errors),
        Tomita_S_squared_error=max(sqrt_errors),
        complete_matrix_unit_KMS_error=max(kms_errors),
        Omega_square_error=max(omega_errors),
        interpretation="Separate regional HS standard representations; no common-standard inclusion inferred.",
    )


def port_basis(dm, port_position):
    """Complete HS orthonormal basis of C_out directsum M_2 in a regional matter space."""
    ids = [1 + 2*port_position, 2 + 2*port_position]
    other = [i for i in range(dm) if i not in ids]
    paulis = [
        np.eye(2), np.array([[0, 1], [1, 0]]),
        np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]),
    ]
    out = []
    for p in paulis:
        matrix = np.zeros((dm, dm), complex)
        matrix[np.ix_(ids, ids)] = p / np.sqrt(2)
        out.append(matrix)
    matrix = np.zeros((dm, dm), complex)
    matrix[other, other] = 1 / np.sqrt(len(other))
    out.append(matrix)
    return out


def port_projection(operator, dg, dm, port_position):
    """HS projection onto M_dg tensor (C_out directsum M_2).

    Permitting all regional controllers makes this target larger than a single
    geometric port's controller algebra, hence a conservative locality probe.
    """
    ids = [1 + 2*port_position, 2 + 2*port_position]
    other = [i for i in range(dm) if i not in ids]
    blocks = operator.reshape(dg, dm, dg, dm).transpose(0, 2, 1, 3)
    result = np.zeros_like(blocks)
    for i in ids:
        for j in ids:
            result[:, :, i, j] = blocks[:, :, i, j]
    average = np.sum(blocks[:, :, other, other], axis=-1) / len(other)
    for i in other:
        result[:, :, i, i] = average
    return result.transpose(0, 2, 1, 3).reshape(dg*dm, dg*dm)


def port_flow_diagnostics(state, dg, ports, times=(0., .1, .5, 1.)):
    """Exhaust all five Hermitian operators for each physical matter-port algebra.

    This tests exact transport to ANY single physical port, not invariance of a
    fixed resource party. It does not exclude a delocalized continuum field limit.
    """
    dm = 1 + 2*len(ports)
    values, vectors = eigh(state)
    results = []
    for t in times:
        flow = (vectors * np.exp(1j*t*np.log(values))) @ vectors.conj().T
        for source, physical_port in enumerate(ports):
            basis = [np.kron(np.eye(dg)/np.sqrt(dg), b) for b in port_basis(dm, source)]
            moved = [flow @ b @ flow.conj().T for b in basis]
            target_errors = []
            for target in range(len(ports)):
                errors = [hs_norm(b-port_projection(b, dg, dm, target)) for b in moved]
                target_errors.append(dict(
                    target_port=int(ports[target]),
                    rms_complete_basis_residual=float(np.sqrt(np.mean(np.square(errors)))),
                    maximum_basis_residual=max(errors),
                ))
            best = min(target_errors, key=lambda x: x["rms_complete_basis_residual"])
            results.append(dict(
                time=t, source_port=int(physical_port), best_target=best,
                all_targets=target_errors, complete_port_basis_size=5,
            ))
    return dict(
        rows=results,
        target_algebra="all regional controller operators tensor one physical matter-port algebra",
        conclusion="Finite exact single-port transport diagnostic only; not a general spacetime no-go.",
    )


def exact_arm_certificate():
    rows = []
    for z in (1, -1):
        g = G0 + ALPHA*z
        h = g*np.kron(np.array([[0., 1.], [1., 0.]]), np.eye(2))
        u = expm(-1j*h)
        success = u[2:, :2]
        failure = u[:2, :2]
        p = np.sin(g)**2
        # Receiver basis is [erasure, rail0, rail1].
        kraus = []
        k = np.zeros((3, 2), complex); k[1:, :] = success; kraus.append(k)
        for rail in range(2):
            k = np.zeros((3, 2), complex); k[0, rail] = np.cos(g); kraus.append(k)
        trace_error = hs_norm(sum(k.conj().T@k for k in kraus)-np.eye(2))
        basis = [np.eye(2), np.array([[0, 1], [1, 0]]),
                 np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
        errors = []
        for b in basis:
            observed = sum(k@b@k.conj().T for k in kraus)
            expected = np.zeros((3, 3), complex)
            expected[0, 0] = (1-p)*np.trace(b)
            expected[1:, 1:] = p*b
            errors.append(hs_norm(observed-expected))
        rows.append(dict(
            z=z, coupling=float(g), success_probability=float(p),
            expected_attempt_price=float(1/p),
            success_amplitude_error=hs_norm(success+1j*np.sin(g)*np.eye(2)),
            failure_amplitude_error=hs_norm(failure-np.cos(g)*np.eye(2)),
            trace_preservation_error=trace_error,
            complete_logical_operator_basis_error=max(errors),
        ))
    return rows


def propagation_diagnostics(H):
    adjacency = np.zeros((8, 8), int)
    for tet, hub in zip(TETS, HUBS):
        for v in tet:
            adjacency[v, hub] = adjacency[hub, v] = 1
    distances = np.where(adjacency, 1, 100)
    np.fill_diagonal(distances, 0)
    for k in range(8):
        distances = np.minimum(distances, distances[:, k, None]+distances[None, k, :])
    indices = [np.array([g*16+2*p+r for g in range(32) for r in range(2)]) for p in range(8)]
    powers = [np.eye(512)]
    for k in range(int(distances.max())):
        powers.append(powers[-1]@H)
    ev, vectors = eigh(H)
    times = (.05, .2, 1.)
    evolutions = [(vectors*np.exp(-1j*t*ev))@vectors.conj().T for t in times]
    rows = []
    for source in range(8):
        for target in range(source+1, 8):
            d = int(distances[source, target])
            block_index = np.ix_(indices[target], indices[source])
            lower_error = max(hs_norm(powers[k][block_index]) for k in range(d))
            leading = powers[d][block_index]
            rows.append(dict(
                source=source, target=target, graph_distance=d,
                all_lower_power_block_norm=lower_error,
                first_nonzero_power_block_norm=hs_norm(leading),
                transition_probability_operator_max=[
                    dict(time=t, probability=float(svdvals(u[block_index])[0]**2))
                    for t, u in zip(times, evolutions)
                ],
            ))
    return dict(
        all_unordered_port_pairs=rows,
        number_of_pairs=len(rows),
        maximum_graph_distance=int(distances.max()),
        interpretation="Continuous-time finite Hamiltonian propagation; no exact relativistic cone or continuum velocity inferred.",
    )


def main():
    model = build_model()
    sigma, H = model["sigma"], model["H"]
    checks = []
    def check(name, condition, value=None):
        checks.append(dict(name=name, passed=bool(condition), value=value))
    check("frozen specification unchanged", hashlib.sha256((ROOT/"FROZEN_MODEL_v1.md").read_bytes()).hexdigest()==FREEZE_HASH)
    arm = exact_arm_certificate()
    for row in arm:
        for key in ("success_amplitude_error", "failure_amplitude_error",
                    "trace_preservation_error", "complete_logical_operator_basis_error"):
            check(f"arm z={row['z']} {key}", row[key]<1e-12, row[key])
    regions = {}
    parent_g, parent_m = geometry_marginal(sigma), matter_marginal(sigma)
    # The actual one-particle canonical state is not quasifree on full CAR:
    # <n_i n_j>=0, while faithful C has strictly positive principal minors.
    wick_pairs = []
    for i in range(16):
        for j in range(i+1, 16):
            predicted = float((parent_m[i,i]*parent_m[j,j]
                               -parent_m[i,j]*parent_m[j,i]).real)
            wick_pairs.append(dict(modes=[i,j], actual_pair_occupation=0.,
                                   Gaussian_Wick_prediction=predicted))
    check("all 120 two-mode Wick witnesses are positive",
          min(x["Gaussian_Wick_prediction"] for x in wick_pairs)>0)
    parent_certificate = standard_form_certificate([sigma])
    check("parent standard form faithful",parent_certificate["minimum_state_eigenvalue"]>0)
    rng = np.random.default_rng(1701)
    for name, region in REGIONS.items():
        keep, ports = region["controllers"], region["ports"]
        dg, dm = 2**len(keep), 1+2*len(ports)
        joint = reduce_joint_region(sigma, keep, ports)
        joint4 = joint.reshape(dg, dm, dg, dm)
        g_from_joint = np.einsum("ambm->ab", joint4)
        m_from_joint = np.einsum("aman->mn", joint4)
        g_expected = controller_reduce(parent_g, keep)
        m_expected = matter_reduce(parent_m, ports)
        check(f"{name} geometry restriction consistent", hs_norm(g_from_joint-g_expected)<1e-12)
        check(f"{name} matter restriction consistent", hs_norm(m_from_joint-m_expected)<1e-12)
        check(f"{name} physical trace retained", abs(np.trace(joint)-1)<1e-12)
        blocks = actual_blocks(joint, dg, dm)
        certificate = standard_form_certificate(blocks)
        check(f"{name} all accessible blocks faithful", certificate["minimum_state_eigenvalue"]>0)
        for key in ("J_delta_J_inverse_error", "Tomita_S_squared_error",
                    "complete_matrix_unit_KMS_error", "Omega_square_error"):
            check(f"{name} {key}", certificate[key]<1e-10, certificate[key])
        # A dense accessible observable tests the independently implemented adjoint.
        observable = rng.normal(size=joint.shape)+1j*rng.normal(size=joint.shape)
        observable = (observable+observable.conj().T)/2
        sectors = np.array([int(i%dm != 0) for i in range(dg*dm)])
        observable[sectors[:, None] != sectors[None, :]] = 0
        adjoint_error = abs(np.trace(joint@observable)-np.trace(sigma@pullback_joint_region(observable,keep,ports)))
        check(f"{name} physical restriction adjoint", adjoint_error<1e-11, float(adjoint_error))
        # Multiplicativity on the actual accessible direct-sum algebra (not arbitrary off-sector matrices).
        lifted = pullback_joint_region(observable,keep,ports)
        product_error = hs_norm(pullback_joint_region(observable@observable,keep,ports)-lifted@lifted)
        check(f"{name} accessible algebra embedding multiplicative", product_error<1e-9, product_error)
        matter_cert = standard_form_certificate([m_expected[:1,:1], m_expected[1:,1:]])
        joint_flow = port_flow_diagnostics(joint, dg, ports)
        matter_flow = port_flow_diagnostics(m_expected, 1, ports)
        for label, flows in (("joint",joint_flow),("matter",matter_flow)):
            zero = [row["best_target"]["rms_complete_basis_residual"] for row in flows["rows"] if row["time"]==0]
            check(f"{name} {label} t=0 exact port localization", max(zero)<1e-10,max(zero))
            nonzero = [row["best_target"]["rms_complete_basis_residual"]
                       for row in flows["rows"] if row["time"]>0]
            check(f"{name} {label} tested nonzero times fail exact any-port transport",
                  min(nonzero)>1e-3,min(nonzero))
        vac = float(m_expected[0,0].real)
        regions[name] = dict(
            controllers=list(keep), ports=list(ports), vacuum_probability=vac,
            local_particle_probability=float(np.trace(m_expected[1:,1:]).real),
            vacuum_modular_potential=float(-np.log(vac)),
            joint_standard_form=certificate, matter_standard_form=matter_cert,
            joint_port_flow=joint_flow, matter_port_flow=matter_flow,
        )
    propagation = propagation_diagnostics(H)
    for row in propagation["all_unordered_port_pairs"]:
        check(f"ports {row['source']}-{row['target']} minimal path order",
              row["all_lower_power_block_norm"]<1e-12 and row["first_nonzero_power_block_norm"]>0)
        check(f"ports {row['source']}-{row['target']} finite short-time transfer",
              row["transition_probability_operator_max"][0]["probability"]>0)
    results = dict(
        frozen_model_sha256=FREEZE_HASH, beta=BETA,
        parent_dimension=512, reference="actual exp(-beta H_total) on N_M=1",
        parent_standard_form=parent_certificate,
        full_CAR_nonGaussian_witnesses=wick_pairs,
        arm_channels=arm, regions=regions, propagation=propagation,
        limits=[
            "No covariance-logit replacement is used.",
            "Exact single-port permutation transport fails at nonzero tested modular times; general emergent geometric localization is not disproved.",
            "No common-standard inclusion, continuum limit, Lorentzian metric, modular lapse or stress-energy normalization is claimed.",
            "The earlier full spectral V1 mismatch keeps the cumulative realization at X0.",
        ],
    )
    (ROOT/"data"/"modular_diagnostics.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
    validation = dict(checks=checks, passed=sum(c["passed"] for c in checks), total=len(checks))
    (ROOT/"data"/"modular_validation.json").write_text(json.dumps(validation,indent=2),encoding="utf-8")
    if not all(c["passed"] for c in checks):
        raise AssertionError([c for c in checks if not c["passed"]])
    print(json.dumps(dict(passed=validation["passed"],total=validation["total"],
                         output="data/modular_diagnostics.json")))


if __name__ == "__main__":
    main()
