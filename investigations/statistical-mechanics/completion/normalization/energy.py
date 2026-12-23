"""Measure the physical energy, rod and static force in paired Wilson vacua."""
from itertools import product
from pathlib import Path
import json
import sys

import numpy as np
from scipy.integrate import quad
from scipy.linalg import cholesky, eigh, eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"../emergent-geometry/common-state-sector"/"code"))
from controller import PORTS,one_edge

E=np.array(PORTS)
EDGES=np.array([one_edge(d) for d in E])
CHIRAL=np.kron([[0,-1j],[1j,0]],np.eye(2))


def periodic_sample(n):
    pts=np.array([p for p in product(range(n),repeat=3) if p[0]%2==p[1]%2==p[2]%2])
    index={tuple(p):i for i,p in enumerate(pts)}
    return pts,np.array([[index[tuple((p+d)%n)] for d in E] for p in pts])


def physical_vacuum(n=6):
    pts,bonds=periodic_sample(n)
    signs,basis=eigh(CHIRAL)
    upper=np.kron(np.eye(len(pts)),basis[:,signs>0])
    lower=np.kron(np.eye(len(pts)),basis[:,signs<0])
    angles=np.array([.83,-.31,.23])*np.pi
    rows=[]
    for u in [np.zeros(len(pts)),.34*np.cos(2*np.pi*pts[:,0]/n),
              np.random.default_rng(793).uniform(-.9,.9,len(pts))]:
        gain=1+.25*np.sin(u)
        h=np.zeros((4*len(pts),)*2,complex)
        for i,x in enumerate(pts):
            for j,d,edge in zip(bonds[i],E,EDGES):
                blocks=edge.copy()
                phase=np.exp(1j*angles@((x+d)//n))
                blocks[:4,4:]*=phase
                blocks[4:,:4]*=phase.conjugate()
                ids=np.r_[4*i:4*i+4,4*j:4*j+4]
                h[np.ix_(ids,ids)]+=(gain[i]+gain[j])*blocks/2
        energies,states=eigh(h)
        assert np.min(abs(energies))>1e-3
        hf=(states[:,energies<0]*energies[energies<0])@states[:,energies<0].conj().T
        fermion=hf.diagonal().real.reshape(-1,4).sum(axis=1)
        d=upper.conj().T@h@lower
        w,v=eigh(d.conj().T@d)
        omega=np.sqrt(w)
        kinetic=(abs(v)**2@(omega/2)).reshape(-1,2).sum(axis=1)
        potential=(abs(d@v)**2@(1/(2*omega))).reshape(-1,2).sum(axis=1)
        np.testing.assert_allclose(fermion+kinetic+potential,0,atol=4e-14)
        rows.append(dict(fermion=fermion.tolist(),boson_kinetic=kinetic.tolist(),boson_elastic=potential.tolist(),
                         max_residual=float(np.max(abs(fermion+kinetic+potential)))))
    return rows


def edge_embedding(p,d):
    return np.vstack([np.eye(4),np.exp(1j*p@d)*np.eye(4)])


def band(p):
    return sum(edge_embedding(p,d).conj().T@e@edge_embedding(p,d) for e,d in zip(EDGES,E))


def read_gram(gains):
    r=1/gains
    chart=np.diag(r)-np.outer(r,r)/r.sum()
    return E.T@chart@chart@E/4


def measure(n,axis,brute=False):
    # Equal-energy members of a physical twisted momentum multiplet. A
    # transverse component avoids the massless backscattering zero.
    q=2*np.pi*axis/n
    transverse=np.where(axis==0,np.array([.58,.72,.44]),0.)*np.pi/n
    k=transverse-q/2
    kp=k+q
    left,u=eigh(band(k))
    right,v=eigh(band(kp))
    np.testing.assert_allclose(left,right,atol=1e-13)
    s=u[:,left>0]
    t=v[:,right>0]
    vertex=sum((1+np.exp(1j*q@d))/2*(edge_embedding(kp,d).conj().T@e@edge_embedding(k,d))
               for e,d in zip(EDGES,E))
    block=t.conj().T@vertex@s
    small=np.block([[np.zeros((2,2)),block.conj().T/2],[block/2,np.zeros((2,2))]])
    vals,states=eigh(small)
    lower=s@states[:2,0]
    upper=t@states[2:,0]
    # Physical onsite partition Tr P_x{h,C}/2 sums to Tr(h C).
    local_density=2*left[-1]*np.real(upper.conj()@lower)/4
    # Two real harmonics measure the coefficient of cos(q.x), per material volume.
    load=2*vals[0]/4
    assert abs(local_density)>1e-8 and load*local_density>0
    if brute:
        pts,neighbors=periodic_sample(n)
        psi=(np.exp(1j*pts@k)[:,None]*lower+np.exp(1j*pts@kp)[:,None]*upper)/np.sqrt(len(pts))
        np.testing.assert_allclose(np.linalg.norm(psi),1)
        real_energy=2*np.cos(pts@q)@(left[-1]*(abs(psi)**2).sum(axis=1))/4
        real_load=0.
        for i,x in enumerate(pts):
            for d,e,j in zip(E,EDGES,neighbors[i]):
                winding=(x+d)//n
                spin=np.r_[psi[i],psi[j]*np.exp(1j*n*k@winding)]
                weight=(np.cos(q@x)+np.cos(q@(x+d)))/2
                real_load+=2*weight*np.vdot(spin,e@spin).real/4
        np.testing.assert_allclose([real_energy,real_load],[local_density,load],atol=2e-13)
    # Real Fourier component of the full four-port rod Gram, tested by a
    # geometrical short-pulse gain readout at a crest of the standing wave.
    f=(1+np.cos(E@q))/2
    metric=-.5*E.T@np.diag(f)@E
    h=1e-5
    finite=(read_gram(1+h*f)-read_gram(1-h*f))/(2*h)
    np.testing.assert_allclose(metric,finite,atol=3e-9)
    curvature=(q@q)*metric.trace()-q@metric@q
    lap=float(2*np.sum(1-np.cos(E@q)))
    return dict(period=n,direction=axis.tolist(),momentum=q.tolist(),excitation_energy=float(left[-1]),
                physical_energy_harmonic=float(local_density),gain_load_harmonic=float(load),
                load_over_energy=float(load/local_density),rod_scalar_per_unit_gain=float(curvature),
                spring_laplacian=lap,rod_matrix=metric.tolist(),
                curvature_ratio_per_vertices=float(-4*curvature*load/(lap*local_density)))


def plane(width,gap,order=34):
    n=64*max(width,gap)
    k=2*np.pi*(np.arange(n)+.5)/n
    pts=np.r_[np.arange(width),width+gap+np.arange(width)]
    d=pts[:,None]-pts
    def entropy(x,p):
        l=cholesky(x,lower=True)
        occ=np.maximum(0,np.sqrt(eigvalsh(l.conj().T@p@l))-.5)
        return np.sum((1+occ)*np.log1p(occ)-xlogy(occ,occ))
    def rule(num,a,b):
        t,w=np.polynomial.legendre.leggauss(num)
        return zip(a+(t+1)*(b-a)/2,w*(b-a)/2)
    result=0.
    for phi,ww in rule(6,0,np.pi/4):
        hi=np.pi*gap/(2*np.cos(phi))
        split=min(5.,hi)
        for lo,end in [(0,split),(split,hi)]:
            if end==lo:
                continue
            for t,wt in rule(order,lo,end):
                ky,kz=t*np.array([np.cos(phi),np.sin(phi)])/gap
                om=np.sqrt(8*(1-np.cos(k)*np.cos(ky)*np.cos(kz)))
                x,p=[np.fft.ifft(v)[d%n]*np.exp(1j*np.pi*d/n) for v in (1/(2*om),om/2)]
                half=entropy(x[:width,:width],p[:width,:width])-entropy(x,p)/2
                result+=8*ww*wt*t*half/(2*np.pi*gap)**2
    return float(result)


def run():
    cal=[dict(width=w,gap=g,eta=plane(w,g)) for w,g in [(2,4),(4,4),(8,4),(8,8)]]
    eta=cal[1]["eta"]
    shape=2*np.pi*quad(lambda y:y*y*(1-y*y)*np.sinc(y/np.pi),0,1)[0]
    stress=2*np.pi*shape
    data=[]
    for n in (8,16,32,64,256):
        for axis in (np.array([1,0,0]),np.array([1,1,0]),np.array([0,0,1])):
            obs=measure(n,axis,brute=n==8)
            samples=[]
            for spring,vertices in [(.25,(.25,.25)),(.5,(.25,.25)),(.25,(.125,.375)),(.25,(.125,.125))]:
                for species,vertex in enumerate(vertices):
                    rod_vertex=np.mean(vertices)
                    transfer=obs["curvature_ratio_per_vertices"]*rod_vertex*vertex/spring
                    samples.append(dict(spring=spring,vertices=vertices,species=species,curvature_over_energy=transfer,
                                        Z_from_curvature=transfer/4,eta_Z=eta*transfer/4,
                                        area_at_fixed_modular_quadrature=-shape*transfer/2,
                                        continuum_stress_comparator_defect=stress-eta*shape*transfer/2))
            obs["models"]=samples
            data.append(obs)
    return dict(physical_site_volume=4,vacuum_site_energy_checks=physical_vacuum(),flat_planes=cal,
                fixed_integrated_stress=stress,orientations=data)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        output=run()
    (HERE/"energy.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")
