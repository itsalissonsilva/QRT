"""WP15: joint quantum-shape/matter equilibrium, no area-fitted weights.

Run directly; writes only relational_*.json in this package's data directory.
numpy/scipy are required. All logarithms are natural; hbar=kappa=1.
The microcanonical restrictions are exact V and Q. Energy is fixed in mean;
the uniform reference is beta=0, NOT a sharp-energy microcanonical state.
"""
from pathlib import Path
from math import comb, lgamma
import json
import numpy as np
from scipy.linalg import expm

OUT = Path(__file__).resolve().parents[1] / "data"
V0 = float(np.sqrt(np.sqrt(3) / 18))


def entropy(rho):
    ev = np.linalg.eigvalsh((rho + rho.conj().T) / 2)
    assert ev.min() > -2e-12
    ev = ev[ev > 1e-13]  # exact fixed supports; no log clipping of small positives
    return float(-np.dot(ev, np.log(ev)))


def log_support(rho):
    ev, u = np.linalg.eigh((rho + rho.conj().T) / 2)
    vals = np.zeros_like(ev)
    pos = ev > 1e-13
    vals[pos] = np.log(ev[pos])
    return (u * vals) @ u.conj().T


def reduced(rho, basis, side):
    labels = sorted(set(row[side] for row in basis))
    lookup = {row: i for i, row in enumerate(labels)}
    ans = np.zeros((len(labels), len(labels)), complex)
    for a, ra in enumerate(basis):
        for b, rb in enumerate(basis):
            if ra[1-side] == rb[1-side]:
                ans[lookup[ra[side]], lookup[rb[side]]] += rho[a, b]
    return ans, labels


def pullback(local, labels, basis, side):
    lookup = {row: i for i, row in enumerate(labels)}
    ans = np.zeros((len(basis), len(basis)), complex)
    for a, ra in enumerate(basis):
        for b, rb in enumerate(basis):
            if ra[1-side] == rb[1-side]:
                ans[a, b] = local[lookup[ra[side]], lookup[rb[side]]]
    return ans


def hs_project(x, charges):
    """Orthogonal projection off independent physical constraint gradients."""
    gram = np.array([[np.trace(a.conj().T @ b).real for b in charges]
                     for a in charges])
    rhs = np.array([np.trace(a.conj().T @ x).real for a in charges])
    coeff = np.linalg.pinv(gram, rcond=1e-12) @ rhs
    return x - sum(c*a for c, a in zip(coeff, charges))


def shape_cell_check():
    sx = np.array([[0, 1], [1, 0]], complex)
    sy = np.array([[0, -1j], [1j, 0]], complex)
    sz = np.diag([1., -1.])
    q12 = -.25*np.eye(2) - .5*sz
    q13 = -.25*np.eye(2) + .25*sz - np.sqrt(3)/4*sx
    triple = np.sqrt(3)/4*sy
    comm = q12 @ q13 - q13 @ q12
    assert np.linalg.norm(comm - 1j*triple) < 1e-14
    assert np.linalg.norm(q12 + .75*np.eye(2) - np.diag([0, 1])) < 1e-14
    return {"Q12": q12.real.tolist(), "Q13": q13.real.tolist(),
            "commutator_error": float(np.linalg.norm(comm - 1j*triple)),
            "positive_volume": V0,
            "full_cell_volume_spectrum": [0., V0, V0]}


def build_model(m=3, omega=1., exchange=.37, transport=.23):
    """Four geometry cells, one vacancy, three occupied shape qubits.

    Geometry digits: 0 vacant, 1 occupied logical0, 2 occupied logical1.
    Matter digits: 0 ground, 1 excited. Exactly one logical excitation.
    Exchange is K_(4,m), conditional on occupied geometry. Vacancy transport
    swaps a vacancy with either shape label along a four-site ring.
    """
    basis = []
    for vacancy in range(4):
        g0 = [1]*4
        g0[vacancy] = 0
        for c in range(4):
            if c != vacancy:
                gg = g0.copy()
                gg[c] = 2
                basis.append((tuple(gg), tuple([0]*m)))
        for a in range(m):
            mm = [0]*m
            mm[a] = 1
            basis.append((tuple(g0), tuple(mm)))
    lookup = {row: i for i, row in enumerate(basis)}
    d = len(basis)
    h_exchange = np.zeros((d, d))
    h_transport = np.zeros((d, d))
    for a, (gg, mm) in enumerate(basis):
        for c in range(4):
            for b in range(m):
                if gg[c] == 2 and mm[b] == 0:
                    gnew, mnew = list(gg), list(mm)
                    gnew[c], mnew[b] = 1, 1
                    j = lookup[(tuple(gnew), tuple(mnew))]
                    h_exchange[a, j] = h_exchange[j, a] = exchange
        for c in range(4):
            b = (c+1) % 4
            if (gg[c] == 0) != (gg[b] == 0):
                gnew = list(gg)
                gnew[c], gnew[b] = gnew[b], gnew[c]
                j = lookup[(tuple(gnew), mm)]
                h_transport[a, j] = transport
    assert np.linalg.norm(h_transport-h_transport.T) < 1e-14
    h = omega*np.eye(d) + h_exchange + h_transport
    which_g = np.array([2 in g for g, _ in basis], dtype=float)
    ng = np.diag(which_g)
    sigma = np.eye(d)/d
    p0 = 3/(3+m)
    direction = np.diag(which_g/12 - (1-which_g)/(4*m))
    assert np.linalg.norm(h @ sigma-sigma @ h) < 1e-14
    assert abs(np.trace(direction)) < 1e-13
    assert abs(np.trace(direction @ h)) < 1e-13
    return basis, h, sigma, direction, ng, p0


