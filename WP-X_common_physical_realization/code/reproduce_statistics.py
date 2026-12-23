"""Actual frozen WP-X interacting-reference diagnostics. Import-safe.

All fitted eta quantities are negative certificates; no coefficient, state,
constraint or physical model is selected by a residual.
"""
from pathlib import Path
import hashlib
import json
import platform
import sys
import numpy as np
import scipy
from scipy.linalg import eigh
from common_model import (
    build_model, geometry_marginal, matter_marginal, hermitian_log, entropy,
    controller_reduce, controller_lift, matter_reduce, matter_lift,
    REGIONS, FREEZE_HASH,
)
from geometry import geometry_table

ROOT = Path(__file__).resolve().parents[1]


def pairing(a, b):
    return float(np.vdot(a, b).real)


def hs(a):
    return float(np.sqrt(pairing(a, a)))


def orthonormal_span(operators):
    basis = []
    for operator in operators:
        out = operator.copy()
        for _ in range(2):
            for b in basis:
                out -= pairing(b, out) * b
        length = hs(out)
        if length > 1e-10:
            basis.append(out / length)
    return basis


def tangent_part(operator, basis):
    out = operator.copy()
    for _ in range(2):
        for b in basis:
            out -= pairing(b, out) * b
    return (out + out.conj().T) / 2


def normalized(operator):
    length = hs(operator)
    if length < 1e-13:
        raise ValueError("Zero witness")
    return operator / length


def density_record(rho):
    values = eigh(rho, eigvals_only=True, check_finite=True)
    return dict(trace=float(np.trace(rho).real),
                minimum_eigenvalue=float(values.min()),
                maximum_eigenvalue=float(values.max()))


