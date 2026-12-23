"""Bounded interface-selection study (WP7B, problem B4).

Question: can the tensor-product interface (a family of qubit factors) be selected
from dynamical data alone?

Selector S_F (declared before validation): minimise the sparsity score
    C_F(V) = sum_{U in F} sum_{i != j} sqrt(chi_{j<-i}(V U V^dag) + s^2)
over V in U(d) by Riemannian gradient descent from Haar-random starts.
Validation uses data not used by the selector:
  * held-out dynamics U3 of the same physical family (same interfaces, new gates);
  * held-out time U1^2;
  * robustness: re-selection after a perturbation of the training dynamics;
  * representation covariance: all training data are hidden by a global conjugation G.
Controls: spectrum-matched scrambled unitary (same eigenvalues, Haar eigenvectors)
and a Haar unitary.  Gauge demonstration: W = f(U1) commutes with U1 and maps the
true interfaces to interfaces indistinguishable given U1 alone.
"""
from common7 import *
from influence import chi_matrix

N = 4
D = 2 ** N
S = 0.02


def embed2(g, i, n=N):
    """Two-qubit gate on adjacent qubits (i, i+1)."""
    return kron(*([I2] * i + [g] + [I2] * (n - i - 2)))


def brickwork(rng, n=N):
    """One brickwork step on an open chain: gates on (0,1),(2,3),... then (1,2),(3,4),..."""
    la = np.eye(2 ** n, dtype=complex)
    for i in range(0, n - 1, 2):
        la = embed2(haar(4, rng), i, n) @ la
    lb = np.eye(2 ** n, dtype=complex)
    for i in range(1, n - 1, 2):
        lb = embed2(haar(4, rng), i, n) @ lb
    return lb @ la


def embed_identity_at(t, i, n=N):
    """I_i (x) t, with t acting on the remaining n-1 qubits in their original order."""
    d = 2 ** n
    tt = t.reshape([2] * (2 * (n - 1)))
    full = np.multiply.outer(np.eye(2), tt)          # axes: a, b, out_1..out_{n-1}, in_1..in_{n-1}
    rest_out = list(range(2, n + 1))
    rest_in = list(range(n + 1, 2 * n))
    out_axes = rest_out[:i] + [0] + rest_out[i:]
    in_axes = rest_in[:i] + [1] + rest_in[i:]
    return full.transpose(out_axes + in_axes).reshape(d, d)


def score_and_grad(v, family, n=N, s=S):
    """Score C_F(V) and Hermitian K such that dC/de along V -> exp(i e A) V equals -Tr(A K)."""
    d = 2 ** n
    total = 0.0
    G = np.zeros((d, d), complex)
    for u in family:
        ut = v @ u @ v.conj().T
        Ps = [[local(p, j, n) for p in PAULIS] for j in range(n)]
        Ms = [[ut.conj().T @ P @ ut for P in Ps[j]] for j in range(n)]
        for j in range(n):
            for i in range(n):
                if i == j:
                    continue
                Ts = [ptrace_site(M, i, n) for M in Ms[j]]
                chi = max(1 - sum(np.linalg.norm(t) ** 2 for t in Ts) / (6 * d), 0.0)
                w = np.sqrt(chi + s * s)
                total += w
                wp = 0.5 / w
                for P, M, t in zip(Ps[j], Ms[j], Ts):
                    Nm = embed_identity_at(t, i, n)
                    GT = ut @ Nm @ ut.conj().T @ P - Nm @ M
                    G += wp * (-4.0 / (6 * d)) * GT
    K = (G - G.conj().T) / (2j)
    return float(total), K


def optimise(family, v0, iters=300, eta0=0.5, tol=1e-10):
    v = v0.copy()
    f, K = score_and_grad(v, family)
    eta = eta0
    hist = [f]
    for _ in range(iters):
        gn = float(np.linalg.norm(K) ** 2)
        if gn < tol:
            break
        while True:
            vn = expm(1j * eta * K) @ v
            fn, Kn = score_and_grad(vn, family)
            if fn <= f - 1e-4 * eta * gn or eta < 1e-9:
                break
            eta *= 0.5
        v, f, K = vn, fn, Kn
        eta = min(eta * 2.0, 4.0)
        hist.append(f)
    return v, f, hist


def zero_pairs(chi, thr=1e-6):
    n = chi.shape[0]
    return int(sum(1 for j in range(n) for i in range(n) if i != j and chi[j, i] < thr))


def pair_score(c):
    n = c.shape[0]
    return float(sum(np.sqrt(c[j, i] + S * S) for j in range(n) for i in range(n) if i != j))


def evaluate(v, mats):
    out = {}
    for name, u in mats.items():
        c = chi_matrix(v @ u @ v.conj().T, N)
        out[name] = dict(total_chi=float(c.sum()), zero_pairs=zero_pairs(c), score=pair_score(c))
    return out


def site_projector(v, k):
    ops = [v.conj().T @ local(p, k, N) @ v for p in PAULIS]
    B = np.column_stack([o.reshape(-1) for o in ops]) / np.sqrt(D)
    return B @ B.conj().T


def interface_distance(v1, v2):
    """Max over sites of the distance between local traceless operator spaces (up to relabelling)."""
    return float(max(min(op_norm(site_projector(v1, k) - site_projector(v2, kk)) for kk in range(N))
                     for k in range(N)))


def herm(rng, d=D):
    h = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return (h + h.conj().T) / 2


