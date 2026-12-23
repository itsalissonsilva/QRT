"""Finite tests for review note 04. The selector receives only rho and H."""

from math import prod
from pathlib import Path
import json
import numpy as np

TOL = 1e-8


def comm(a, b):
    return a @ b - b @ a


def star_basis(gens):
    """Orthonormal basis of the generated unital complex star algebra."""
    n = len(gens[0])
    basis = np.zeros((n*n,n*n),dtype=complex)
    basis[0] = np.eye(n).ravel() / np.sqrt(n)
    generators = [a / np.linalg.norm(a) for a in gens]
    size, index = 1, 0
    while index < size < n*n:
        word = basis[index].reshape(n,n)
        index += 1
        for a in generators:
            v = (word @ a).ravel()
            rows = basis[:size]
            for _ in range(2):
                coeff = np.einsum("ij,j->i", rows.conj(), v)
                v -= np.einsum("i,ij->j", coeff, rows)
            norm = np.linalg.norm(v)
            if norm > TOL:
                basis[size] = v / norm
                size += 1
            if size == n*n:
                break
    return basis[:size].reshape(-1,n,n)


def recover(rho, h):
    """Return positive log-state gaps, their algebras and the joint dimension."""
    n = len(h)
    if not np.allclose(h, h.conj().T) or not np.allclose(rho, rho.conj().T):
        raise ValueError("Hermitian inputs required")
    p, u = np.linalg.eigh(rho)
    if p.min() <= 0 or not np.isclose(p.sum(), 1):
        raise ValueError("A faithful density matrix is required")
    k = -np.log(p)
    de = k[:, None] - k[None, :]
    a = u.conj().T @ h @ u
    scale = np.linalg.norm(a - np.diag(np.diag(a)))
    scale = max(scale, 0.01 * np.linalg.norm(h))
    modes = {}
    for gap in sorted(de[de > TOL]):
        if modes and gap - max(modes) <= TOL:
            continue
        t = np.where(np.abs(de - gap) <= TOL, a, 0)
        if np.linalg.norm(t) > TOL * scale:
            op = u @ t @ u.conj().T / np.linalg.norm(t)
            modes[gap] = (op, op.conj().T)
    if not modes:
        return [], 1
    def linked(i, j):
        return any(np.linalg.norm(comm(x, y)) > TOL
                   for x in modes[i] for y in modes[j])
    remaining = set(modes)
    groups = []
    while remaining:
        part = [min(remaining)]
        remaining.remove(part[0])
        for i in part:
            for j in sorted(remaining):
                if linked(i, j):
                    part.append(j)
                    remaining.remove(j)
        groups.append((sorted(part), star_basis([x for j in part for x in modes[j]])))
    joint = star_basis([x for pair in modes.values() for x in pair])
    return groups, len(joint)


def space_error(a, b):
    """Largest norm of a basis element outside the comparison space."""
    f = a.reshape(len(a), -1)
    g = b.reshape(len(b), -1)
    return float(np.linalg.norm(f - (f @ g.conj().T) @ g, axis=1).max())


def state(k):
    vals, u = np.linalg.eigh(k)
    p = np.exp(-vals)
    return (u * (p / p.sum())) @ u.conj().T


def embed(a, j, dims):
    out = np.array([[1.]])
    for i, d in enumerate(dims):
        out = np.kron(out, a if i == j else np.eye(d))
    return out


def planted(dims, subset):
    generators = []
    for i in subset:
        d = dims[i]
        for j in range(d):
            for k in range(d):
                e = np.zeros((d, d))
                e[j, k] = 1
                generators.append(embed(e, i, dims))
    return star_basis(generators)


def random_unitary(rng, n):
    a = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    return np.linalg.qr(a)[0]


def run():
    rng = np.random.default_rng(2304)
    dims = (2,2,2)
    x = [embed(np.array([[0.,1.],[1.,0.]]), j, dims) for j in range(3)]
    z = [embed(np.diag([1.,-1.]), j, dims) for j in range(3)]
    k = sum(w*(np.eye(8)-zi)/2 for w,zi in zip([.1,.3,.9],z))
    h = x[0] + .8*x[1] + 1.2*x[2] + .4*z[0]@z[1] + .6*z[1]@z[2]
    rho = state(k)
    cases = {}
    def test(name, density, ham, expected, sizes=dims):
        n = prod(sizes)
        baseline, joint = recover(density, ham)
        if expected is not None:
            assert joint == n*n and len(baseline) == len(expected)
            for (_,alg), subset in zip(baseline, expected):
                actual = planted(sizes, subset)
                assert len(alg) == len(actual) and space_error(alg,actual)<1e-7
        else:
            assert joint < n*n
        err = 0.
        for _ in range(5):
            u = random_unitary(rng, n)
            rot = lambda a: u @ a @ u.conj().T
            groups, dim = recover(rot(density), rot(ham))
            assert dim == joint and len(groups) == len(baseline)
            for (gs,a),(gs2,b) in zip(baseline, groups):
                assert np.allclose(gs,gs2) and len(a)==len(b), (name,gs,gs2,len(a),len(b))
                err = max(err, space_error(rot(a), b))
        assert err < 1e-7
        cases[name] = dict(gaps=[[round(float(g),9) for g in gaps] for gaps,_ in baseline],
                           joint_dimension=joint, algebra_dimensions=[len(a) for _,a in baseline],
                           factors=[int(round(np.sqrt(len(a)))) for _,a in baseline] if joint==n*n else None,
                           max_basis_residual=err)
        return baseline

    full = [(0,1,2)]
    base = test("interacting",rho,h,[(0,),(1,),(2,)])
    test("stationary",state(h*.2),h,None)
    test("equal_gaps",state(.1*sum(z)),sum(x),None)
    test("weak_extra_transition",rho,h+1e-5*x[0]@x[1],[(0,1),(2,)])
    test("weak_state_correlation",state(k+1e-5*z[0]@z[1]),h,[(0,1),(2,)])
    random = rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
    test("dense_perturbation",rho,h+1e-5*(random+random.conj().T),full)
    sizes = (2,3)
    k6 = embed(np.diag([0.,.1]),0,sizes)+embed(np.diag([0.,.3,.8]),1,sizes)
    h6 = embed(np.array([[0.,1.],[1.,0.]]),0,sizes)+embed(np.array([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]]),1,sizes)
    test("unequal_dimensions",state(k6),h6,[(0,),(1,)],sizes)
    # A single globally evolving reference state transports the entire answer.
    e, v = np.linalg.eigh(h)
    u = (v*np.exp(-.7j*e))@v.conj().T
    later, _ = recover(u@rho@u.conj().T,h)
    residuals = [space_error(b,u@a@u.conj().T) for (_,a),(_,b) in zip(base,later)]
    assert max(residuals)<1e-7
    drift = [min(space_error(a,b) for _,b in later) for _,a in base]
    assert min(drift)>.01
    result = dict(seed=2304, global_rotations_per_case=5, tolerance=TOL,
                  cases=cases, time=.7, transport_residual=max(residuals),
                  residual_to_nearest_initial_space=[float(min(space_error(b,a) for _,a in base)) for _,b in later])
    print(json.dumps(result,indent=2))
    return result


if __name__ == "__main__":
    data = run()
    Path(__file__).with_name("results.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf8")