def analyze_model(m):
    basis, h, sigma, direction, ng, p0 = build_model(m)
    d = len(basis)
    rg, gl = reduced(sigma, basis, 0)
    rm, ml = reduced(sigma, basis, 1)
    kg = -log_support(rg)
    km = -log_support(rm)
    kg_shell = pullback(kg, gl, basis, 0)
    km_shell = pullback(km, ml, basis, 1)
    grad = kg_shell + km_shell
    residual = hs_project(grad, [np.eye(d), h])
    ds_g = float(np.trace(direction @ kg_shell).real)
    ds_m = float(np.trace(direction @ km_shell).real)
    eps = 1e-5
    vals = []
    for p in [p0-eps, p0, p0+eps]:
        rho = sigma+(p-p0)*direction
        a, _ = reduced(rho, basis, 0)
        b, _ = reduced(rho, basis, 1)
        vals.append([entropy(a), entropy(b), entropy(rho)])
    fd = (np.array(vals[2])-np.array(vals[0]))/(2*eps)
    assert max(abs(fd[0]-ds_g), abs(fd[1]-ds_m), abs(fd[2])) < 2e-8
    expected = np.array([np.log(m), -np.log(3.)])
    assert np.max(np.abs(expected-[ds_g, ds_m])) < 1e-12
    # Actual state geometry: fixed face spin, changing pair correlator.
    q12_sum = np.diag([sum(-.75 if x == 1 else .25 if x == 2 else 0.
                              for x in gg) for gg, _ in basis])
    q13_sum_diagonal = np.diag([sum(-.5 if x == 2 else 0. for x in gg)
                                         for gg, _ in basis])
    volume = np.eye(d)*3*V0
    volume_der = float(np.trace(direction @ volume).real)
    rng = np.random.default_rng(2815+m)
    random_checks = []
    for _ in range(8):
        raw = rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d))
        x = hs_project((raw+raw.conj().T)/2, [np.eye(d), h])
        x /= np.linalg.norm(x)
        delta = .01/d
        rho = sigma+delta*x
        assert np.linalg.eigvalsh(rho).min() > 0
        slope = float(np.trace(x @ grad).real)
        if m == 3:
            assert abs(slope) < 1e-12
        random_checks.append(slope)
    # Global max entropy and constrained BKM Hessian at I/d.
    x = direction/np.linalg.norm(direction)
    bkm = float(d*np.trace(x @ x).real)
    hess_step = 2e-4
    hessian_fd = (entropy(sigma+hess_step*direction)-2*entropy(sigma)
                  +entropy(sigma-hess_step*direction))/hess_step**2
    assert abs(hessian_fd + (1/p0 + 1/(1-p0))) < 2e-6
    # Physical exchange evolution from a nonequilibrium preparation.
    rho_initial = sigma+(.72-p0)*direction
    trajectory = []
    for t in np.linspace(0, 4., 33):
        u = expm(-1j*t*h)
        rho = u @ rho_initial @ u.conj().T
        gr, _ = reduced(rho, basis, 0)
        mr, _ = reduced(rho, basis, 1)
        trajectory.append({"time": float(t), "geometry_excitation": float(np.trace(rho@ng).real),
                           "shape_Q12_sum": float(np.trace(rho@q12_sum).real),
                           "entropy_geometry": entropy(gr), "entropy_matter": entropy(mr),
                           "entropy_joint": entropy(rho), "energy": float(np.trace(rho@h).real)})
    excitation_range = float(np.ptp([r["geometry_excitation"] for r in trajectory]))
    assert excitation_range > .02
    vacancy0 = np.diag([float(gg[0] == 0) for gg, _ in basis])
    vacancy_commutator = float(np.linalg.norm(h@vacancy0-vacancy0@h))
    assert vacancy_commutator > .1
    # Exact repeated-copy macrostate counting, not an entropy-defined weight.
    counting=[]
    for copies in [20,100,500]:
        logs=np.array([lgamma(copies+1)-lgamma(k+1)-lgamma(copies-k+1)
                       +k*np.log(12)+(copies-k)*np.log(4*m)
                       for k in range(copies+1)])
        mode=int(np.argmax(logs))
        counting.append({"copies":copies,"mode_geometry_excitation_fraction":mode/copies,
                         "log_count_at_mode_per_copy":float(logs[mode]/copies),
                         "limiting_log_shell_dimension":float(np.log(d)),
                         "geometry_fraction_variance":float(p0*(1-p0)/copies)})
    # Count the full, nonconstant volume spectrum before the hard selection.
    full_volume_counts = {str(n): int(comb(4,n)*2**n) for n in range(5)}
    result = {
        "matter_qubits": m, "active_geometry_cells": 3, "vacancy_positions": 4,
        "ambient_geometry_dimension": 81, "ambient_matter_dimension": 2**m,
        "volume_sector_geometry_dimension": 32, "shell_dimension": d,
        "volume_eigenvalue_multiplicities_n_times_v0": full_volume_counts,
        "reference_geometry_excitation": p0, "reference_energy": float(np.trace(sigma@h)),
        "energy_variance": float(np.trace(sigma@h@h)-np.trace(sigma@h)**2),
        "energy_shell_status": "V,Q sharp; H fixed in mean, beta=0, not sharp energy",
        "reference_entropies_geometry_matter_joint": vals[1],
        "analytic_slopes_geometry_matter_joint": [ds_g,ds_m,0.],
        "finite_difference_slopes": fd.tolist(), "mutual_information_slope": ds_g+ds_m,
        "full_tangent_sum_entropy_residual_HS": float(np.linalg.norm(residual)),
        "independent_constraint_rank": int(np.linalg.matrix_rank(np.array(
            [np.eye(d).reshape(-1), h.reshape(-1)]))),
        "fixed_mean_energy_tangent_dimension": d*d-2,
        "random_admissible_tangent_entropy_sum_slopes": random_checks,
        "path_positivity_interval_for_t_equals_p_minus_p0": [-p0,1-p0],
        "shape_Q12_sum_derivative": float(np.trace(direction@q12_sum).real),
        "shape_Q13_sum_derivative": float(np.trace(direction@q13_sum_diagonal).real),
        "volume_derivative": volume_der,
        "spectral_area_status": "not reconstructed; face Casimir area sum fixed",
        "joint_BKM_on_unit_HS_tangent": bkm,
        "joint_entropy_path_hessian_fd": float(hessian_fd),
        "joint_entropy_path_hessian_exact": -(1/p0+1/(1-p0)),
        "geometry_matter_exchange_commutator_norm": float(np.linalg.norm(h@ng-ng@h)),
        "vacancy_position_commutator_norm": vacancy_commutator,
        "repeated_copy_macrostate_counts": counting,
        "nonequilibrium_geometry_excitation_range": excitation_range,
        "time_evolution_energy_drift": float(np.ptp([r["energy"] for r in trajectory])),
        "time_evolution_joint_entropy_drift": float(np.ptp([r["entropy_joint"] for r in trajectory]))
    }
    return result, trajectory


