"""Flat type-II torus: tree worldsheet tidal response, scalar vacuum entropy and KK-fringe prices.

All values in string units, hbar=1. Every table entry is a first source derivative.
The test operates on perturbative field-theory coefficients, not a worldsheet Monte Carlo.
"""
from pathlib import Path
from functools import lru_cache
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from threadpoolctl import threadpool_limits


ROOT=Path(__file__).resolve().parent
GS=.12
ALPHA=1.
RADII=np.full(6,2.)
KAPPA2=np.pi*GS**2*ALPHA**4/np.prod(RADII)
ETA=2*np.pi/KAPPA2
I=np.eye(3)
MKK=1/RADII[2]
RAPIDITY=.70
AXES=np.vstack([I, [1,1,0], [1,0,1], [0,1,1]])
AXES=AXES/np.linalg.norm(AXES,axis=1)[:,None]
LAUNCH=np.vstack([I,[1,2,-.4],[.3,-1,.7],[-.8,.1,1.]])
LAUNCH=LAUNCH/np.linalg.norm(LAUNCH,axis=1)[:,None]


def frame(n):
    e=I[np.argmin(abs(n))]
    e=e-(e@n)*n
    e/=np.linalg.norm(e)
    return np.array([e,np.cross(n,e)])


def pack(T):
    return np.r_[np.diag(T),np.sqrt(2)*T[[0,0,1],[1,2,2]]]


def scalar_pressure(axis,omega,C):
    # Two separate positive-frequency legs in T^munu; mostly plus.
    p=np.r_[omega/2,omega*axis/2]
    q=np.r_[omega/2,-omega*axis/2]
    metric=np.diag([-1.,1.,1.,1.])
    pair=-(np.outer(p,q)+np.outer(q,p))*C
    return pair-metric*np.trace(metric@pair)/2


def smooth_angular_source(axis):
    """Prepare the relative pair through one fixed scalar + quadrupole angular pulse."""
    z,weights=leggauss(8)
    a,b=frame(axis)
    for u,w in zip(z,weights):
        pump=(15*u*u-3)/2
        for phi in np.arange(12)*2*np.pi/12:
            d=u*axis+np.sqrt(1-u*u)*(a*np.cos(phi)+b*np.sin(phi))
            yield d,w*pump/24


def worldsheet_strain(axis,omega,C,sector="shape"):
    # Internal Cartan radii run oppositely. R^10_ij = R^4_ij - sum_a d_i s_a d_j s_a
    # with s_1=-s_2 = kappa_4 * phi/sqrt(2). No spatial stress input.
    momenta=[omega*axis/2,-omega*axis/2]
    one=-C*(np.outer(*momenta)+np.outer(*momenta[::-1]))
    if sector=="shape":
        internal_gradients=2*(KAPPA2/2)*one
    elif sector=="dilaton":
        # Einstein form of the metric+dilaton beta functions, with all R_i in Einstein units.
        # Phi-Phi0=sqrt(2)*kappa_4*canonical_field and Ric_ij=0.5*d_iPhi*d_jPhi.
        internal_gradients=.5*(2*KAPPA2)*one
    else:
        raise ValueError(sector)
    return -2*internal_gradients/omega**2


def single_pair_entropy(axis,n,omega,C):
    plus=omega*(1-n@axis)/2
    minus=omega-plus
    if min(plus,minus)<1e-14*omega:
        # A mode constant on a generator has zero flux; use the smooth packet limit.
        return 0.
    x=np.log(plus/minus)
    def integrand(s):
        return 4*np.pi*s*np.cos(s*x)/np.sinh(np.pi*s)
    integral=quad(integrand,0,18,epsabs=3e-13,limit=250)[0]
    return -C*integral


@lru_cache(maxsize=1)
def rim_spectra():
    z,w=leggauss(28)
    # Equal-frequency opposite momenta. The boost integral depends only on this cosine.
    c=np.array([single_pair_entropy(np.array([np.sqrt(1-v*v),0.,v]),I[2],2.,1.) for v in z])
    return z,w,c


def modular_completion(axis,n,omega,C):
    z,w,spectrum=rim_spectra()
    projection=axis@n
    # Analytic azimuthal integration of the preparation, independent of the boost integral.
    pump=(15*((z*projection)**2+(1-projection**2)*(1-z*z)/2)-3)/2
    return float(C*(w*pump)@spectrum/2)


