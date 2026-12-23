"""WP12 A/D: finite spectral, symplectic and constrained-spin diagnostics.

Run: python research-history/working-papers/wp12-entanglement-equilibrium/code/spectral_foundations.py
All numerical units use hbar=1. Spectral values are only marked exact when
an analytic certificate is stated; no numerical filter optimization is used.
"""
from pathlib import Path
import itertools as it
import json
import platform
import numpy as np
from scipy.linalg import expm, null_space

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data"
SEED = 12012026
RNG = np.random.default_rng(SEED)
CHECKS = {}


def check(name, residual, tolerance=1e-10):
    value = float(abs(residual))
    CHECKS[name] = {"residual": value, "tolerance": tolerance,
                    "passed": value <= tolerance}
    assert value <= tolerance, (name, value, tolerance)


def dump(name, data):
    OUT.mkdir(exist_ok=True, parents=True)
    (OUT / name).write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def normalized(v):
    return v / np.linalg.norm(v)


def kron(xs):
    result = np.ones((1, 1), dtype=complex)
    for x in xs:
        result = np.kron(result, x)
    return result


def horizontal(psi, tangent):
    return tangent - psi * np.vdot(psi, tangent)


def omega(psi, x, y):
    return float(2 * np.vdot(horizontal(psi, x), horizontal(psi, y)).imag)


def hermitian_basis(d):
    basis = []
    for i in range(d):
        for j in range(i+1, d):
            x = np.zeros((d, d), complex)
            x[i, j] = x[j, i] = 1/np.sqrt(2)
            basis.append(x)
            y = np.zeros((d, d), complex)
            y[i, j], y[j, i] = -1j/np.sqrt(2), 1j/np.sqrt(2)
            basis.append(y)
    for k in range(1, d):
        z = np.zeros(d)
        z[:k], z[k] = 1, -k
        basis.append(np.diag(z) / np.sqrt(k*(k+1)))
    return basis


def reduced(psi, dims, sites):
    other = tuple(i for i in range(len(dims)) if i not in sites)
    a = psi.reshape(dims).transpose(tuple(sites) + other).reshape(
        int(np.prod([dims[i] for i in sites])), -1)
    return a @ a.conj().T


def lift(a, sites, dims):
    other = tuple(i for i in range(len(dims)) if i not in sites)
    order = tuple(sites) + other
    product = np.kron(a, np.eye(int(np.prod([dims[i] for i in other]))))
    ds = tuple(dims[i] for i in order)
    inverse = np.argsort(order)
    return product.reshape(ds+ds).transpose(tuple(inverse)+tuple(inverse+len(dims))).reshape(
        int(np.prod(dims)), int(np.prod(dims)))


def schmidt(psi, dims, sites):
    vals = np.linalg.eigvalsh(reduced(psi, dims, sites))[::-1]
    return vals[vals > 1e-11]


def h2(p):
    p = np.asarray(p)
    p = p[p > 1e-15]
    return float(-p @ np.log2(p))


def projective_checks():
    residuals = []
    for _ in range(12):
        psi = normalized(RNG.normal(size=6)+1j*RNG.normal(size=6))
        a = RNG.normal(size=(6, 6))+1j*RNG.normal(size=(6, 6)); a = (a+a.conj().T)/2
        b = RNG.normal(size=(6, 6))+1j*RNG.normal(size=(6, 6)); b = (b+b.conj().T)/2
        xa = -1j*horizontal(psi, a@psi)
        xb = -1j*horizontal(psi, b@psi)
        expected = (np.vdot(psi, (a@b-b@a)@psi)/1j).real
        residuals.append(abs(omega(psi, xa, xb)-expected))
    check("expectation_commutator_bracket", max(residuals))
    e = null_space(psi.conj().reshape(1, -1))
    tangent = np.concatenate([e, 1j*e], axis=1)
    om = 2*(tangent.conj().T@tangent).imag
    rank = int(np.linalg.matrix_rank(om, tol=1e-10))
    check("CP5_symplectic_rank", rank-10)
    eps = 1e-6
    filtered = lambda t: normalized(expm(t*a)@psi)
    gradient_tangent = horizontal(psi, (filtered(eps)-filtered(-eps))/(2*eps))
    check("complexified_filter_gradient", np.linalg.norm(gradient_tangent-horizontal(psi, a@psi)), 1e-8)
    return {"CP5_real_dimension": 10, "symplectic_rank": rank,
            "maximum_commutator_error": max(residuals)}


