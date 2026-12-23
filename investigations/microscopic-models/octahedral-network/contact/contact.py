"""Three-spin contact for the octahedral network. No transmission table as input."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import expm, null_space

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from test_network import B, Z, q, lam, ref, basis, meter

I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
n = np.diag([0., 1.])
up = np.array([[0., 0.], [1., 0.]])
kron = np.kron
# Tensor ordering c,b,a gives link order 00,10,01,11 in the labels a,b.
create = [kron(kron(up, I), I), kron(kron(I, up), I), kron(kron(I, I), up)]
N = [v @ v.T for v in create]
nc, nb, na = N
K = kron(n, I) + kron(I, n)
success = np.eye(8)-nc
half = I/2
seed = 4817
default = ([.72, -1.17, .36], [1.31, .79], [1.04, -.47, .85], [2.6, 3.1, 1.7])


def vec(a):
    return a.flatten(order='F')


def generator(h, jumps):
    ident = np.eye(len(h))
    gen = -1j*(kron(ident, h)-kron(h.T, ident))
    for jump in jumps:
        norm = jump.conj().T @ jump
        gen += kron(jump.conj(), jump) - (kron(ident, norm)+kron(norm.T, ident))/2
    return gen


def contact(params=default, bias=0.):
    field, hop, interaction, rates = params
    h = sum(w*a for w, a in zip(field, N))
    for j, a in zip(hop, (1,2)):
        transfer = create[0] @ create[a].T
        h += j*(transfer+transfer.T)
    for v, (i,j) in zip(interaction, [(0,1),(0,2),(1,2)]):
        h += v*N[i]@N[j]
    jumps = [np.sqrt(q*r)*(np.eye(8)-2*a) for a,r in zip(N, rates)]
    if bias:
        jumps.append(np.sqrt(bias)*create[0]@create[2].T)
    assert np.linalg.norm(h@sum(N)-sum(N)@h) < 1.e-12
    return generator(h, jumps)


def limit(gen):
    left = null_space(gen.conj().T, rcond=1.e-11)
    right = null_space(gen, rcond=1.e-11)
    return right @ np.linalg.solve(left.conj().T@right, left.conj().T)


def route_control(time):
    gen = generator(.87*X+1.19*n, [np.sqrt(q*2.85)*(I-2*n)])
    channel = limit(gen) if time is None else expm(time*gen)
    return (channel@vec(I-n)).reshape((2,2), order='F')


def effect(channel, route):
    observed = (channel.conj().T@vec(success)).reshape((8,8),order='F')
    e = np.einsum('ji,iajb->ab', route, observed.reshape(2,4,2,4))
    assert np.linalg.norm(e-e.conj().T) < 1.e-10
    assert min(np.linalg.eigvalsh(e)) > -1.e-10
    assert max(np.linalg.eigvalsh(e)) < 1+1.e-10
    return e


def report(e, r=.5):
    probs = np.diag(e).real
    chi = probs@basis[:,2]
    target = (1-r/3)*np.eye(4)-K/3
    return dict(probabilities=probs.tolist(), chi=float(chi),
                complement_error=float(max(abs(probs+probs[::-1]-1))),
                operator_error=float(np.linalg.norm(e-target,2)))


def network(e):
    # Compare independently differentiated regional spectra and triangulated areas.
    prob = np.diag(e).real
    p = prob@ref
    eta = 6*np.sqrt(3)*p**3*lam
    directions = [np.diag(b) for b in basis.T]
    for i in range(4):
        for j in range(i):
            for z in (1.,1j):
                h = np.zeros((4,4), complex)
                h[i,j],h[j,i] = z,np.conj(z)
                directions.append(h)
    def read(dx, step):
        rho = np.diag(ref)+step*dx
        eigs = np.linalg.eigvalsh(rho)
        assert eigs.min() > 0
        s = -B@np.sum(eigs*np.log(eigs),axis=1)
        price = np.trace(rho@e,axis1=1,axis2=2).real
        lengths = 1/price
        a,b,c = np.array([lengths[row > 0] for row in B]).T
        h = (a+b+c)/2
        return np.array([np.sqrt(h*(h-a)*(h-b)*(h-c)), s])
    eps = 2.e-6
    trial = []
    for direction in directions:
        for weights in Z.T:
            dx = weights[:,None,None]*direction
            trial.append((read(dx,eps)-read(dx,-eps))/(2*eps))
    area, entropy = np.stack(trial,axis=-1)
    return dict(p=float(p), eta=float(eta), directions=len(trial),
                relative_error=float(np.linalg.norm(eta*area-entropy)/np.linalg.norm(entropy)),
                joint_rank=int(np.linalg.matrix_rank(np.vstack([area, entropy]),tol=1.e-7)),
                entropy_rank=int(np.linalg.matrix_rank(entropy, tol=1.e-7)),
                area_rank=int(np.linalg.matrix_rank(area, tol=1.e-7)))


def run():
    rng = np.random.default_rng(seed)
    gen = contact()
    steady = limit(gen)
    assert np.linalg.matrix_rank(steady, tol=1.e-8) == 4
    assert np.linalg.norm(route_control(None)-half) < 1.e-12
    e = effect(steady,route_control(None))
    out = dict(steady=report(e), network=network(e), transient=[])
    angle = np.arcsin(2/3)/2
    rotated = np.cos(np.pi/4+angle*(np.diag(K)-1))**2
    np.testing.assert_allclose(e,np.diag(rotated),atol=1.e-12)
    assert out['network']['joint_rank'] == 6 and out['network']['relative_error'] < 1.e-8
    for time in (0., 1., 3., 10., 30., 100.):
        route = route_control(time)
        ef = effect(expm(time*gen),route)
        out['transient'].append(dict(time=time, route_population=float(route[1,1].real),
                                      **report(ef)))
    assert out['transient'][-1]['operator_error'] < 1.e-7
    empty = effect(steady,I-n)
    out['empty_route'] = dict(**report(empty,0.),network=network(empty))
    assert out['empty_route']['network']['relative_error'] < 1.e-8
    biased = effect(limit(contact(bias=1.4)),half)
    out['biased'] = report(biased)
    np.testing.assert_allclose(biased, np.diag(np.diag(biased)), atol=1.e-12)
    assert abs(out['biased']['chi']) > .001
    separated = effect(limit(contact((default[0],[0.,.79],*default[2:]))), half)
    out['disconnected'] = report(separated)
    assert out['disconnected']['operator_error'] > .1
    out['old_gate_chi'] = float(meter(.12)[-1])
    errors = []
    for _ in range(32):
        params = (rng.uniform(-2,2,3),rng.uniform(.3,1.5,2),rng.uniform(-2,2,3),
                  rng.uniform(.5,4.,3))
        ch = limit(contact(params))
        for r in (0.,.5,1.):
            errors.append(report(effect(ch,np.diag([1-r,r])),r)['operator_error'])
    assert max(errors) < 1.e-10
    out['sweep'] = dict(seed=seed, contacts=32, comparisons=len(errors),
                        max_operator_error=max(errors))
    return out


if __name__ == '__main__':
    path = Path(__file__).with_name('results.json')
    data = run()
    if '--verify' in sys.argv:
        def compare(a,b):
            if isinstance(a,dict):
                assert a.keys()==b.keys()
                for k in a:
                    compare(a[k],b[k])
            elif isinstance(a,list):
                assert len(a)==len(b)
                for x,y in zip(a,b):
                    compare(x,y)
            else:
                np.testing.assert_allclose(a,b,atol=1.e-8,rtol=1.e-6)
        compare(data,json.loads(path.read_text(encoding='utf-8')))
        print('Verified contact, network, controls, time evolution and 96 sweep comparisons.')
    else:
        path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
        for key, row in data.items():
            if key != 'transient':
                print(key,row)
        for row in data['transient']:
            print(row['time'],row['operator_error'],row['chi'])