def rod(d,inverse_metric,clock_mass):
    """Mean billed split binary label from the KK momentum shell.

    Baseline candidate directions are uniform in *coordinate* space. At fixed launch
    energy the physical momentum density is p^2/|dE/dp| from the KK dispersion.
    Hemisphere quadrature has its polar axis along d to remove the absolute-value cusp.
    """
    length=np.linalg.norm(d)
    n=d/length
    a,b=frame(n)
    u,w=leggauss(10)
    u=(u+1)/2
    angles=np.arange(24)*2*np.pi/24
    side=np.outer(np.cos(angles),a)+np.outer(np.sin(angles),b)
    units=(u[:,None,None]*n+np.sqrt(1-u*u)[:,None,None]*side[None,:,:])
    dispersion=np.einsum("...i,ij,...j->...",units,inverse_metric,units)
    energy=clock_mass*np.cosh(RAPIDITY)
    k0=clock_mass*np.sinh(RAPIDITY)
    momentum=k0/np.sqrt(dispersion)
    group_velocity=momentum*dispersion/energy
    dose=momentum**2/group_velocity*w[:,None]
    mean_abs=np.sum(dose*momentum*u[:,None])/dose.sum()
    return 2*mean_abs*length/k0


def price_screen(h,n,step,clock_mass=MKK):
    e,f=frame(n)
    def reconstruct(t):
        inverse=np.linalg.inv(I+t*h)
        a,b,c=[rod(v,inverse,clock_mass)**2 for v in [e,f,e+f]]
        off=(c-a-b)/2
        gram=np.array([[a,off],[off,b]])
        return gram,np.sqrt(np.linalg.det(gram))
    gp,ap=reconstruct(step)
    gm,am=reconstruct(-step)
    return (gp-gm)/(2*step),(ap-am)/(2*step)


def four_point_sources():
    # Nonzero real and imaginary quadratures can be synthesized with a Hermitian pulse.
    return [(u,1.) for u in AXES]


def packet_profile():
    # Smooth compact invariant-frequency envelope; both affine anchors decay at infinity.
    x,w=leggauss(96)
    opening=.010
    omega=.022+opening*x
    measures=w*np.exp(-1/(1-x*x))
    measures/=measures.sum()
    vgrid=np.linspace(-300,300,31)
    directions=[AXES[3],AXES[2]]
    phase=[.25,-.58]
    n=LAUNCH[3]
    T=[sum(weight*scalar_pressure(t,2.,1.) for t,weight in smooth_angular_source(u)) for u in directions]
    H=[sum(weight*worldsheet_strain(t,2.,1.) for t,weight in smooth_angular_source(u)) for u in directions]
    c0=[modular_completion(u,n,2.,1.) for u in directions]
    rows=[]
    for v in vgrid:
        h=np.zeros((3,3))
        c=c_second=stress=0.
        for j,sign in enumerate([1.,-.60]):
            vals=sign*measures*np.cos(omega*v+phase[j])
            h+=H[j]*vals.sum()
            c+=c0[j]*vals.sum()
            c_second-=c0[j]*(vals@omega**2)
            stress+=(n@T[j][1:,1:]@n)*(vals@omega**2)/4
        primary=price_screen(h,n,.015)[1]
        # A primitive two-component charge on untouched circles 4 and 5.
        second_mass=np.hypot(1/RADII[3],1/RADII[4])
        second=price_screen(h,n,.015,second_mass)[1]
        rows.append(dict(v=float(v),completion=float(c),eta_times_area=float(ETA*primary),
                         eta_times_second_clock_area=float(ETA*second),completion_second=float(c_second),
                         local_stress=float(stress)))
    assert max(abs(r["completion_second"]+2*np.pi*r["local_stress"]) for r in rows)<1e-13
    assert max(abs(r["completion"]-r["eta_times_second_clock_area"]) for r in rows)<4e-7
    return rows