def run(restarts=4, iters=500, seed=7101):
    rng = np.random.default_rng(seed)
    Us = [brickwork(rng) for _ in range(5)]          # U1..U4 training pool, U5 held out
    Gh = haar(D, rng)
    hidden = lambda u: Gh @ u @ Gh.conj().T
    true_v = Gh.conj().T
    heldout = {"heldout_dynamics_U5": hidden(Us[4]), "heldout_time_U1sq": hidden(Us[0] @ Us[0])}
    res = {"parameters": dict(n_qubits=N, smoothing_s=S, restarts=restarts, iters=iters, seed=seed,
                              layout="open chain, one brickwork step: Haar gates on (0,1),(2,3), then (1,2)",
                              zero_threshold=1e-6, score="sum_U sum_{i!=j} sqrt(chi_ji + s^2)")}
    res["true_interfaces"] = evaluate(true_v, {**{f"U{k+1}": hidden(u) for k, u in enumerate(Us)}, **heldout})

    # Gauge demonstration: W = f(U1) commutes with U1.
    evals, vecs = np.linalg.eig(Us[0])
    W = vecs @ np.diag(np.exp(1j * rng.uniform(0, 2 * np.pi, size=D))) @ np.linalg.inv(vecs)
    vg = W.conj().T
    gauge = evaluate(vg, {"U1": Us[0], "U2": Us[1], "heldout_dynamics_U5": Us[4]})
    gauge["commutator_norm_W_U1"] = op_norm(W @ Us[0] - Us[0] @ W)
    gauge["chi_matrix_difference_U1"] = float(abs(chi_matrix(vg @ Us[0] @ vg.conj().T, N) - chi_matrix(Us[0], N)).max())
    psi0 = np.zeros(D, complex); psi0[0] = 1
    def marginals(v):
        st = v.conj().T @ psi0
        r = Us[0] @ np.outer(st, st.conj()) @ Us[0].conj().T
        return [ptrace(v @ r @ v.conj().T, [2] * N, [k]) for k in range(N)]
    gauge["product_preparation_marginal_difference"] = float(
        max(0.5 * trace_norm(a - b) for a, b in zip(marginals(np.eye(D)), marginals(vg))))
    gauge["interface_distance_to_true"] = interface_distance(np.eye(D), vg)
    res["gauge_commutant_of_U1"] = gauge

    near_truth = {}
    for m in (1, 2, 3, 4):
        fam = [hidden(u) for u in Us[:m]]
        true_score = float(sum(pair_score(chi_matrix(u, N)) for u in Us[:m]))
        v0 = expm(0.05j * herm(rng)) @ true_v
        vn, fn, hn = optimise(fam, v0, iters=iters)
        near_truth[m] = vn
        runs = []
        for _ in range(restarts):
            v, f, hist = optimise(fam, haar(D, rng), iters=iters)
            runs.append(dict(final_score=f, iterations=len(hist) - 1,
                             interface_distance_to_true=interface_distance(v, true_v),
                             heldout=evaluate(v, heldout)))
        res[f"family_m{m}"] = dict(
            true_score=true_score,
            near_truth_start=dict(final_score=fn, iterations=len(hn) - 1,
                                  interface_distance_to_true=interface_distance(vn, true_v),
                                  heldout=evaluate(vn, heldout)),
            random_starts=runs,
            best_random_score=min(r["final_score"] for r in runs),
            physical_interfaces_beat_all_found_minima=bool(fn < min(r["final_score"] for r in runs)))

    # Nonlocal controls
    ev1 = np.linalg.eigvals(Us[0])
    scr = haar(D, rng)
    controls = {"m1_spectrum_matched": [hidden(scr @ np.diag(ev1) @ scr.conj().T)],
                "m1_haar": [haar(D, rng)],
                "m3_haar_family": [haar(D, rng) for _ in range(3)]}
    for cname, fam in controls.items():
        runs = []
        for _ in range(restarts):
            v, f, hist = optimise(fam, haar(D, rng), iters=iters)
            runs.append(dict(final_score=f, iterations=len(hist) - 1))
        res[f"control_{cname}"] = dict(random_starts=runs, best_random_score=min(r["final_score"] for r in runs))

    # Robustness: perturb the m=3 training family; re-optimise from the near-truth solution.
    eps = 1e-3
    fam_p = [expm(-1j * eps * herm(rng)) @ hidden(u) for u in Us[:3]]
    vp, fp, _ = optimise(fam_p, near_truth[3], iters=iters)
    res["robustness_m3"] = dict(eps=eps, perturbed_score=fp,
                                interface_shift=interface_distance(vp, near_truth[3]),
                                heldout=evaluate(vp, heldout))

    # Representation covariance: same protocol on un-hidden data from the corresponding start.
    fam_plain = list(Us[:3])
    vc, fc, _ = optimise(fam_plain, near_truth[3] @ Gh, iters=5)
    res["covariance_m3"] = dict(score_hidden=res["family_m3"]["near_truth_start"]["final_score"],
                                score_unhidden_same_start=fc,
                                heldout_chi_difference=float(abs(
                                    chi_matrix(vc @ Us[4] @ vc.conj().T, N)
                                    - chi_matrix(near_truth[3] @ hidden(Us[4]) @ near_truth[3].conj().T, N)).max()))
    return res


if __name__ == "__main__":
    save("interface_selection", run())