def ghz_and_multipartite():
    rows = []
    for p in [.1, .25, .5, .7, .9]:
        phi = .63
        psi = np.array([np.sqrt(1-p), np.exp(1j*phi)*np.sqrt(p)])
        dp = np.array([-1/(2*np.sqrt(1-p)), np.exp(1j*phi)/(2*np.sqrt(p))])
        df = np.array([0, 1j*np.exp(1j*phi)*np.sqrt(p)])
        om = omega(psi, dp, df)
        gp = 2*np.vdot(horizontal(psi, dp), horizontal(psi, dp)).real
        gf = 2*np.vdot(horizontal(psi, df), horizontal(psi, df)).real
        check("GHZ_omega_"+str(p), om-1)
        check("GHZ_metric_p_"+str(p), gp-1/(2*p*(1-p)))
        check("GHZ_metric_phi_"+str(p), gf-2*p*(1-p))
        rows.append({"p":p, "phi":phi, "all_ordinary_F":2,
                     "F_certificate":"invertible local map to three-party GHZ(2)",
                     "omega_p_phi":om, "entropy_bits":h2([p, 1-p]),
                     "g_pp":float(gp), "g_phi_phi":float(gf),
                     "entropy_derivative_nats":float(np.log((1-p)/p))})
    ghz = np.zeros(8, complex); ghz[0], ghz[7] = np.sqrt(2/3), np.sqrt(1/3)
    w = np.zeros(8, complex); w[[1, 2, 4]] = 1/np.sqrt(3)
    err = max(np.max(abs(schmidt(ghz, (2,)*3, (i,))-schmidt(w, (2,)*3, (i,)))) for i in range(3))
    check("GHZ_W_complete_bipartite_spectra", err)
    return {"GHZ_symplectic_family":rows,
            "multipartite_separation":{"all_cut_spectra_error":float(err), "GHZ_F_uniform":2,
                "W_F_uniform":2**h2([1/3, 2/3]),
                "certificate":"GHZ flat marginals; W polytope sum smaller eigenvalues <=1 and entropy concavity"}}


def choi_checks():
    rows = []
    for d in [2, 3, 4]:
        bases = hermitian_basis(d)
        for label, probabilities in [("maximal", np.ones(d)/d),
                                     ("nonmaximal", np.arange(1, d+1)/(d*(d+1)/2))]:
            psi = np.diag(np.sqrt(probabilities)).reshape(-1).astype(complex)
            tangents = [-1j*np.kron(np.eye(d), a)@psi for a in bases]
            om = np.array([[omega(psi, x, y) for y in tangents] for x in tangents])
            rank = int(np.linalg.matrix_rank(om, tol=1e-10))
            expected_rank = 0 if label == "maximal" else d*d-d
            check("Choi_rank_"+label+str(d), rank-expected_rank)
            formula = np.array([[(np.trace(np.diag(probabilities)@(a@b-b@a))/1j).real
                                  for b in bases] for a in bases])
            check("Choi_commutator_"+label+str(d), np.max(abs(om-formula)))
            rows.append({"d":d, "probe":label, "Schmidt_weights":probabilities.tolist(),
                         "manifold_real_dimension":d*d-1, "two_form_rank":rank,
                         "nullity":d*d-1-rank, "max_abs_omega":float(np.max(abs(om)))})
    # Coherent control with variable population and relative phase: orthogonal
    # branches. The restored curvature comes from retained branch data.
    q, phase = .37, .42
    psi = np.array([np.sqrt(1-q), np.exp(1j*phase)*np.sqrt(q)])
    dq = np.array([-1/(2*np.sqrt(1-q)), np.exp(1j*phase)/(2*np.sqrt(q))])
    dphase = np.array([0, 1j*np.exp(1j*phase)*np.sqrt(q)])
    check("coherent_control_q_phase", omega(psi, dq, dphase)-1)
    return {"unitary_probe_orbits":rows, "coherent_control_omega_q_phase":omega(psi, dq, dphase),
            "note":"Nonmaximal probes give presymplectic forms; extra branch or multi-time data need not suffice unless independently varied."}