def ring_local_transfer():
    """Same six-site fixed-occupancy model as WP15E; actual local extensions."""
    n = 6
    h = np.eye(n)
    for i in range(n):
        h[i,(i+1)%n] = h[(i+1)%n,i] = .37
    rows = []
    for k in [1,2,3]:
        gs = list(range(0,2*k,2))
        ms = list(range(1,2*k,2))
        region = gs+ms
        complement = [i for i in range(n) if i not in region]
        x = np.diag([1/k if i in gs else -1/k if i in ms else 0. for i in range(n)])
        sigma = np.eye(n)/n
        basis = []
        for i in range(n):
            g = tuple(int(i == j) for j in gs)
            m = tuple(int(i == j) for j in ms)
            c = tuple(int(i == j) for j in complement)
            basis.append((g,m,c))
        def marginal(rho, selected):
            rb = [(tuple(b[a] for a in selected),
                   tuple(b[a] for a in range(3) if a not in selected)) for b in basis]
            return reduced(rho, rb, 0)[0]
        eps = 1e-6
        slopes = {}
        for name,selected in [("G",[0]),("M",[1]),("R",[0,1]),("C",[2])]:
            slopes[name] = (entropy(marginal(sigma+eps*x,selected))
                          -entropy(marginal(sigma-eps*x,selected)))/(2*eps)
        expected = np.log(n-k)
        assert abs(slopes["G"]-expected) < 1e-8
        assert abs(slopes["M"]+expected) < 1e-8
        assert abs(slopes["R"]) < 1e-8 and abs(slopes["C"]) < 1e-8
        # Charge-respecting extension: occupied region -> complement vacuum;
        # region vacuum -> maximally mixed one-excitation complement.
        r = len(region)
        tau_r = np.zeros((r+1,r+1),complex)
        tau_r[0,0] = (n-r)/n
        tau_r[1:,1:] = np.eye(r)/n
        tau_r[1,1] += .01
        tau_r[1+k,1+k] -= .01
        ext = np.zeros((n,n),complex)
        for a,i in enumerate(region):
            for b,j in enumerate(region):
                ext[i,j] = tau_r[a+1,b+1]
        if complement:
            for i in complement:
                ext[i,i] = tau_r[0,0]/len(complement)
        identity_rhs = entropy(tau_r)
        if complement:
            identity_rhs += tau_r[0,0].real*np.log(len(complement))
        identity_error = abs(entropy(ext)-identity_rhs)
        assert identity_error < 1e-13
        assert abs(np.trace((ext-sigma)@h)) < 1e-13
        rows.append({"pairs_in_region":k,"region_sites":region,
                     "complement_sites":complement,
                     "entropy_slopes":slopes,"predicted_G_slope":float(expected),
                     "local_charge_derivative":float(np.trace(x[np.ix_(region,region)])),
                     "global_energy_derivative":float(np.trace(x@h)),
                     "extension_entropy_identity_error":identity_error,
                     "R_complement_mutual_information_slope":slopes["R"]+slopes["C"],
                     "G_M_mutual_information_slope":slopes["G"]+slopes["M"]-slopes["R"]})
    # Omit the independent local-charge budget: global charge/energy stay fixed,
    # but move population from exterior matter3 to interior geometry0.
    x = np.zeros((n,n)); x[0,0]=1; x[3,3]=-1
    basis = [(tuple(int(i==j) for j in [0,1]),tuple(int(i==j) for j in [2,3,4,5]))
             for i in range(n)]
    sigma=np.eye(n)/n
    a,l=reduced(sigma,basis,0)
    kr=pullback(-log_support(a),l,basis,0)
    return {"ring_H":h.tolist(),"balanced_regions":rows,
            "omitted_local_charge_control":{
                "global_energy_derivative":float(np.trace(x@h)),
                "global_charge_derivative":float(np.trace(x)),
                "regional_joint_entropy_derivative":float(np.trace(x@kr).real),
                "expected_log4":float(np.log(4)),
                "interpretation":"global equilibrium alone does not fix each regional charge"}}


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    results={}
    trajectories={}
    for m in [2,3,4]:
        results[str(m)],trajectories[str(m)] = analyze_model(m)
    assert results["3"]["full_tangent_sum_entropy_residual_HS"] < 1e-11
    assert results["2"]["full_tangent_sum_entropy_residual_HS"] > .1
    assert results["4"]["full_tangent_sum_entropy_residual_HS"] > .1
    local=ring_local_transfer()
    payload={"cell":shape_cell_check(),"joint_models":results,
             "normalization":{"hbar":1,"kappa":1,"omega":1,"exchange":.37,"vacancy_transport":.23},
             "eta_status":"none introduced; no spectral-area identification"}
    for name,value in [("relational_joint_equilibrium.json",payload),
                       ("relational_exchange_trajectories.json",trajectories),
                       ("relational_local_transfer.json",local)]:
        (OUT/name).write_text(json.dumps(value,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"balanced_entropy_slopes":results["3"]["analytic_slopes_geometry_matter_joint"],
                      "balanced_full_tangent_residual":results["3"]["full_tangent_sum_entropy_residual_HS"],
                      "unequal_count_sum_slopes":[results[str(m)]["mutual_information_slope"] for m in [2,4]],
                      "local_region_slopes":[row["entropy_slopes"] for row in local["balanced_regions"]],
                      "all_checks":"passed"},indent=2))


if __name__ == "__main__":
    main()
