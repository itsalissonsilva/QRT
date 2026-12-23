"""Real-space validation of the oscillator readouts and the filled-sea energy slope."""
import json
from itertools import product

import numpy as np
from scipy.linalg import cholesky
from threadpoolctl import threadpool_limits

from slabs import MASS, ROOT, SIGNS, SPRINGS, entropy, slab_mode, symplectic


def real_space_check(L,pin):
    sites = [r for r in product(range(L),repeat=3) if r[0]%2==r[1]%2==r[2]%2]
    where = dict(zip(sites,range(len(sites))))
    b=np.zeros((len(sites),4*len(sites)))
    planes=[]
    for s,site in enumerate(sites):
        for d,(dy,dz) in enumerate(SIGNS):
            raw = np.asarray(site)+[1,dy,dz]
            j=4*s+d
            b[s,j]=1
            b[where[tuple(raw%L)],j]=1 if raw[0]<L else -1
            planes.append(site[0])
    spring=(pin+16*SPRINGS[0])*np.eye(b.shape[1])-SPRINGS[0]*b.T@b
    val,u = np.linalg.eigh(spring)
    scale=np.sqrt(MASS*val)
    x=(u*(.5/scale))@u.T
    p=(u*(.5*scale))@u.T
    mask=np.r_[np.where(np.array(planes)==0)[0],np.where(np.array(planes)==2)[0]]
    half=len(mask)//2
    xa,pa=x[np.ix_(mask,mask)],p[np.ix_(mask,mask)]
    chol=cholesky(xa,lower=True)
    logdiag=np.log(chol.diagonal())
    quantum=entropy(symplectic(chol[:half,:half],pa[:half,:half]))-.5*entropy(symplectic(chol,pa))
    position=(logdiag[:half].sum()-logdiag[half:].sum())/2
    pa[:half,half:]*=-1
    pa[half:,:half]*=-1
    pt=symplectic(chol,pa)
    negativity=-np.sum(np.log(2*pt[pt<.5-2e-13]))
    momenta=2*np.pi*np.fft.fftfreq(L//2,d=2)
    blocks=sum(slab_mode(y,z,1,1,L,pin,SPRINGS[0]) for y in momenta for z in momenta)
    err=np.max(abs(np.array([quantum,position,negativity])-blocks))
    assert err<3e-10
    return dict(period=L,link_count=b.shape[1],pinning=pin,half_MI=quantum,
                readout_half_MI=position,log_negativity=negativity,largest_fourier_error=err)


def sea_slope(L):
    qx=2*np.pi*(np.arange(L)+.5)/L
    yz=2*np.pi*np.fft.fftfreq(L//2,d=2)
    x,y,z=np.meshgrid(qx,yz,yz,indexing="ij")
    c=np.cos(x)*np.cos(y)*np.cos(z)
    kinetic_sq=((np.sin(x)*np.cos(y)*np.cos(z))**2+
                (np.cos(x)*np.sin(y)*np.cos(z))**2+
                (np.cos(x)*np.cos(y)*np.sin(z))**2)
    energy=np.sqrt(kinetic_sq+.25*(1-c)**2)
    # Two occupied negative levels per station, four links per station.
    recent=-2*energy.mean()/4
    return dict(period=L,native_rotor_sea_energy_per_link=recent,
                earlier_linear_link_sea_energy_per_link=4*recent,
                compact_clamped_phase_stiffness_per_link=-.25*recent)


def main():
    with threadpool_limits(limits=1):
        finite=[real_space_check(6,k) for k in (0.,10.)]
        slopes=[sea_slope(L) for L in (16,32,64,128)]
    out=dict(real_space_covariances=finite,uniform_energy_slopes=slopes)
    (ROOT/"stability.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(finite,slopes[-1])


if __name__=="__main__":
    main()
