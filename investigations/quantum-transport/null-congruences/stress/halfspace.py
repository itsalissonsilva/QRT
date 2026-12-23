"""Completion derivative directly from the entanglement spectrum of complete 3D slabs."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

from wilson_stress import C_T,CELL_VOLUME,WILSON

HERE = Path(__file__).resolve().parent
pauli = [np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
gamma = np.array([np.kron(pauli[0],a) for a in pauli]+[np.kron(pauli[2],np.eye(2))])


def sector(length, kx, ky, check=False):
    # One site per layer in each transverse Fourier sector. Its transverse
    # Bloch phase is taken at the site's physical position, including odd layers.
    kz = (np.arange(-length//2,length//2)+.5)*2*np.pi/length
    cx,cy,cz = np.cos(kx),np.cos(ky),np.cos(kz)
    coeff = np.column_stack([-np.sin(kx)*cy*cz,-cx*np.sin(ky)*cz,
                             -cx*cy*np.sin(kz),WILSON*(1-cx*cy*cz)])
    h = np.tensordot(coeff,gamma,axes=1)
    val,spin = np.linalg.eigh(h)
    phase = np.exp(1j*np.outer(np.arange(length),kz))/np.sqrt(length)
    def states(start):
        basis = np.einsum('zk,kij->zikj',phase,spin[:,:,start:start+2])
        return basis.reshape(4*length,2*length)
    neg,pos = states(0),states(2)
    # Physical region 0 <= z < L/2. Every transverse site is included.
    obs = 2*length
    hole,part = neg[:obs],pos[:obs]
    c = hole @ hole.conj().T
    _,u = eigh(c)
    x,y = u.conj().T@hole, u.conj().T@part
    occupied = np.sum(abs(x)**2,axis=1)
    empty = np.sum(abs(y)**2,axis=1)
    kmix = (x.conj().T*np.log(empty/occupied)) @ y
    ep = val[:,2:].ravel()
    eh = -val[:,:2].ravel()
    weighted = kmix*(ep[None,:]-eh[:,None])/(ep[None,:]+eh[:,None])
    # Expectation of the derivative of the negative of regional entropy.
    site_values = -(np.sum((neg @ weighted)*pos.conj(),axis=1).real).reshape(length,4).sum(axis=1)
    result = None
    if check:
        d = 2
        e,vec = np.concatenate([-eh,ep]), np.column_stack([neg,pos])
        h_full = (vec*e) @ vec.conj().T
        spot = np.repeat(np.arange(length)==d,4)
        source = .5*(spot[:,None]*h_full+h_full*spot[None,:])
        s = .0005
        values = []
        for sign in (-1,1):
            _,occ=eigh(h_full-sign*s*source,subset_by_index=(0,2*length-1))
            lam = np.clip(np.linalg.eigvalsh(occ[:obs]@occ[:obs].conj().T),0,1)
            values.append(np.sum(xlogy(lam,lam)+xlogy(1-lam,1-lam)))
        result = dict(modular=site_values[d],centered=(values[1]-values[0])/(2*s))
        assert abs(result["modular"]-result["centered"])<2e-7
    return site_values,result


def run(length):
    # Cubic reflections and x-y exchange equate the scalar slab responses.
    positive = (np.arange(length//4)+.5)*2*np.pi/length
    total = np.zeros(length)
    checks = []
    for i,kx in enumerate(positive):
        for j,ky in enumerate(positive[:i+1]):
            slope,check = sector(length,kx,ky,check=length==16 and (i,j) in ((0,0),(2,1)))
            if check:
                checks.append(check)
            total += slope*(4 if i==j else 8)
    total /= (length//2)**2
    # Check exact transverse sector symmetries independently.
    opposite,_ = sector(length,-positive[1],positive[0])
    swapped,_ = sector(length,positive[0],positive[1])
    assert max(abs(opposite-swapped)) < 2e-10
    assert max(abs(total-total[::-1])) < 3e-9
    assert abs(total.sum()) < 1e-9  # a uniform energy rescaling preserves the vacuum
    distances = np.arange(length//4)+.5
    continuum = -np.pi**3*C_T*CELL_VOLUME/(120*distances**3)
    return dict(length=length,bcc_sites=length**3//4,cut_distance=distances.tolist(),
                site_source_completion=total[:len(distances)].tolist(),
                infinite_halfspace=continuum.tolist(),
                measured_over_halfspace=(total[:len(distances)]/continuum).tolist(),
                centered_checks=checks)


def main():
    out = []
    for length in (16,24,32,48,64,80):
        row=run(length)
        out.append(row)
        print(length, np.round(row["measured_over_halfspace"][:10],4).tolist(),flush=True)
        (HERE/"halfspace.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
