"""WP12 finite constrained geometry + matter, and labelled continuum calibrations.

Run from any directory: python -X utf8 path/to/modular_matter.py
No previous work-package output is modified. Natural logs, hbar=1 in finite model.
The chain calibration is a separate supplied 1+1-dimensional matter limit.
"""
from pathlib import Path
import json
import importlib.util
import numpy as np
from scipy.linalg import expm, block_diag
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)


def kron(*args):
    out = np.array([[1]], dtype=complex)
    for a in args:
        out = np.kron(out, a)
    return out


def trace_keep(rho, dims, keep):
    """Declared tensor-product extension only; not a physical factorization claim."""
    keep = list(keep)
    drop = [i for i in range(len(dims)) if i not in keep]
    dkeep = int(np.prod([dims[i] for i in keep]))
    ddrop = int(np.prod([dims[i] for i in drop]))
    axes = keep + drop + [i + len(dims) for i in keep + drop]
    r = rho.reshape(dims + dims).transpose(axes).reshape(dkeep, ddrop, dkeep, ddrop)
    return np.einsum('abcb->ac', r)


def matrix_log(rho):
    p, u = np.linalg.eigh((rho + rho.conj().T) / 2)
    if p.min() <= 0:
        raise ValueError('Reference must be faithful; no eigenvalue clipping allowed.')
    return (u * np.log(p)) @ u.conj().T


def entropy(rho):
    return float(-np.trace(rho @ matrix_log(rho)).real)


def bkm(rho, tangent):
    p, u = np.linalg.eigh(rho)
    a = u.conj().T @ tangent @ u
    answer = 0.0
    for i in range(len(p)):
        for j in range(len(p)):
            f = 1 / p[i] if abs(p[i] - p[j]) < 1e-12 else (np.log(p[i]) - np.log(p[j])) / (p[i] - p[j])
            answer += abs(a[i, j])**2 * f
    return float(answer)


def geometry():
    e0, e1 = np.eye(2)
    singlet = (np.kron(e0, e1) - np.kron(e1, e0)) / np.sqrt(2)
    triplet = [(np.kron(e0, e1) + np.kron(e1, e0)) / np.sqrt(2), np.kron(e0, e0), np.kron(e1, e1)]
    s0 = np.kron(singlet, singlet)
    s1 = (np.kron(triplet[1], triplet[2]) + np.kron(triplet[2], triplet[1]) - np.kron(triplet[0], triplet[0])) / np.sqrt(3)
    embedding = np.column_stack([s0, s1])
    angular = [[kron(*[p / 2 if k == i else I2 for k in range(4)]) for p in (X, Y, Z)] for i in range(4)]
    q12 = sum(angular[0][a] @ angular[1][a] for a in range(3))
    q13 = sum(angular[0][a] @ angular[2][a] for a in range(3))
    q12 = embedding.conj().T @ q12 @ embedding
    q13 = embedding.conj().T @ q13 @ embedding
    triple = (q12 @ q13 - q13 @ q12) / 1j
    w, u = np.linalg.eigh(triple)
    volume = (u * np.sqrt((2 / 9) * abs(w))) @ u.conj().T
    return embedding, q12, q13, triple, volume


def reduced_algebra(rho):
    """faces (1,2) and matter a: direct-sum M2 blocks with centre j12=0,1.

    In the recoupling basis j labels the logical geometry qubit. Tracing spin34
    kills j coherences; the magnetic multiplicity is omitted for algebraic entropy.
    """
    ga = trace_keep(rho, [2, 2, 2], [0, 1])
    return block_diag(ga[:2, :2], ga[2:, 2:])


