"""Test face entropy and communication cost in one octahedral network."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import null_space, schur

# Vertices 0,1 are opposite, as are 2,3 and 4,5. Follow an Euler circuit.
walk = [0, 2, 1, 3, 0, 4, 2, 5, 3, 4, 1, 5, 0]
edges = list(zip(walk, walk[1:]))
faces = list(product((0, 1), (2, 3), (4, 5)))
B = np.array([[float(set(e) <= set(f)) for e in edges] for f in faces])
assert len({frozenset(e) for e in edges}) == 12 and (B.sum(1) == 3).all()
Z = null_space(np.ones((1, 12)))
q = 0.25
lam = np.log((1-q)/q)
ref = np.array([(1-q)**2, q*(1-q), q*(1-q), q*q])
# Population changes in order 00,10,01,11 for unit changes of K, D, Q.
basis = np.array([[-1., 0., 1.], [.5, .5, -1.], [.5, -.5, -1.], [0., 0., 1.]])
alpha, beta = 0.23, 0.49


def meter(phi):
    phases = np.array([-alpha-beta, alpha-beta, beta-alpha, alpha+beta])/2
    prob = np.cos(np.pi/4 + phi + phases)**2
    p = float(prob @ ref)
    minus_g, t, chi = prob @ basis
    return prob, p, -minus_g, t, chi


def readings(pop, prob):
    lengths = 1 / (pop @ prob)
    a, b, c = np.array([lengths[row > 0] for row in B]).T
    h = (a+b+c)/2
    areas = np.sqrt(h*(h-a)*(h-b)*(h-c))
    entropy = B @ (-np.sum(pop*np.log(pop), axis=1))
    return areas, entropy


def check_volume():
    xyz = np.vstack([v for d in np.eye(3) for v in (d, -d)])/np.sqrt(2)
    def geometry(x):
        lengths = np.array([np.linalg.norm(x[i]-x[j]) for i, j in edges])
        vol = sum(abs(np.linalg.det(x[list(f)])) for f in faces)/6
        return np.r_[lengths, vol]
    eps = 1.e-5
    jac = np.array([(geometry(xyz+eps*v)-geometry(xyz-eps*v))/(2*eps)
                    for v in np.eye(18).reshape(18, 6, 3)]).T
    assert np.linalg.matrix_rank(jac[:12]) == 12
    error = np.max(abs(jac[-1] - np.sqrt(2)/12*jac[:12].sum(0)))
    assert error < 1.e-9
    return float(error)


def response(phi, time):
    prob, p, g, t, chi = meter(phi)
    scale = 1/(2*np.sqrt(3)*p**3)
    eta = lam/(scale*g)
    decay = np.exp(-2*time)
    # Independently differentiate the two instruments along 33 balanced inputs.
    mixed = basis @ np.diag([1, decay, 1])
    trial = []
    eps = 2.e-6
    for row in mixed.T:
        for z in Z.T:
            dx = np.outer(z, row)
            hi = np.array(readings(ref+eps*dx, prob))
            lo = np.array(readings(ref-eps*dx, prob))
            trial.append((hi-lo)/(2*eps))
    area, ent = np.stack(trial, axis=-1)
    target = np.hstack([B@Z, np.zeros((8, 22))])
    expected = scale*np.hstack([g*B@Z, -t*decay*B@Z, -chi*B@Z])
    np.testing.assert_allclose(area, expected, atol=2.e-9, rtol=0)
    np.testing.assert_allclose(ent, lam*target, atol=2.e-9, rtol=0)
    rel = np.linalg.norm(eta*area-ent)/np.linalg.norm(ent)
    assert abs(rel - np.hypot(t*decay,chi)/g) < 1.e-8
    return dict(phi=phi, time="limit" if np.isinf(time) else time,
                probabilities=prob.tolist(), p=p, g=float(g), t=float(t),
                chi=float(chi), predicted_eta=float(eta),
                entropy_rank=int(np.linalg.matrix_rank(ent,tol=1.e-7)),
                area_rank=int(np.linalg.matrix_rank(area,tol=1.e-7)),
                stacked_rank=int(np.linalg.matrix_rank(np.vstack((ent, area)),tol=1.e-7)),
                relative_error=float(rel))


def haar(n, rng):
    w = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    u, r = np.linalg.qr(w)
    d = np.diag(r)
    return u*(d/abs(d))


def spectrum(u):
    tri, v = schur(u, output="complex")
    assert np.linalg.norm(np.triu(tri, 1)) < 1.e-9
    theta = np.sort(np.angle(np.diag(tri)))
    gap = np.diff(np.r_[theta, theta[0]+2*np.pi])
    assert gap.min() > 1.e-9
    ratio = gap/np.roll(gap,1)
    return float(np.mean(np.minimum(ratio,1/ratio))), v


def drive(seed):
    # One period on the whole device. A local gate is identity at K=0 or 2.
    rng = np.random.default_rng(seed)
    return [([haar(2, rng) for _ in edges], rng.uniform(.35, 1.15, 11))
            for _ in range(3)]


def floquet(n, layers):
    # First n edges singly occupied, others empty. Restrict the same period.
    rng = np.random.default_rng(3100+n)
    dim = 2**n
    d = 1.-2*((np.arange(dim)[:, None] >> np.arange(n)) & 1)
    u = np.eye(dim, dtype=complex)
    for gates, couplings in layers:
        w = np.eye(1)
        for j in range(n):
            w = np.kron(gates[j], w)
        phases = (d[:, :-1]*d[:, 1:]) @ couplings[:n-1]
        u = np.exp(1j*phases[:, None])*(w@u)
    ratio, v = spectrum(u)
    # Columns give diagonal matrix elements of each D in the Floquet basis.
    diagonal = (abs(v)**2).T @ d
    # Pick a stationary population variation keeping sum of all D fixed.
    constraint = np.column_stack([np.ones(dim), diagonal.sum(axis=1)])
    qmat = np.linalg.qr(constraint)[0]
    face = B[:, :n] @ diagonal.T
    projected = face - (face @ qmat)@qmat.T
    witness = projected[np.argmax(np.linalg.norm(projected, axis=1))]
    witness = witness/max(abs(witness))
    delta = witness @ diagonal/dim
    assert abs(witness.mean()) < 1.e-12 and abs(delta.sum()) < 1.e-12
    # The diagonal-only ensemble is a nonmixing control with the same charges.
    ref_ratio, _ = spectrum(haar(dim,rng))
    poisson, _ = spectrum(np.diag(np.exp(2j*np.pi*rng.random(dim))))
    _, p, _, t, _ = meter(0)
    area = -t/(2*np.sqrt(3)*p**3)*(B[:, :n]@delta)
    assert np.max(abs(area)) > 1.e-6
    return dict(active_edges=n, dimension=dim, gap_ratio=ratio,
                haar_control=ref_ratio, diagonal_control=poisson,
                remaining_D_rms=float(np.sqrt(np.mean(diagonal**2))),
                witness_face_area_per_sector_weight=area.tolist(),
                witness_volume_check=float(delta.sum()),
                sector_weight=float((2*q*(1-q))**n*((1-q)**2)**(12-n)))


def run():
    layers = drive(1900)
    return dict(drive_seed=1900, volume_jacobian_error=check_volume(),
                face_singular_values=np.linalg.svd(B@Z,compute_uv=False).tolist(),
                release=[response(phi, time) for phi in (0., .12)
                         for time in (0., 1., 3., np.inf)],
                unitary=[floquet(n, layers) for n in (6,7,8,9)])


if __name__ == "__main__":
    path = Path(__file__).with_name("results.json")
    result = run()
    if "--verify" in sys.argv:
        def check(a,b):
            if isinstance(a, dict):
                assert a.keys() == b.keys()
                for k in a:
                    check(a[k], b[k])
            elif isinstance(a, list):
                assert len(a) == len(b)
                for x,y in zip(a,b):
                    check(x,y)
            elif isinstance(a, str):
                assert a == b
            else:
                np.testing.assert_allclose(a,b,rtol=1.e-6,atol=1.e-8)
        check(result, json.loads(path.read_text(encoding="utf-8")))
        print("Verified volume, 8 response tests and 4 Floquet sectors.")
    else:
        path.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
        for row in result["release"]:
            print(row["phi"],row["time"],row["relative_error"],row["stacked_rank"])
        for row in result["unitary"]:
            print(row["dimension"], row["gap_ratio"], row["remaining_D_rms"])
