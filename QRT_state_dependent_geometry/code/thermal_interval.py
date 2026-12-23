"""Check the 1+1 thermal interval predictions at fixed half-filled hopping Hamiltonian."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import toeplitz
from scipy.special import expit, xlogy
from threadpoolctl import threadpool_limits


OUT = Path(__file__).resolve().parents[1]/'results'/'thermal_interval.json'


def covariance(n, beta):
    displacement = np.arange(n)
    if beta is None:
        column = .5*np.sinc(displacement/2)
    else:
        # Translation-invariant infinite chain, evaluated by periodic quadrature.
        mesh = 65536
        phase = 2*np.pi*np.arange(mesh)/mesh
        column = np.fft.ifft(expit(beta*np.cos(phase)))[:n].real
    return toeplitz(column)


def interval_weight(x, length, beta):
    if beta is None:
        return 2*np.pi*x*(length-x)/length
    t = np.pi/beta
    return 2*beta*np.sinh(t*x)*np.sinh(t*(length-x))/np.sinh(t*length)


def local_matrix(x, length, beta):
    b = interval_weight(x, length, beta)
    hopping = -(b[1:]+b[:-1])/4  # symmetric product with native hopping -1/2
    return np.diag(hopping,1)+np.diag(hopping,-1)


def observe(c, clipped):
    u,v = np.linalg.eigh(c)
    assert u.min() > -1e-12 and u.max() < 1+1e-12
    p = np.clip(u, 0, 1)
    entropy = -np.sum(xlogy(p,p)+xlogy(1-p,1-p))
    p = np.clip(u, clipped, 1-clipped)
    k = (v*(np.log1p(-p)-np.log(p)))@v.T
    return float(entropy), k


def check(n, ratio, clipped):
    x = np.arange(n)+.5
    envelope = np.maximum(0, 1-((2*x/n-1)/.88)**2)**4
    waves = np.column_stack([envelope*np.exp(1j*(chirality*np.pi*x/2+q*x/n))
                             for chirality in (-1,1) for q in (-2.,1.3)])
    probes = np.linalg.qr(waves)[0]
    c0 = covariance(n,None)
    ct = covariance(n,ratio*n)
    s0,k0 = observe(c0,clipped)
    st,kt = observe(ct,clipped)
    g0 = local_matrix(x,n,None)
    gt = local_matrix(x,n,ratio*n)
    d = probes.conj().T @ (kt-k0) @ probes
    predicted = probes.conj().T @ (gt-g0) @ probes
    delta_s = st-s0
    u = np.pi/ratio
    ds_cft = float(np.log(np.sinh(u)/u)/3)
    rel_entropy = float(np.trace(k0@(ct-c0))-delta_s)
    rel_cft = float(u*u/18-ds_cft)
    return dict(n=n,beta_over_length=ratio,clip=clipped,entropy_change=delta_s,
                entropy_change_cft=ds_cft,relative_entropy=rel_entropy,relative_entropy_cft=rel_cft,
                probe_dk_norm=float(np.linalg.norm(d)),prediction_norm=float(np.linalg.norm(predicted)),
                relative_modular_difference=float(np.linalg.norm(d-predicted)/np.linalg.norm(predicted)),
                relative_entropy_change_error=abs(delta_s/ds_cft-1))


def main():
    with threadpool_limits(limits=1):
        primary=[check(n,r,1e-13) for r in (.75,1.25) for n in (32,64,128,256)]
        regulator=[check(256,.75,clip) for clip in (1e-10,1e-12,1e-14)]
    records=dict(model='spinless nearest-neighbour hopping -1/2, half-filling, Fermi velocity 1',
                 quadrature_points=65536,primary=primary,regulator=regulator)
    for row in primary:
        assert row['relative_entropy']>0
        assert row['entropy_change']>0 and row['relative_modular_difference']<0.015
    for row in primary:
        if row['n']==256:
            assert row['relative_entropy_change_error']<0.001
            assert abs(row['relative_entropy']/row['relative_entropy_cft']-1)<0.001
    OUT.parent.mkdir(exist_ok=True,parents=True)
    OUT.write_text(json.dumps(records,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print([(r['beta_over_length'],r['n'],r['relative_modular_difference'],r['relative_entropy_change_error']) for r in primary])
    print('finest-cutoff checks',[(r['clip'],r['relative_modular_difference']) for r in regulator])


if __name__=='__main__':
    main()