def moment_and_cut_checks():
    psi = normalized(RNG.normal(size=16)+1j*RNG.normal(size=16))
    dims = (2,)*4
    mu = [reduced(psi, dims, (i,))-.5*np.eye(2) for i in range(4)]
    basis = hermitian_basis(2)
    a = basis[0]
    full = lift(a, (1,), dims)
    pairing = np.trace(mu[1]@a).real
    check("moment_map_pairing", pairing-np.vdot(psi, full@psi).real)
    def purity_bracket(s, t):
        aa = lift(2*reduced(psi, dims, s), s, dims)
        bb = lift(2*reduced(psi, dims, t), t, dims)
        return float((np.vdot(psi, (aa@bb-bb@aa)@psi)/1j).real)
    nested = purity_bracket((0,), (0,1))
    crossing = purity_bracket((0,1), (1,2))
    check("nested_purity_bracket", nested)
    assert abs(crossing) > 1e-6
    x = np.array([[0,1],[1,0]], complex); z = np.diag([1,-1])
    aa = lift(np.kron(x,x), (0,1), dims)
    bb = lift(np.kron(z,x), (1,2), dims)
    cc = lift(z, (0,), dims)
    return {"nested_purity_bracket":nested, "crossing_purity_bracket":crossing,
            "overlapping_group_generator_commutator_norm":float(np.linalg.norm(aa@bb-bb@aa)),
            "nested_group_generator_commutator_norm":float(np.linalg.norm(aa@cc-cc@aa)),
            "moment_map_norm_squared":float(sum(np.linalg.norm(x)**2 for x in mu))}


def git_descent_counterexample():
    singlet = np.array([0,1,-1,0], complex)/np.sqrt(2)
    t0 = np.kron(singlet, singlet)
    t = t0.copy(); t[0] += .7
    epsilon = np.array([[0,1],[-1,0]], complex)
    bilinear = kron([epsilon]*4)
    inv0, invt = t0.T@bilinear@t0, t.T@bilinear@t
    check("GIT_nonzero_invariant", inv0-1)
    check("GIT_equal_quadratic_invariant", invt-inv0)
    rank0 = int(np.linalg.matrix_rank(t0.reshape(4,4)))
    rankt = int(np.linalg.matrix_rank(t.reshape(4,4)))
    check("GIT_rank_polystable_limit", rank0-1)
    check("GIT_rank_semistable_input", rankt-2)
    rows = []
    for scale in [.5,.2,.1,.05]:
        g = np.diag([scale,1/scale])
        filtered = kron([g]*4)@t
        expected = t0.copy(); expected[0] += .7*scale**4
        check("GIT_SL_degenerating_curve_"+str(scale), np.linalg.norm(filtered-expected))
        rows.append({"t":scale,"distance_to_T0":float(np.linalg.norm(filtered-t0)),
                     "rank_12_34":int(np.linalg.matrix_rank(filtered.reshape(4,4)))})
    return {"T0":"singlet12 tensor singlet34", "T":"T0+0.7|0000>",
            "one_parameter_subgroup":"diag(t,t^-1) on each of four qubits",
            "nonzero_quadratic_SL_invariant":float(inv0.real),
            "T0_balanced_rank":rank0,"T_balanced_rank":rankt,"curve":rows,
            "conclusion":"Same semistable GIT quotient point, unequal genuine flattening spectral evaluation."}


