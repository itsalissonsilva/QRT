"""Direct non-Gaussian entropy subtraction with every mode at two physical stations."""
from itertools import combinations, combinations_with_replacement, product
import json

import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

from run import HERE, GAMMA, SPRING, MASS, quadrature, gaussian_entropy


def spectral_entropy(levels):
    assert levels.min()>-5e-13
    p=np.maximum(0,levels)
    return float(-xlogy(p,p).sum())


def quasifree_entropy(c):
    p=eigvalsh(c)
    return spectral_entropy(p)+spectral_entropy(1-p)


def contractions(order,dist):
    kx,wx=quadrature(order,0,np.pi)
    kt,wt=quadrature(order,0,np.pi/2)
    x=kx[:,None,None]
    y=kt[None,:,None]
    z=kt[None,None,:]
    w=wx[:,None,None]*wt[None,:,None]*wt[None,None,:]/(np.pi*(np.pi/2)**2)
    c=np.cos(x)*np.cos(y)*np.cos(z)
    bare_mass=.5*(1-c)
    dx=np.sin(x)*np.cos(y)*np.cos(z)
    dy=np.cos(x)*np.sin(y)*np.cos(z)
    dz=np.cos(x)*np.cos(y)*np.sin(z)
    eng=np.sqrt(dx**2+dy**2+dz**2+bare_mass**2)
    sx=np.array([[0,1],[1,0]],dtype=complex)
    sz=np.diag([1.,-1.])
    def fermi(r):
        return ((np.eye(2) if r==0 else np.zeros((2,2)))-sz*np.sum(w*np.cos(r*x)*bare_mass/eng)
                -1j*sx*np.sum(w*np.sin(r*x)*dx/eng))/2
    onsite,off=fermi(0),fermi(dist)
    cov=np.block([[onsite,off],[off.conj().T,onsite]])
    omega=np.sqrt(8*SPRING*(1-c)/MASS)
    mid=np.array([np.sum(w*np.cos(r*x)/(2*MASS*omega)) for r in (0,dist)])
    moment=np.array([np.sum(w*np.cos(r*x)*MASS*omega/2) for r in (0,dist)])
    X=np.array([[mid[0],mid[1]],[mid[1],mid[0]]])
    P=np.array([[moment[0],moment[1]],[moment[1],moment[0]]])
    boson_mi=2*gaussian_entropy(X[:1,:1],P[:1,:1])[0]-gaussian_entropy(X,P)[0]
    return cov,boson_mi,2*(mid[0]-mid[1])


def number_sectors(c):
    eye=np.eye(len(c))
    odds=np.linalg.solve(eye-c,c)
    z=np.linalg.det(eye-c).real
    blocks=[]
    for n in range(5):
        indices=list(combinations(range(4),n))
        mat=np.empty((len(indices),len(indices)),dtype=complex)
        for i,v in enumerate(indices):
            for j,u in enumerate(indices):
                mat[i,j]=z*np.linalg.det(odds[np.ix_(v,u)])
        counts=np.array([sum(k<2 for k in idx) for idx in indices])
        blocks.append((mat,counts))
    total=sum(float(np.trace(m).real) for m,_ in blocks)
    ent=sum(spectral_entropy(eigvalsh(m)) for m,_ in blocks)
    assert abs(total-1)<2e-12 and abs(ent-quasifree_entropy(c))<2e-12
    return blocks


def rail_pairs(blocks):
    # Kramers blocks are identical after a charge-preserving orbital rotation.
    out=[]
    for n,k in combinations_with_replacement(range(5),2):
        a,ca=blocks[n]
        b,cb=blocks[k]
        out.append((np.kron(a,b),(ca[:,None]+cb).ravel(),1+(n!=k)))
    return out


def dephased_entropy(c,var,gamma):
    pair=rail_pairs(number_sectors(c))
    entropy=trace=0.
    for i,j in combinations_with_replacement(range(len(pair)),2):
        a,ca,ma=pair[i]
        b,cb,mb=pair[j]
        charge=(ca[:,None]-cb[None,:]).ravel()
        decoherence=np.exp(-.5*var*gamma**2*(charge[:,None]-charge[None,:])**2)
        ab=np.kron(a,b)*decoherence
        mult=ma*mb*(1+(i!=j))
        entropy+=mult*spectral_entropy(eigvalsh(ab,check_finite=False))
        trace+=mult*float(np.trace(ab).real)
    assert abs(trace-1)<3e-11
    return entropy


def measure(r,order):
    c,iq,var=contractions(order,r)
    sa=4*quasifree_entropy(c[:2,:2])
    sab0=4*quasifree_entropy(c)
    sab=dephased_entropy(c,var,GAMMA)
    free_mi=2*sa-sab0
    dressed_mi=2*sa-sab
    assert -1e-12<dressed_mi<free_mi+1e-12
    return dict(material_separation=r, quadrature_order=order,
                oscillator_MI=iq,unperturbed_fermion_MI=free_mi,
                physical_matter_MI=dressed_mi,physical_full_MI=iq+free_mi,
                half_excess=(iq+sab-sab0)/2,variance_q_difference=var)


def main():
    with threadpool_limits(limits=1):
        rows=[measure(r,80) for r in (2,4,8)]
        compact,_iq,_v=contractions(60,2)
        independent=dephased_entropy(compact,1.,0.)-4*quasifree_entropy(compact)
        assert abs(independent)<2e-11
        refined=measure(4,104)
        assert abs(refined["half_excess"]-rows[1]["half_excess"])<2e-8
        data=dict(entire_site_fermion_modes=8,slab_Wilson_copies=2,
                  cuts=rows,check_higher_order=refined,
                  zero_dressing_fock_entropy_minus_gaussian=independent)
    (HERE/"two_sites.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print([(s["material_separation"],s["half_excess"]) for s in rows])


if __name__=="__main__":
    main()
