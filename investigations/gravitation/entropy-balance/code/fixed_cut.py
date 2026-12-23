"""Fixed-volume entropy test on one material ball in the affine gain sector."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.special import roots_legendre, xlogy
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "../emergent-geometry/state-dependence" / "code"))
from bcc_states import thermal_and_vacuum
sys.path.insert(0, str(ROOT.parent / "../emergent-geometry/curved-geometry" / "code"))
from local_tomography import E, rod_gram

RADIUS = 1.0
GAUSS_X, GAUSS_W = roots_legendre(64)
X = RADIUS * GAUSS_X
DX = RADIUS * GAUSS_W
CROSS_AREA = np.pi * (RADIUS**2 - X**2)
VOLUME = 4*np.pi*RADIUS**3/3
REFERENCE = .12
GAIN = .25


def geometry(b):
    def volume(a):
        return np.dot(DX, CROSS_AREA/(a+b*X)**3)
    a = brentq(lambda a: volume(a)-VOLUME, .8, 1.2, xtol=1e-15)
    j = a+b*X
    derivative_weight = DX*CROSS_AREA/j**4
    da = -np.dot(derivative_weight,X)/sum(derivative_weight)
    area = 4*np.pi*RADIUS**2/(a*a-(b*RADIUS)**2)
    iw = np.dot(DX, np.pi*(RADIUS**2-X**2)**2/(4*RADIUS*j**4))
    darea = -8*np.pi*RADIUS**2*(a*da-b*RADIUS**2)/(a*a-(b*RADIUS)**2)**2
    return dict(b=b, intercept=a, proper_volume=volume(a), area=area, scalar=-6*b*b,
                d_intercept_db=da, d_volume_db=-3*np.dot(derivative_weight,da+X),
                d_area_db=darea, d_scalar_db=-12*b, integral_w=iw, minus_half_weighted_dR_db=6*b*iw,
                proper_center_x=-b*RADIUS**2/(a+np.sqrt(a*a-(b*RADIUS)**2)),
                proper_radius=RADIUS/a if b==0 else np.arctanh(b*RADIUS/a)/b)


def native_volume_check(period):
    spacing=8/period
    reach=int(np.ceil(RADIUS/spacing))
    sites=np.array([p for p in product(range(-reach,reach+1),repeat=3)
                    if p[0]%2==p[1]%2==p[2]%2 and spacing**2*np.dot(p,p)<RADIUS**2])
    site_set=set(map(tuple,sites))
    neighbors=list(product((-1,1),repeat=3))
    cut=sum(tuple(p+offset) not in site_set for p in sites for offset in neighbors)
    target=4*spacing**3*len(sites)
    def vol(a,b):
        values, counts=np.unique(sites[:,0],return_counts=True)
        weights=np.array([np.sqrt(np.linalg.det(rod_gram(a+b*spacing*(v+E[:,0]/2)))) for v in values])
        return 4*spacing**3*np.dot(counts,weights)
    rows=[]
    for b in (0.,.08,.12,.16):
        a=brentq(lambda a:vol(a,b)-target,.8,1.2,xtol=1e-15)
        rows.append(dict(b=b,intercept_for_finite_volume=a,occupied_cell_volume=vol(a,b)))
    cov,_=thermal_and_vacuum(period,sites,1.)
    occupation=np.clip(eigvalsh(cov),0.,1.)
    entropy=-sum(xlogy(occupation,occupation)+xlogy(1-occupation,1-occupation))
    return dict(period=period, spacing=spacing,sites=len(sites), cross_bonds=cut, full_cell_volume_flat=target,
                fixed_fermion_entropy=float(entropy), sharp_entropy_in_nats_per_cut=np.log(32*257),
                illustrative_sharp_D=32*257, fixed_total_entropy=float(entropy+cut*np.log(32*257)), rows=rows)


def rotor_moments(inertia):
    spread=np.sqrt(inertia)
    k=np.arange(-int(10*spread),int(10*spread)+1)
    f=np.exp(-k**2/(4*spread**2))
    f/=np.linalg.norm(f)
    return k,f,np.dot(f[1:],f[:-1]),np.dot(f[2:],f[:-2])


def phase_for_onset(target, first, second):
    # Solve the native spin-averaged squared onset E[(1+g cos theta)^2]=target^2.
    p=2*GAIN*first
    q=target**2-1-GAIN**2*(1-second)/2
    z=2*q/(p+np.sqrt(p*p+4*GAIN**2*second*q))
    if np.max(abs(z))>=1:
        raise ValueError("Target outside invertible phase interval")
    return np.arccos(z)


def rotor_check(inertia):
    k,f,first,second=rotor_moments(inertia)
    b=REFERENCE
    a=geometry(b)["intercept"]
    target=a+b*np.array([-1.,0.,.5,1.])
    phases=phase_for_onset(target,first,second)
    waves=f[None,:]*np.exp(-1j*phases[:,None]*k[None,:])
    cos_mean=np.einsum("ij,ij->i",waves[:,1:].conj(),waves[:,:-1]).real
    cos_2mean=np.einsum("ij,ij->i",waves[:,2:].conj(),waves[:,:-2]).real
    onset=np.sqrt(1+2*GAIN*cos_mean+GAIN**2*(1+cos_2mean)/2)
    exterior=f[None,:]*np.exp(-1j*(np.pi-phases[:,None])*k[None,:])
    exterior_cos=np.einsum("ij,ij->i",exterior[:,1:].conj(),exterior[:,:-1]).real
    pair_sum_error=float(np.max(abs(GAIN*(cos_mean+exterior_cos))))
    assert pair_sum_error<1e-13
    pair_entropies=-np.sum(xlogy(abs(waves)**2,abs(waves)**2),axis=1)
    variances=(1+cos_2mean)/2-cos_mean**2
    assert np.max(abs(onset-target))<1e-13 and np.ptp(pair_entropies)<1e-13
    return dict(inertia=inertia, mean_relative_momentum=float(k@(f*f)),
                pair_kinetic_energy=float((k*k)@(f*f)/(2*inertia)),
                finite_rotor_single_end_entropy_nats=pair_entropies.tolist(),
                max_gain_onset_error=float(np.max(abs(onset-target))),
                max_translated_pair_mean_gain_sum_error=pair_sum_error,
                max_rms_gain_fluctuation=float(GAIN*np.sqrt(max(variances))),
                phases=phases.tolist())


def phase_tangent():
    # In this second variant a common initial phase is the *only* varied phase.
    # A constant bias in the fixed amplitude pattern enforces dV/dphase=0 once.
    beta=.10
    phi=np.pi/4
    def integral(kappa):
        y=kappa+X
        return np.dot(DX,CROSS_AREA*y/(1+beta*y)**4)
    kappa=brentq(integral,-.5,.5,xtol=1e-15)
    slope_amplitude=beta/np.cos(phi)
    beta_prime=-slope_amplitude*np.sin(phi)
    a=1+beta*kappa
    vol=np.dot(DX,CROSS_AREA/(a+beta*X)**3)
    iw=np.dot(DX,np.pi*(RADIUS**2-X**2)**2/(4*RADIUS*(a+beta*X)**4))
    return dict(phase=phi,bias=kappa,slope=beta,drive_slope=slope_amplitude,
                volume=vol,volume_derivative=-3*beta_prime*integral(kappa),
                scalar_derivative=-12*beta*beta_prime, geometric_response_per_eta=6*beta*beta_prime*iw,
                max_abs_amplitude_in_ball=slope_amplitude*(RADIUS+abs(kappa))/GAIN)


def main():
    rows=[geometry(b) for b in (-.16,0.,.08,.12,.16)]
    h=1e-5
    area_slope=(geometry(REFERENCE+h)["area"]-geometry(REFERENCE-h)["area"])/(2*h)
    ref=geometry(REFERENCE)
    np.testing.assert_allclose(area_slope,ref["minus_half_weighted_dR_db"],rtol=2e-8)
    for row in rows:
        np.testing.assert_allclose(row["proper_volume"],VOLUME,rtol=5e-15)
        np.testing.assert_allclose(row["d_area_db"],row["minus_half_weighted_dR_db"],atol=2e-14)
    with threadpool_limits(limits=1):
        native=[native_volume_check(p) for p in (24,32,48)]
    out=dict(radius=RADIUS,target_volume=VOLUME,geometry=rows,
             independent_area_difference_slope=area_slope,
             measured_entropy_difference_for_fixed_cut=0.,
             native=native, common_phase_tangent=phase_tangent(),
             phase_only_rotors=[rotor_check(i) for i in (4,16,64,256,1024)])
    dest=ROOT/"results"/"fixed_cut.json"
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(dict(reference=ref,phase=out["common_phase_tangent"],
                          native=[(r["period"],r["sites"],r["cross_bonds"]) for r in native]),indent=2))


if __name__=="__main__":
    main()