def spin_spectral_checks():
    up, down = np.eye(2)
    singlet = (np.kron(up, down)-np.kron(down, up))/np.sqrt(2)
    t0 = (np.kron(up, down)+np.kron(down, up))/np.sqrt(2)
    tp, tm = np.kron(up, up), np.kron(down, down)
    a = np.kron(singlet, singlet)
    b = (np.kron(tp, tm)-np.kron(t0, t0)+np.kron(tm, tp))/np.sqrt(3)
    pauli = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
    qops = {s:sum(lift(p/2, (s[0],), (2,)*4)@lift(p/2, (s[1],), (2,)*4) for p in pauli)
            for s in it.combinations(range(4), 2)}
    rows, errs, single_errs = [], [], []
    for p, phi in it.product([.15,.35,.55,.75,.9], [.25,.9,1.6,2.3]):
        psi = np.sqrt(1-p)*a+np.exp(1j*phi)*np.sqrt(p)*b
        single_errs.extend(np.linalg.norm(reduced(psi, (2,)*4, (i,))-.5*np.eye(2)) for i in range(4))
        cuts = []
        for s, q in qops.items():
            vals = np.linalg.eigvalsh(reduced(psi, (2,)*4, s))
            # SU(2) symmetry gives one singlet eigenvalue and three equal triplet
            # eigenvalues. Identify the singleton by the triple-degeneracy test.
            candidate = min(range(4), key=lambda i: np.ptp(np.delete(vals, i)))
            ps = vals[candidate]
            q_reconstructed = .25-ps
            actual = float(np.vdot(psi, q@psi).real)
            errs.append(abs(actual-q_reconstructed))
            cuts.append({"sites":list(s), "weights":vals.tolist(), "rank":int(np.sum(vals>1e-11)),
                         "entropy_bits":h2(vals), "Q_spin":actual,
                         "Q_from_probability_spectrum":float(q_reconstructed)})
        assert all(x["rank"] == 4 for x in cuts)
        rows.append({"p":p, "phi":phi, "all_singleton_quantum_F":2,
                     "generic_balanced_flattening_ranks":[4,4,4], "pair_cuts":cuts})
    check("singlet_all_singletons_maximally_mixed", max(single_errs))
    check("pair_probability_spectrum_recovers_Q", max(errs))
    p, phi = .43, .87
    psi = np.sqrt(1-p)*a+np.exp(1j*phi)*np.sqrt(p)*b
    conjugate = psi.conj()
    triple = (qops[(0,1)]@qops[(0,2)]-qops[(0,2)]@qops[(0,1)])/1j
    oriented = float(np.vdot(psi, triple@psi).real)
    oriented_conjugate = float(np.vdot(conjugate, triple@conjugate).real)
    all_cuts = [s for n in range(1,4) for s in it.combinations(range(4),n)]
    cut_error = max(np.max(abs(schmidt(psi,(2,)*4,s)-schmidt(conjugate,(2,)*4,s))) for s in all_cuts)
    check("conjugate_singlets_all_cut_spectra_equal", cut_error)
    check("conjugate_singlets_opposite_oriented_volume", oriented+oriented_conjugate)
    assert abs(oriented) > .1
    return {"basis":"a=s12*s34; b=(t+*t- -t0*t0 +t-*t+)/sqrt(3)",
            "samples":rows, "maximum_Q_reconstruction_error":float(max(errs)),
            "orientation_control":{"p":p,"phi":phi,"all_cut_spectra_error":float(cut_error),
                "T_expectation":oriented,"T_expectation_conjugate":oriented_conjugate},
            "full_Strassen_profile":"not computed and not asserted constant",
            "geometry_scope":"Quantum Gram observables; no semiclassical tetrahedron claim for spin 1/2"}


