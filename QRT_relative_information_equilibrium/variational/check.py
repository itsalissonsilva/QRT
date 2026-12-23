"""Finite quantum equilibrium tests. All logarithms are natural."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.special import xlogy


HERE = Path(__file__).resolve().parent


def marginal(state, dims, indices):
    other = tuple(i for i in range(len(dims)) if i not in indices)
    order = tuple(indices) + other
    perm = order + tuple(i + len(dims) for i in order)
    a = int(np.prod([dims[i] for i in indices]))
    b = int(np.prod([dims[i] for i in other]))
    blocks = state.reshape((*dims, *dims)).transpose(perm).reshape((a, b, a, b))
    return np.trace(blocks, axis1=1, axis2=3)


def entropy(state):
    p = np.linalg.eigvalsh(state)
    assert p.min() >= -1e-12
    return float(-np.sum(xlogy(np.maximum(p, 0), np.maximum(p, 0))))


def log_positive(state):
    p, v = np.linalg.eigh(state)
    assert p.min() > 0
    return (v * np.log(p)) @ v.conj().T


def relative(state, reference):
    return -entropy(state) - float(np.trace(state @ log_positive(reference)).real)


def projector(ket):
    return np.outer(ket, ket.conj())


def readout(state, dims):
    # M and C_A form X. C_B is Y. An optional independent exterior matter
    # spectator has exactly zero I(m:n) and cancels from all responses.
    m = marginal(state, dims, (0,))
    x = marginal(state, dims, (0, 1))
    y = marginal(state, dims, (2,))
    s_m, s_x, s_y, s_xy = map(entropy, (m, x, y, state))
    e = (s_x + s_y - s_xy) / 2
    loss = s_y + s_xy - s_x
    np.testing.assert_allclose(e, s_y - loss / 2, atol=1e-12)
    return dict(matter=s_m, outer=s_y, complete=s_xy, half_excess=e,
                loss=loss, functional=s_m + e)


def qutrit_exchange():
    dims = (3, 2, 3)
    dim = int(np.prod(dims))
    zero = np.zeros(dim, complex)
    generator = np.zeros((dim, dim), complex)
    for i in (1, 2):
        left = np.ravel_multi_index((i, i-1, 0), dims)
        right = np.ravel_multi_index((0, i-1, i), dims)
        zero[[left, right]] = .5
        for a in (0, 1):
            l = np.ravel_multi_index((i, a, 0), dims)
            r = np.ravel_multi_index((0, a, i), dims)
            generator[r, l], generator[l, r] = 1j, -1j
    h = np.diag([0., 1., 1.])
    h0 = np.kron(h, np.eye(6)) + np.kron(np.eye(6), h)
    np.testing.assert_allclose(generator @ h0, h0 @ generator)
    np.testing.assert_allclose(h0 @ zero, zero)
    sigma = projector(zero)
    initial = readout(sigma, dims)
    gibbs = expm(-np.log(2) * h)
    gibbs /= gibbs.trace()
    for axis in (0, 2):
        np.testing.assert_allclose(marginal(sigma, dims, (axis,)), gibbs)
    rows = []
    for angle in (-.3, -.1, -.02, 0., .02, .1, .3):
        ket = expm(-1j * angle * generator) @ zero
        state = projector(ket)
        np.testing.assert_allclose(h0 @ ket, ket, atol=1e-13)
        row = readout(state, dims)
        m, y = (marginal(state, dims, (i,)) for i in (0, 2))
        relsum = relative(m, gibbs) + relative(y, gibbs)
        row.update(angle=angle, matter_energy=float(np.trace(h @ m).real),
                   outer_energy=float(np.trace(h @ y).real),
                   delta_functional=row['functional']-initial['functional'],
                   relative_entropy_sum=relsum)
        np.testing.assert_allclose(row['delta_functional'], -relsum, atol=2e-12)
        rows.append(row)
    def at(t):
        return readout(projector(expm(-1j*t*generator) @ zero), dims)
    step = 1.e-5
    pos, neg = at(step), at(-step)
    deriv = {k: (pos[k]-neg[k]) / (2*step) for k in ('matter','half_excess','functional')}
    np.testing.assert_allclose(list(deriv.values()), [-np.log(2),np.log(2),0.], atol=2e-8)
    return dict(dimensions=dims, excited_level_degeneracy=2, gap=1., beta=np.log(2),
                differences=deriv, samples=rows)


def dimer_gibbs():
    dims = (2, 2, 2)
    beta = 2.
    singlet = np.array([0, 1, -1, 0]) / np.sqrt(2)
    ps = projector(singlet)
    pt = np.eye(4) - ps
    nh = np.diag([0., 1.])
    h0 = np.kron(nh, np.eye(4)) + np.kron(np.eye(2), pt)
    sigma = expm(-beta*h0)
    sigma /= sigma.trace()
    tangent = np.kron(nh, ps) - np.kron(np.eye(2)-nh, pt/3)
    np.testing.assert_allclose(tangent @ h0, tangent, atol=2e-14)
    np.testing.assert_allclose(h0 @ tangent, tangent, atol=2e-14)
    np.testing.assert_allclose(np.trace(tangent), 0., atol=2e-14)
    geom = marginal(sigma, dims, (1,2))
    neg_eigen = np.linalg.eigvalsh(geom.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))[0]
    assert neg_eigen < 0
    rows = []
    for t in (-.01, -.001, 0., .001, .01):
        state = sigma + t * tangent
        assert np.linalg.eigvalsh(state).min() > 0
        row = readout(state, dims)
        row.update(t=t, total_energy=float(np.trace(h0 @ state)),
                   matter_energy=float(np.trace(marginal(state,dims,(0,)) @ nh)))
        rows.append(row)
    step = 1.e-6
    pos, neg = (readout(sigma + t*tangent, dims) for t in (step, -step))
    slopes = {k:(pos[k]-neg[k])/(2*step) for k in pos}
    expected = dict(matter=2., half_excess=1., functional=3., complete=0., outer=0., loss=-2.)
    for k,value in expected.items():
        np.testing.assert_allclose(slopes[k], value, atol=2.e-8)
    return dict(dimensions=dims,beta=beta,gap=1.,singlet_population=float(np.trace(geom @ ps)),
                dimer_partial_transpose_minimum=float(neg_eigen),
                global_minimum_eigenvalue=float(np.linalg.eigvalsh(sigma).min()),
                differences=slopes,samples=rows)


def reference_losses():
    # Two genuinely quantum sidelabs with full-rank, noncommuting references.
    rng = np.random.default_rng(20261202)
    dims = (2, 2, 2, 2)   # C_A, m, C_B, n
    def random_state():
        a = rng.normal(size=(16,16)) + 1j * rng.normal(size=(16,16))
        r = a @ a.conj().T + 2 * np.eye(16)
        return r/r.trace()
    sigma, rho = random_state(), random_state()
    sides = ((0,1), (2,3), (0,1,2,3), (1,), (3,), (1,3))
    sig = [marginal(sigma,dims,s) for s in sides]
    rr = [marginal(rho,dims,s) for s in sides]
    first = [-float(np.trace((r-s) @ log_positive(s)).real) for r,s in zip(rr,sig)]
    ds = [entropy(r)-entropy(s) for r,s in zip(rr,sig)]
    rel = [relative(r,s) for r,s in zip(rr,sig)]
    lx,ly,lxy = (rel[i]-rel[i+3] for i in range(3))
    def functional_from(values):
        x,y,xy,m,n,mn = values
        return m + (x+y-xy-m-n+mn)/2
    exact = -rel[3] + (lxy-lx-ly)/2
    actual = functional_from(ds)-functional_from(first)
    np.testing.assert_allclose(actual, exact, atol=1.e-12)
    assert min(lx,ly,lxy) > 0
    # Petz equality for a reversible local embedding followed by a partial trace:
    # attach independent full-rank flags to both sides of entangled matter.
    f0 = np.diag([.3,.7])
    f1 = np.array([[.55,.15j],[-.15j,.45]])
    bell = np.array([1,0,0,1])/np.sqrt(2)
    matter = .42*projector(bell) + .58*np.eye(4)/4
    lifted = np.kron(np.kron(f0,f1),matter).reshape((2,)*8)
    perm = (0,2,1,3,4,6,5,7)
    lifted = lifted.transpose(perm).reshape(16,16)
    sv = [entropy(marginal(lifted,dims,s)) for s in sides]
    excess = (sv[0]+sv[1]-sv[2]-sv[3]-sv[4]+sv[5])/2
    assert abs(excess)<1.e-13
    return dict(local_losses=[lx,ly],joint_loss=lxy,matter_relative=rel[3],
                delta_functional=functional_from(ds),linear_term=functional_from(first),
                measured_remainder=actual,identity_remainder=exact,
                sufficient_channel_half_excess=excess)


if __name__ == '__main__':
    results = dict(pure_exchange=qutrit_exchange(), thermal_dimer=dimer_gibbs(),
                   relative_entropy_identity=reference_losses())
    (HERE / 'results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n',
                                       encoding='utf-8')
    print('Pure-shell derivatives:', results['pure_exchange']['differences'])
    print('Gibbs dimer derivatives:',results['thermal_dimer']['differences'])
    print('Reference-loss identity:',results['relative_entropy_identity'])
