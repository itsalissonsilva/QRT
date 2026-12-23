"""Compare bare energy and charge-subtracted stress in the same half-filled docking vacuum."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import spherical_jn
from threadpoolctl import threadpool_limits

from dirac import frames


def make_band(length):
    positions=np.indices((length,)*3).reshape(3,-1).T
    h=np.zeros((len(positions),len(positions)))
    for i,point in enumerate(positions):
        for axis in range(3):
            tip=point.copy()
            tip[axis]+=1
            sign=(-1)**int(sum(point[:axis]))
            if tip[axis]==length:
                sign=-sign
                tip[axis]=0
            j=np.ravel_multi_index(tip,(length,)*3)
            h[i,j]=h[j,i]=-sign
    return positions,h


def areas(field, center, radius):
    length=field.shape[0]
    axes=np.meshgrid(*([np.fft.fftfreq(length)*2*np.pi]*3),indexing="ij")
    k=np.sqrt(sum(x*x for x in axes))
    coeff=np.fft.fftn(field)/field.size*np.exp(1j*sum(y*x for y,x in zip(center,axes)))
    z=k*radius
    j0=spherical_jn(0,z)
    j1ratio=np.full_like(z,1/3)
    mask=z>0
    j1ratio[mask]=spherical_jn(1,z[mask])/z[mask]
    surface=4*np.pi*radius**2*np.sum(coeff*j0).real
    volume=4*np.pi*radius**3*np.sum(coeff*j1ratio).real
    # Independently integrate the scalar curvature through the ball.
    nodes,weights=leggauss(32)
    weighted=0
    for r,wr in zip((nodes+1)*radius/2,weights*radius/2):
        scalar_mean=np.sum(-4*k*k*coeff*spherical_jn(0,k*r)).real
        weighted+=wr*4*np.pi*r*r*(radius*radius-r*r)/(2*radius)*scalar_mean
    return float(-2*surface+6*volume/radius),float(-weighted/2)


def run():
    length=12
    pos,h=make_band(length)
    eigen,u=eigh(h,driver="evd")
    filled=eigen<0
    um,up=u[:,filled],u[:,~filled]
    em,ep=eigen[filled],eigen[~filled]
    gaps=ep[:,None]-em
    vertex=(ep[:,None]+em)/2
    fr=frames()
    pa=np.mean(fr["pa"])
    eta=(1-pa)*np.log(2)
    gamma=-(fr["pa"][1]-fr["pa"][0])/(2-pa)
    native_t=.001
    mu=fr["addition_energy"]/(native_t*fr["gain"])
    regs=[]
    for center,radius in [([5,6,6],2.2),([7,5,6],2.7),([6,7,6],3.15)]:
        ids=np.sum((pos-center)**2,axis=1)<radius**2
        c=um[ids]@um[ids].T
        occ,basis=eigh(c)
        k=(basis*(np.log1p(-occ)-np.log(occ)))@basis.T
        regs.append((center,radius,up[ids].T@k@um[ids]))
    rows=[]
    for source in ([5,6,6],[7,7,6],[9,6,7]):
        # A smooth, exactly band-limited periodic modulation of period 12, degree three.
        f=np.prod(((1+np.cos((pos-source)*2*np.pi/length))/2)**3,axis=1)
        matrix=up.T@(f[:,None]*um)
        charge=-matrix/gaps
        stress=charge*vertex
        def local_number(delta):
            return 2*np.sum((up@delta)*um,axis=1)
        n_stress,n_charge=local_number(stress),local_number(charge)
        combined=stress+mu*charge
        j=gamma*(n_stress+mu*n_charge).reshape((length,)*3)
        bounded_j=gamma*(n_stress+n_charge).reshape((length,)*3)
        row=[]
        for center,radius,k in regs:
            modular=2*np.sum(k*stress)
            cross=2*np.sum(k*charge)
            measured=2*np.sum(k*combined)
            area,curvature=areas(j,center,radius)
            bounded_area,bounded_curvature=areas(bounded_j,center,radius)
            if abs(cross)>1e-10 or abs(area-curvature)>1e-8 or abs(measured-modular)>1e-8:
                raise ValueError("Independent symmetry or geometric checks failed.")
            row.append(dict(center=center,radius=radius,modular_stress=modular,modular_charge=cross,
                            modular_bare=measured,completion_bare=-measured,area_bare=area,
                            minus_half_weighted_curvature=curvature,eta_area_bare=eta*area,
                            signed_defect_bare=measured+eta*area,
                            bounded_modular=modular+cross,bounded_completion=-modular-cross,
                            bounded_area=bounded_area,bounded_curvature=bounded_curvature,
                            bounded_eta_area=eta*bounded_area,bounded_defect=modular+cross+eta*bounded_area))
        rows.append(dict(source=source,peak_rod_slope_bare=float(np.max(abs(j))),
                         peak_occupation_slope_stress=float(np.max(abs(n_stress))),regions=row))
    return dict(length=length,t=native_t,addition_energy_in_hopping_units=mu,eta=eta,
                status="Leading projected theory. High-band virtual contacts excluded.",sources=rows)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        results=run()
    output=json.dumps(results,indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_suffix(".json").write_text(output+"\n",encoding="utf-8")
    print(output)