def feasibility_and_gluing():
    # Explicit laminar direct-sum defect from differently placed Bell resources.
    u = np.zeros((2,2,1),complex); u[0,0,0] = u[1,1,0] = 1
    v = np.zeros((2,1,2),complex); v[0,0,0] = v[1,0,1] = 1
    ds = np.zeros((4,3,3),complex); ds[:2,:2,:1] = u; ds[2:,2:,1:] = v
    ranks = [int(np.linalg.matrix_rank(ds.transpose(i,*[j for j in range(3) if j != i]).reshape(ds.shape[i],-1))) for i in [1,2]]
    check("direct_sum_rank_1", ranks[0]-3); check("direct_sum_rank_2",ranks[1]-3)
    crossing_four_point = 2-4*.5**2
    check("crossing_empty_fiber_certificate", crossing_four_point-1)
    # The shared face has equal area but unequal intrinsic metrics.
    edge_equil = np.full(3, np.sqrt(4/np.sqrt(3)))
    edge_right = np.array([np.sqrt(2),np.sqrt(2),2.])
    faces = []
    for name, edges in [("equilateral",edge_equil),("right_isosceles",edge_right)]:
        perimeter = edges.sum()
        semiperimeter = perimeter/2
        area = np.sqrt(semiperimeter*np.prod(semiperimeter-edges))
        # Edges stored as 01,02,12; singleton weights from triangle inequalities.
        a,b,c = edges
        theta = np.array([a+b-c,a+c-b,b+c-a])/perimeter
        prices = np.array([theta[0]+theta[1],theta[0]+theta[2],theta[1]+theta[2]])
        check("triangle_price_"+name, np.max(abs(prices-edges/semiperimeter)))
        check("equal_area_"+name, area-1)
        faces.append({"name":name,"area":float(area), "edges":edges.tolist(),
                      "normalized_edge_prices":prices.tolist(),"theta":theta.tolist(),
                      "status":"geometry-supplied values; not measured from an area label"})
    laminar_cuts = [({0},.25),({2},.25),({3,4},.25),({4},.25)]
    hyperedges = [({0,1,2},2),({1,3,4},3)]
    cut_ranks = [np.prod([q if (s&c and s-c) else 1 for s,q in hyperedges]) for c,w in laminar_cuts]
    price = float(np.prod([r**w for r, (c,w) in zip(cut_ranks,laminar_cuts)]))
    return {"finite_feasibility":{"crossing_square_four_point_violation":crossing_four_point,
                "certificate":"necessary EG four-point theorem; no explicit polynomial conversion witness extracted",
                "laminar_hypergraph":{"cuts":[[sorted(c),w] for c,w in laminar_cuts],
                    "hyperedges":[[sorted(s),q] for s,q in hyperedges],"cut_ranks":[int(r) for r in cut_ranks],
                    "exact_upper_quantum_value":price,"certificate":"noncrossing upper spectral theorem plus flat cut marginals"}},
            "direct_sum":{"cut_ranks":ranks,"genuine_extension":2*np.sqrt(2),
                "rank_geometric_mean":3.,"log_defect":float(np.log(3/(2*np.sqrt(2))))},
            "area_matched_face_mismatch":faces,
            "price_discrepancy":float(np.linalg.norm(np.array(faces[0]["normalized_edge_prices"])-faces[1]["normalized_edge_prices"]))}


def main():
    data = {"projective":projective_checks(), "GHZ":ghz_and_multipartite(),
            "Choi":choi_checks(), "moments":moment_and_cut_checks(),
            "GIT_descent_counterexample":git_descent_counterexample(),
            "spin":spin_spectral_checks(), "feasibility":feasibility_and_gluing()}
    dump("spectral_results.json", data)
    dump("spectral_validation.json", {"seed":SEED,"hbar":1,"python":platform.python_version(),
         "numpy":np.__version__,"checks":CHECKS,"count":len(CHECKS),"all_passed":all(c["passed"] for c in CHECKS.values())})
    print(json.dumps({"checks":len(CHECKS),"all_passed":True,
        "crossing_purity_bracket":data["moments"]["crossing_purity_bracket"],
        "spin_probability_reconstruction_error":data["spin"]["maximum_Q_reconstruction_error"]}))


if __name__ == "__main__":
    main()