def finite_common_model():
    emb, q12, q13, triple, vol = geometry()
    h = (kron(q12 + .37 * q13, I2, I2) + .4 * kron(I2, Z, I2)
         + .3 * kron(I2, I2, Z) + .2 * kron(I2, X, X)
         + .31 * kron(q13, X, I2) + .27 * kron(q12, I2, Z))
    beta = .9
    rho = expm(-beta * h)
    rho /= np.trace(rho)
    pr, ur = np.linalg.eigh(rho)
    # Columns label an inaccessible eight-level reference. This purifies rho.
    psi_matrix = ur * np.sqrt(pr)
    purification_error = float(np.linalg.norm(psi_matrix @ psi_matrix.conj().T-rho))
    # A gauge-preserving quench, independently specified; not fitted to entropy.
    drive = kron(q13, Y, X) + .17 * kron(I2, Y, Z)
    drho = -1j * (drive @ rho - rho @ drive)
    sigma = reduced_algebra(rho)
    tangent = reduced_algebra(drho)
    kref = -matrix_log(sigma)
    derivative = float(np.trace(tangent @ kref).real)
    metric = bkm(sigma, tangent)
    full_emb = kron(emb, I2, I2)
    ext = trace_keep(full_emb @ rho @ full_emb.conj().T, [2] * 6, [0, 1, 4])
    p0 = float(np.trace(sigma[:2, :2]).real)
    p1 = 1 - p0
    rows = []
    for t in (.04, .02, .01, .005, .0025):
        evolved = expm(-1j * t * drive) @ rho @ expm(1j * t * drive)
        r = reduced_algebra(evolved)
        ds = entropy(r) - entropy(sigma)
        dk = float(np.trace((r - sigma) @ kref).real)
        relative = float(np.trace(r @ (matrix_log(r) - matrix_log(sigma))).real)
        rows.append(dict(t=t, delta_entropy=ds, delta_modular=dk,
                         relative_entropy=relative, first_law_slope=ds / t,
                         two_relative_over_t2=2 * relative / t**2,
                         exact_identity_error=abs(relative - (dk - ds)),
                         volume_change=float(np.trace((evolved-rho) @ kron(vol,I2,I2)).real)))
    fd = 1e-5
    plus = reduced_algebra(expm(-1j * fd * drive) @ rho @ expm(1j * fd * drive))
    minus = reduced_algebra(expm(1j * fd * drive) @ rho @ expm(-1j * fd * drive))
    fd_slope = (entropy(plus) - entropy(minus)) / (2 * fd)
    matter_sigma = trace_keep(rho, [2, 2, 2], [1])
    matter_drho = trace_keep(drho, [2, 2, 2], [1])
    matter_slope = -float(np.trace(matter_drho @ matrix_log(matter_sigma)).real)
    # A genuine equilibrium mechanism: a reset semigroup at a supplied target.
    # It is primitive detailed-balance thermalization, not derived gravitational EE.
    tau = expm(-.7 * (.4 * Z + .25 * X))
    tau /= np.trace(tau)
    init = np.diag([.85, .15]).astype(complex)
    reset = []
    for t in (0., .5, 1., 2., 4., 8.):
        r = np.exp(-t) * init + (1 - np.exp(-t)) * tau
        reset.append(dict(t=t, distance_to_target=float(np.linalg.norm(r-tau)),
                          relative_entropy=float(np.trace(r @ (matrix_log(r)-matrix_log(tau))).real)))
    return dict(scope='Finite constrained tetrahedron + two matter qubits; no spatial CFT ball is derived.',
                beta=beta, physical_dimension=8, regional_algebra='M2 direct-sum M2; centre C direct-sum C',
                purification_reference_dimension=8,purification_marginal_error=purification_error,
                reference_min_eigenvalue=float(np.linalg.eigvalsh(sigma).min()),
                Q12=q12.real.tolist(), Q13=q13.real.tolist(),
                triple_eigenvalues=np.linalg.eigvalsh(triple).tolist(),
                volume_eigenvalues=np.linalg.eigvalsh(vol).tolist(),
                face_area_each=np.sqrt(3)/2, total_face_area=2*np.sqrt(3),
                centre_weights=[p0,p1], algebraic_entropy=entropy(sigma),
                extended_entropy=entropy(ext), edge_entropy=p1*np.log(3),
                extended_algebraic_identity_error=abs(entropy(ext)-entropy(sigma)-p1*np.log(3)),
                entropy_derivative=derivative, finite_difference_derivative=fd_slope,
                matter_only_entropy_derivative=matter_slope, BKM_tangent_norm_squared=metric,
                quench=rows, supplied_reset_equilibration=reset)


def modular_berry_control():
    """Berry holonomy of a nondegenerate modular eigenline at fixed state spectrum.

    This is state-family modular eigenspace transport, NOT an independently
    reconstructed regional modular connection or gravitational curvature.
    """
    theta=.8
    rows=[]
    target=-np.pi*(1-np.cos(theta))
    for n in (32,128,512,2048):
        phases=2*np.pi*np.arange(n+1)/n
        vectors=np.array([np.cos(theta/2)*np.ones(n+1),np.sin(theta/2)*np.exp(1j*phases)]).T
        angles=np.angle(np.einsum('ij,ij->i',vectors[:-1].conj(),vectors[1:]))
        holonomy=-float(angles.sum())
        rows.append(dict(segments=n,holonomy=holonomy,target=target,error=abs(holonomy-target)))
    return dict(scope='Fixed spin geometry; rotating matter state eigenbasis; eigenvalues (0.75,0.25).',
                entropy=-.75*np.log(.75)-.25*np.log(.25),theta=theta,rows=rows)