def main():
    cases=[]
    ranks=[]
    held=[]
    controls=[]
    tomography=[]
    design=np.array([pack(np.outer(n,n)) for n in LAUNCH])
    eta=ETA
    for omega in [.012,.021,.034]:
        Tlist=[]
        Hlist=[]
        for axis,C in four_point_sources():
            angular=list(smooth_angular_source(axis))
            T=sum(w*scalar_pressure(u,omega,C) for u,w in angular)
            assert np.max(abs(T[0]))<1e-15
            h=sum(w*worldsheet_strain(u,omega,C) for u,w in angular)
            dilaton_h=sum(w*worldsheet_strain(u,omega,C,"dilaton") for u,w in angular)
            assert np.allclose(h,dilaton_h,atol=2e-16,rtol=1e-13)
            Tlist.append(T[1:,1:]); Hlist.append(h)
            projections=[]
            for n in LAUNCH:
                gram,d=price_screen(h,n,.015)
                c=modular_completion(axis,n,omega,C)
                Tkk=n@T[1:,1:]@n
                ricci=omega**2*d
                projections.append(eta*ricci/(2*np.pi))
                cases.append(dict(omega=omega,source_axis=axis.tolist(),launch=n.tolist(),
                                  entropy=c,area=d,eta_times_area=eta*d,
                                  null_stress=Tkk,ricci=ricci,gram=gram.tolist(),
                                  first_law_error=abs(omega**2*c-2*np.pi*Tkk)))
            recovered=np.linalg.solve(design,projections)
            direct=pack(T[1:,1:])
            tomography.append(dict(omega=omega,source_axis=axis.tolist(),ordinary_stress=direct.tolist(),
                                   from_prices=recovered.tolist(),
                                   relative_tensor_error=float(np.linalg.norm(recovered-direct)/np.linalg.norm(direct))))
        vals=np.linalg.svd(np.array([pack(t) for t in Tlist]),compute_uv=False)
        ranks.append(dict(omega=omega,stress_singular_values=(vals/(omega**2/2)).tolist(),
                          price_theory_strain_rank=int(np.linalg.matrix_rank(np.array([pack(h) for h in Hlist])))))
        for weights in [[1.,-1.,0.,0.,0.,0.],[.1,-.2,.3,1.,.2,-.7]]:
            tsum=sum(w*t for w,t in zip(weights,Tlist))
            hsum=sum(w*h for w,h in zip(weights,Hlist))
            for n in LAUNCH[-3:]:
                c=sum(w*modular_completion(axis,n,omega,1.) for w,axis in zip(weights,AXES))
                gram,d=price_screen(hsum,n,.015)
                held.append(dict(omega=omega,weights=weights,launch=n.tolist(),entropy=c,
                                 eta_times_area=eta*d,stress=float(n@tsum@n),
                                 strain=gram.tolist()))
        controls.append(dict(omega=omega,string_parameter=omega**2*ALPHA,
                             ratio_to_KK=omega/MKK))
    err=max(abs(r["entropy"]-r["eta_times_area"]) for r in cases+held)
    stress_err=max(r["first_law_error"] for r in cases)
    assert err<4e-7 and stress_err<2e-13
    assert max(r["relative_tensor_error"] for r in tomography)<1e-7
    for r in ranks:
        assert min(r["stress_singular_values"])>.1 and r["price_theory_strain_rank"]==6
    output=dict(model="tree-level type II compactified on T6, tangent of a squeezed Cartan shape pair",
                additional_matter_sector="10D dilaton pair, same canonical stress and reduced metric beta coefficient",
                gs=GS,alpha_prime=ALPHA,radii=RADII.tolist(),kappa4_squared=KAPPA2,
                eta_from_flat_cone=ETA,shape_amplitude_C=1.,sensitivity_units="hbar=c=alpha_prime=1",
                max_entropy_area_discrepancy=err,max_ward_discrepancy=stress_err,
                rotations=cases,held_out_mixtures=held,ranks=ranks,scale_controls=controls,
                polarizations="smooth signed angular bilinear (15*cos(theta)^2-3)/2",
                component_order=["xx","yy","zz","sqrt(2) xy","sqrt(2) xz","sqrt(2) yz"],
                six_component_tomography=tomography,screen_design_condition=float(np.linalg.cond(design)),
                wavepacket=packet_profile())
    (ROOT/"string_shear.json").write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print("eta",ETA,"rotated comparisons",len(cases),"mixtures",len(held),
          "maximum entropy-area discrepancy",err,"stress",stress_err)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