def evaluate():
    checks = []
    names = set()

    def check(name, condition, value=None):
        if name in names:
            raise AssertionError("Duplicate check name: " + name)
        names.add(name)
        checks.append(dict(name=name, passed=bool(condition), value=value))
        if not condition:
            raise AssertionError(name + ": " + str(value))

    model = build_model()
    H, sigma, HG = model["H"], model["sigma"], model["HG"]
    n = H.shape[0]
    tab = geometry_table()
    A = np.kron(np.diag(tab["A"]), np.eye(16))
    V = np.kron(np.diag(tab["V"]), np.eye(16))
    Q = np.kron(np.diag(tab["Q"]), np.eye(16))
    rhoG, rhoM = geometry_marginal(sigma), matter_marginal(sigma)
    KG, KM = -hermitian_log(rhoG), -hermitian_log(rhoM)
    BG = np.kron(KG, np.eye(16))
    BM = np.kron(np.eye(32), KM)
    B = BG + BM
    primary = orthonormal_span([np.eye(n), H])
    basis = orthonormal_span([np.eye(n), H, V])
    check("common_constraint_rank_is_3", len(basis) == 3, len(basis))
    check("full_sector_dimension_is_512", n == 512, n)
    check("same_actual_reference_trace", abs(np.trace(sigma)-1) < 1e-12)
    check("reference_geometry_trace", abs(np.trace(rhoG)-1) < 1e-12)
    check("reference_matter_trace", abs(np.trace(rhoM)-1) < 1e-12)
    check("reference_energy_stationarity", hs(H@sigma-sigma@H) < 2e-12)

    probabilities = np.exp(-model["beta"]*(model["eigenvalues"]-model["eigenvalues"].min()))
    probabilities /= probabilities.sum()
    sigma_min = float(probabilities.min())
    logZ = float(-model["beta"]*model["eigenvalues"].min()
                 + np.log(np.exp(-model["beta"]*(model["eigenvalues"]-model["eigenvalues"].min())).sum()))
    Kjoint = model["beta"]*H + logZ*np.eye(n)
    L = B-Kjoint
    Sjoint = float(-np.dot(probabilities, np.log(probabilities)))
    SG, SM = entropy(rhoG), entropy(rhoM)
    mutual_information = SG+SM-Sjoint
    check("interacting_reference_has_nonzero_mutual_information",
          mutual_information > 1e-5, mutual_information)
    check("correlation_operator_mean_is_mutual_information",
          abs(pairing(sigma, L)-mutual_information) < 1e-11,
          pairing(sigma, L)-mutual_information)
    check("controller_transverse_expectations_strictly_negative",
          all(pairing(rhoG, x) < -1e-6 for x in model["X"]),
          [pairing(rhoG,x) for x in model["X"]])

    # Full-quotient diagnostics; eta is merely the least-squares obstruction
    # bound across all real eta. It is not a selected physical coupling.
    pG = tangent_part(BG, basis)
    pA = tangent_part(A, basis)
    pQ = tangent_part(Q, basis)
    pB = tangent_part(B, basis)
    eta_projection = pairing(pA, pG)/pairing(pA, pA)
    eta_residual = pG-eta_projection*pA
    macro_gram = np.array([[pairing(pA,pA), pairing(pA,pQ)],
                           [pairing(pQ,pA), pairing(pQ,pQ)]])
    macro_eigenvalues = np.linalg.eigvalsh(macro_gram)
    check("two_independent_recorded_macro_differentials",
          macro_eigenvalues.min() > 1e-7, macro_eigenvalues.tolist())
    check("full_domain_compensation_residual_nonzero", hs(pB)>1e-3, hs(pB))
    check("all_eta_geometry_entropy_area_residual_nonzero",
          hs(eta_residual)>1e-3, hs(eta_residual))

    # Exact eta-independent analytic witness: no area or volume response,
    # nonzero dS_G, and the physical energy is fixed by a hopping correction.
    D = KG-np.diag(np.diag(KG))
    Y = np.kron(D, np.eye(16))
    J = H-np.kron(HG, np.eye(16))
    coefficient = pairing(H,Y)/pairing(J,J)
    Xeta_raw = Y-coefficient*J
    Xeta = normalized(Xeta_raw)
    check("eta_witness_nonzero_controller_coherence", hs(D)>1e-5, hs(D))
    check("eta_witness_hopping_orthogonal_geometric_modular",
          abs(pairing(BG,J))<1e-12, pairing(BG,J))
    expected_eta_slope = 16*pairing(D,D)/hs(Xeta_raw)
    check("eta_witness_exact_entropy_slope_formula",
          abs(pairing(BG,Xeta)-expected_eta_slope)<1e-11,
          dict(actual=pairing(BG,Xeta), expected=expected_eta_slope))

    regional = {}
    Bregions = {}
    entropy_maps = {
        "global_geometry": lambda rho: entropy(geometry_marginal(rho)),
        "global_matter": lambda rho: entropy(matter_marginal(rho)),
        "global_sum": lambda rho: entropy(geometry_marginal(rho))+entropy(matter_marginal(rho)),
    }
    for name, spec in REGIONS.items():
        keep, ports = spec["controllers"], spec["ports"]
        g = controller_reduce(rhoG, keep)
        m = matter_reduce(rhoM, ports)
        kg, km = -hermitian_log(g), -hermitian_log(m)
        bg = np.kron(controller_lift(kg, keep), np.eye(16))
        bm = np.kron(np.eye(32), matter_lift(km, ports))
        b = bg+bm
        Bregions[name] = b
        regional[name] = dict(
            geometry_dimension=len(g), matter_algebra="C direct-sum M_10",
            matter_vacuum_probability=float(m[0,0]),
            matter_particle_probability=float(np.trace(m[1:,1:])),
            geometry_entropy=entropy(g), matter_entropy=entropy(m),
            compensation_quotient_norm=hs(tangent_part(b,basis)),
            geometry_modular_offdiagonal_norm=hs(kg-np.diag(np.diag(kg))),
            matter_modular_offdiagonal_norm=hs(km-np.diag(np.diag(km))),
        )
        check(name+"_local_vacuum_probability_retained", 0 < m[0,0] < 1, float(m[0,0]))
        check(name+"_local_matter_trace", abs(np.trace(m)-1)<1e-12)
        check(name+"_regional_compensation_residual_nonzero",
              regional[name]["compensation_quotient_norm"]>1e-3,
              regional[name]["compensation_quotient_norm"])
        check(name+"_actual_matter_offdiagonal_nonzero",
              hs(m-np.diag(np.diag(m)))>1e-5)
        check(name+"_regional_geometry_faithful", np.linalg.eigvalsh(g).min()>0)
        check(name+"_regional_matter_faithful", np.linalg.eigvalsh(m).min()>0)
        entropy_maps[name+"_sum"] = (
            lambda rho, keep=keep, ports=ports:
            entropy(controller_reduce(geometry_marginal(rho),keep))
            +entropy(matter_reduce(matter_marginal(rho),ports)))

    Xarea = normalized(pA)
    Xcurvature = normalized(pQ-pairing(pQ,Xarea)*Xarea)
    witnesses = {
        "eta_independent_fixed_area": Xeta,
        "recorded_area_direction": Xarea,
        "independent_recorded_curvature_direction": Xcurvature,
        "global_compensation_failure": normalized(pB),
    }
    witnesses.update({name+"_compensation_failure":normalized(tangent_part(b,basis))
                      for name,b in Bregions.items()})

    # All witnesses are normalized to HS norm one, so ||X||op <= 1.
    # |t| <= sigma_min/4 gives rho(t) >= 3 sigma_min/4 I analytically.
    step = sigma_min/4
    records = {}
    observables = dict(I=np.eye(n), H=H, V_wire=V, A_wire=A, Q_wire=Q,
                       global_geometry=BG, global_matter=BM, global_sum=B,
                       **{name+"_sum":b for name,b in Bregions.items()})
    for name, X in witnesses.items():
        responses = {label:pairing(op,X) for label,op in observables.items()}
        for label in ("I","H","V_wire"):
            check(name+"_fixes_"+label, abs(responses[label])<2e-10, responses[label])
        check(name+"_unit_HS_norm", abs(hs(X)-1)<1e-12)
        plus,minus = sigma+step*X, sigma-step*X
        plus_min = float(eigh(plus,eigvals_only=True,subset_by_index=[0,0])[0])
        minus_min = float(eigh(minus,eigvals_only=True,subset_by_index=[0,0])[0])
        check(name+"_positive_two_sided_states",
              min(plus_min,minus_min)>.70*sigma_min,
              dict(plus=plus_min,minus=minus_min,bound=.75*sigma_min))
        differences = {}
        for label, functional in entropy_maps.items():
            slope = (functional(plus)-functional(minus))/(2*step)
            analytic = responses[label]
            error = abs(slope-analytic)
            differences[label] = dict(analytic=analytic, central_difference=slope,
                                      absolute_error=error)
            check(name+"_"+label+"_first_law", error<2e-5, error)
        records[name] = dict(
            step=step, positivity_lower_bound=.75*sigma_min,
            actual_minimum_eigenvalues=[minus_min,plus_min],
            responses=responses, entropy_first_law=differences,
        )
    check("eta_witness_fixes_recorded_area",
          abs(records["eta_independent_fixed_area"]["responses"]["A_wire"])<1e-10)
    check("eta_witness_fixes_recorded_curvature",
          abs(records["eta_independent_fixed_area"]["responses"]["Q_wire"])<1e-10)
    check("eta_witness_changes_geometric_control_entropy",
          records["eta_independent_fixed_area"]["responses"]["global_geometry"]>1e-4)
    check("area_witness_has_nonzero_recorded_area_response",
          abs(records["recorded_area_direction"]["responses"]["A_wire"])>1e-4)
    check("curvature_witness_fixes_recorded_area",
          abs(records["independent_recorded_curvature_direction"]["responses"]["A_wire"])<1e-9)
    check("curvature_witness_changes_recorded_curvature",
          abs(records["independent_recorded_curvature_direction"]["responses"]["Q_wire"])>1e-4)

    # Direct check of reduction/pullback duality on a deterministic common
    # witness. This does not assume compression is an algebra.
    for name,spec in REGIONS.items():
        X = witnesses["recorded_area_direction"]
        dxg = controller_reduce(geometry_marginal(X),spec["controllers"])
        dxm = matter_reduce(matter_marginal(X),spec["ports"])
        kg = -hermitian_log(controller_reduce(rhoG,spec["controllers"]))
        km = -hermitian_log(matter_reduce(rhoM,spec["ports"]))
        error = abs(pairing(kg,dxg)+pairing(km,dxm)-pairing(Bregions[name],X))
        check(name+"_physical_restriction_pullback_duality",error<1e-11,error)

    result = dict(
        model="WP-X frozen v1; no revision", freeze_sha256=FREEZE_HASH,
        runtime=dict(executable=sys.executable,python=platform.python_version(),
                     numpy=np.__version__,scipy=scipy.__version__),
        status="same-model statistical diagnostics; not X1-X6 achievement",
        trace="ordinary physical N_M=1 sector trace",
        entropy_scope="geometric control factor; not identified with gravitational boundary entropy",
        constraints=["I","H_total","V_wire"],
        constraint_rank=len(basis), real_hermitian_tangent_dimension=n*n-len(basis),
        reference=dict(beta=model["beta"],minimum_eigenvalue=sigma_min,
                       geometry_entropy=SG,matter_entropy=SM,joint_entropy=Sjoint,
                       mutual_information=mutual_information,
                       geometry_modular_offdiagonal_norm=hs(D),
                       geometry_transverse_expectations=[pairing(rhoG,x) for x in model["X"]],
                       mean_area=pairing(sigma,A),mean_volume=pairing(sigma,V),
                       mean_recorded_curvature=pairing(sigma,Q)),
        quotient=dict(global_compensation_HS_norm=hs(pB),
                      global_primary_energy_only_HS_norm=hs(tangent_part(B,primary)),
                      geometric_entropy_HS_norm=hs(pG),
                      all_eta_minimum_HS_residual=hs(eta_residual),
                      mathematical_minimizer_not_a_physical_coupling=eta_projection,
                      eta_independent_witness_slope=expected_eta_slope),
        macro_response=dict(gram=macro_gram.tolist(),eigenvalues=macro_eigenvalues.tolist(),
                            rank=2,interpretation="two independent recorded expectation responses"),
        regional=regional,witnesses=records,checks=checks,
        checks_count=len(checks),distinct_check_names=len(names),
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    )
    return result


if __name__ == "__main__":
    result = evaluate()
    destination = ROOT/"data"/"statistics_diagnostics.json"
    destination.parent.mkdir(parents=True,exist_ok=True)
    destination.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(dict(path=str(destination),checks=result["checks_count"],
                         quotient=result["quotient"],macro_rank=result["macro_response"]["rank"])))