def chain_calibration():
    """Infinite critical hopping chain, a declared 1+1 matter calibration.

    H=-sum(c_i^dag c_{i+1}+h.c.), hbar=a=1, vF=2 from its dispersion.
    Ground C is constructed first; exact K is then log[(1-C)/C].
    The parabolic local candidate is a held-out continuum prediction, never fitted.
    High precision avoids the artificial clipping used in some older benchmarks.
    """
    rows = []
    for n in (8, 16, 24, 32, 48):
        with mp.workdps(90):
            c = mp.matrix(n)
            for i in range(n):
                for j in range(n):
                    c[i,j] = mp.mpf('0.5') if i == j else mp.sin(mp.pi*(i-j)/2)/(mp.pi*(i-j))
            ev, u = mp.eigsy(c)
            if min(ev) <= 0 or max(ev) >= 1:
                raise ArithmeticError('Increase precision; no clipping is permitted.')
            logev = [mp.log((1-p)/p) for p in ev]
            h = u * mp.diag(logev) * u.T
            # The bond midpoint lies x=i+1 between sites x=i+1/2 and i+3/2.
            candidate = np.zeros((n,n))
            for i in range(n-1):
                x = i+1
                candidate[i,i+1] = candidate[i+1,i] = -np.pi*x*(n-x)/n
            hnp = np.array(h.tolist(),float)
            exact = np.sort(np.array([float(e) for e in logev]))
            pred = np.linalg.eigvalsh(candidate)
            low = abs(exact) < 3
            cn = np.array(c.tolist(),float)
            rows.append(dict(interval_sites=n, decimal_precision=90,
                             correlation_min_eigenvalue=str(min(ev)),
                             physical_velocity=2., fitted_parameters=0,
                             low_mode_count=int(low.sum()),
                             low_exact_energies=exact[low].tolist(),
                             low_predicted_energies=pred[low].tolist(),
                             low_mode_max_relative_error=float(np.max(abs(pred[low]-exact[low])/abs(exact[low]))),
                             full_matrix_relative_error=float(np.linalg.norm(hnp-candidate)/np.linalg.norm(hnp)),
                             relative_commutator_norm=float(np.linalg.norm(cn@candidate-candidate@cn)/np.linalg.norm(candidate)),
                             beyond_nearest_neighbor_weight=float(np.linalg.norm(hnp-np.diag(np.diag(hnp,1),1)-np.diag(np.diag(hnp,-1),-1))/np.linalg.norm(hnp))))
    return dict(scope='Supplied infinite half-filled 1D hopping chain, not a spin-derived 3D CFT.', rows=rows)


def induced_calibration():
    old = ROOT.parent / 'WP11_constrained_quantum_relational_gravity/code/common_measure_audit.py'
    spec = importlib.util.spec_from_file_location('wp11_readonly_audit', old)
    audit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    replica = audit.replica_audit()
    ward = audit.four_dimensional_audit()
    rows=[]
    for hbar in (.5,1.,2.):
        for xi in (0.,1/6,1/3):
            j=audit.J(6.25,.01)
            B=-(1/6-xi)*j/(32*np.pi**2)  # coefficient in dimensionless W=-log Z
            invG=-16*np.pi*hbar*B
            eta=(1-6*xi)*j/(48*np.pi)
            rows.append(dict(hbar=hbar,xi=xi,W_curvature_coefficient=B,
                             physical_inverse_G=invG,dimensionless_entropy_density=eta,
                             action_entropy_residual=abs(eta-invG/(4*hbar))))
    return dict(scope='WP11 supplied covariant operator/measure; re-evaluation writes only WP12 data.',
                replica=replica, four_dimensional=ward, hbar_restoration=rows)


def checks(finite, chain, induced):
    assert finite['extended_algebraic_identity_error'] < 1e-12
    assert finite['purification_marginal_error'] < 1e-12
    assert abs(finite['entropy_derivative']-finite['finite_difference_derivative']) < 1e-8
    assert abs(finite['entropy_derivative']) > 1e-5, 'The negative control must be nonstationary.'
    assert max(r['exact_identity_error'] for r in finite['quench']) < 1e-12
    assert max(abs(r['volume_change']) for r in finite['quench']) < 1e-12
    assert abs(finite['quench'][-1]['two_relative_over_t2']/finite['BKM_tangent_norm_squared']-1)<.03
    ds=[r['relative_entropy'] for r in finite['supplied_reset_equilibration']]
    assert all(a>b for a,b in zip(ds,ds[1:]))
    assert chain['rows'][-1]['low_mode_max_relative_error'] < chain['rows'][0]['low_mode_max_relative_error']
    assert all(r['relative_commutator_norm']<1e-12 for r in chain['rows'])
    assert max(abs(r['replica_with_counterterm']-r['action_with_counterterm']) for r in induced['replica']['rows']) < 1e-10
    assert max(r['maximum_mixed_Ward_residual'] for r in induced['four_dimensional']['rows']) < 1e-12
    return 12


def main():
    finite=finite_common_model()
    print('Finite model entropy derivative',finite['entropy_derivative'],flush=True)
    chain=chain_calibration()
    induced=induced_calibration()
    count=checks(finite,chain,induced)
    berry=modular_berry_control()
    assert berry['rows'][-1]['error'] < 1e-6
    count+=1
    data=ROOT/'data'
    data.mkdir(parents=True,exist_ok=True)
    for name,value in [('finite_matter',finite),('chain_calibration',chain),('induced_calibration',induced),('berry_control',berry)]:
        (data/f'modular_{name}.json').write_text(json.dumps(value,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(json.dumps({'checks_passed':count,'entropy_slope':finite['entropy_derivative'],
                      'chain_errors':[r['low_mode_max_relative_error'] for r in chain['rows']]}),flush=True)


if __name__=='__main__':
    main()
