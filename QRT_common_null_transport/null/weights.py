"""Check the null partner polar decomposition and entropy-weight identity on mixed pencils."""
from pathlib import Path
import json

import numpy as np
from scipy.integrate import quad
from scipy.linalg import block_diag, eigh, expm, polar, solve_sylvester
from scipy.special import expit, xlogy

HERE=Path(__file__).resolve().parent


def entropy(c):
    v=np.clip(np.linalg.eigvalsh(c),0,1)
    return float(-sum(xlogy(v,v)+xlogy(1-v,1-v)))


def main():
    frequencies=np.array([-.8,-.35,0,.35,.8])
    # Cross-cut contraction from the native affine negative-frequency projector.
    carleman=np.array([quad(lambda t:np.cos(s*t)/(4*np.pi*np.cosh(t/2)),
                           -85,85,epsabs=1e-13)[0] for s in frequencies])
    occupation=expit(-2*np.pi*frequencies)
    assert np.max(abs(carleman**2-occupation*(1-occupation)))<3e-15
    # Four orthogonal transverse bins with two resolved spin components.
    p=np.tile(occupation,8)
    n=len(p)
    gain=np.tile(carleman,8)
    c0=np.diag(p)
    x0=1j*np.diag(gain)
    projector=np.block([[c0,x0.conj().T],[x0,np.eye(n)-c0]])
    rng=np.random.default_rng(20261203)
    def generator(size):
        mat=rng.normal(size=(size,size))+1j*rng.normal(size=(size,size))
        return (mat-mat.conj().T)/(5*np.sqrt(size))
    perturb=generator(2*n)
    chart=block_diag(generator(n),generator(n))
    # Allow a simultaneously transported detector frame on both banks.
    vel=perturb-chart
    dp=vel@projector-projector@vel
    dx=dp[n:,:n]
    w0,h0=polar(x0)
    q=w0.conj().T@dx
    wdot=w0@solve_sylvester(h0,h0,q-q.conj().T)
    freq=np.tile(frequencies,8)
    weights=np.full(n,2.)
    nonzero=freq!=0
    weights[nonzero]=2*np.pi*freq[nonzero]/np.sinh(np.pi*freq[nonzero])
    weighted=-np.dot(weights,np.diag(q).real)
    modular=-np.dot(np.log((1-p)/p),np.diag(dp[:n,:n]).real)
    rows=[]
    for step in (.01,.005,.0025):
        vals=[]
        rotations=[]
        defects=[]
        for sign in (-1,1):
            u=expm(-sign*step*chart)@expm(sign*step*perturb)
            ps=u@projector@u.conj().T
            c=ps[:n,:n]
            vals.append(-entropy(c))
            rotations.append(polar(ps[n:,:n])[0])
            half=n//2
            defects.append(entropy(c[:half,:half])+entropy(c[half:,half:])-entropy(c))
        direct=(vals[1]-vals[0])/(2*step)
        dpolar=(rotations[1]-rotations[0])/(2*step)
        rows.append(dict(step=step,completion=direct,weighted_response_error=abs(direct-weighted),
                         relative_polar_derivative_error=np.linalg.norm(dpolar-wdot)/np.linalg.norm(wdot),
                         sewing_slope=(defects[1]-defects[0])/(2*step),sewing_at_plus=defects[1]))
    assert abs(modular-weighted)<1e-12
    assert rows[-1]["weighted_response_error"]<rows[0]["weighted_response_error"]/10
    assert rows[-1]["relative_polar_derivative_error"]<rows[0]["relative_polar_derivative_error"]/10
    out=dict(frequencies=frequencies.tolist(),carleman=carleman.tolist(),flat_occupation=occupation.tolist(),
             modular=modular,weighted=weighted,checks=rows)
    (HERE/"weights.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(modular,weighted,rows[-1])


if __name__=="__main__":
    main()
