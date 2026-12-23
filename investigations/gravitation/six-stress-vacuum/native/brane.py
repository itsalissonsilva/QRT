"""Independent scalar covariance, current, and transverse service calculations in a branon vacuum."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad


I=np.eye(3)
TENSION=10.**4
OMEGAS=(.5,1.)
AXES=np.array([[1.,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]])
AXES/=np.linalg.norm(AXES,axis=1)[:,None]
SCREENS=np.vstack([AXES,np.array([2,-1,3])/np.sqrt(14)])


def frame(n):
    seed=I[np.argmin(abs(n))]
    e=seed-n*(n@seed)
    e/=np.linalg.norm(e)
    return np.stack([e,np.cross(n,e),n])


def solid_angle(n,order=12,hemispheres=False):
    z,w=leggauss(order)
    if hemispheres:
        z=np.r_[(z-1)/2,(z+1)/2]
        w=np.r_[w/2,w/2]
    az=np.arange(20)*2*np.pi/20
    xy=np.sqrt(1-z*z)[:,None]
    x=np.broadcast_to(z[:,None],(len(z),len(az)))
    rel=np.stack([xy*np.cos(az),xy*np.sin(az),x],axis=2).reshape(-1,3)
    return rel@frame(n),np.repeat(w/(2*len(az)),len(az))


def native(u,omega):
    directions,weights=solid_angle(u)
    weights*=1.5*(5*(directions@u)**2-1)
    p=omega/2
    first=np.column_stack([np.full(len(weights),-p),p*directions])
    second=np.column_stack([np.full(len(weights),-p),-p*directions])
    C=-(first.T*weights)@second
    C=(C+C.T)/2
    mink=np.diag([-1.,1.,1.,1.])
    T=C-mink*np.sum(mink*C)/2
    return C,T


def vacuum_rindler(u,n,omega):
    # Azimuthally averaged local pair amplitude in the observed pencil.
    p2=lambda z:(3*z*z-1)/2
    def integrand(z):
        angular=1+5*p2(z)*p2(n@u)
        logr=np.log1p(z)-np.log1p(-z)
        def kernel(s):
            return 1/np.pi if s==0 else s/np.sinh(np.pi*s)
        integral=quad(kernel,0.,12.,weight="cos",wvar=logr,epsabs=4e-13)[0]
        return -np.pi*angular*integral
    return quad(integrand,-1.,1.,epsabs=2e-11)[0]


PILOT=3.
WINDOW=12.
PRICE_QUAD=[solid_angle(n,order=10,hemispheres=True) for n in AXES]


def price_gram(h):
    # The inverse probe symbol determines the physical momentum ellipsoid.
    # Isotropic local two-body emission fixes the measure on that mass shell.
    eig,V=np.linalg.eigh(np.linalg.inv(h))
    momenta=PILOT*(V/np.sqrt(eig))@V.T
    l2=[]
    for n,(rays,weights) in zip(AXES,PRICE_QUAD):
        phase=2*(rays@momenta)@n
        split_probability=weights@abs(phase)/(2*WINDOW)
        flat_unit=PILOT/(2*WINDOW)
        l2.append((split_probability/flat_unit)**2)
    reconstructed=np.diag(l2[:3])
    for index,(i,j) in enumerate([(0,1),(0,2),(1,2)]):
        reconstructed[i,j]=reconstructed[j,i]=l2[3+index]-(l2[i]+l2[j])/2
    return reconstructed


def pack(A):
    return np.r_[np.diag(A),np.sqrt(2)*A[0,1],np.sqrt(2)*A[0,2],np.sqrt(2)*A[1,2]]


def main():
    eta=-4*np.pi*TENSION/OMEGAS[0]**2
    rows=[]
    for omega in OMEGAS:
        runs=[]
        stresses=[]
        for u in AXES:
            C,T=native(u,omega)
            stresses.append(pack(T[1:,1:]))
            dh=C[1:,1:]/TENSION
            # A linear estimator scales up the tiny strain before differencing.
            # The sampled metric changes by only 1e-4 in each direction.
            step=1e-4/np.linalg.norm(dh)
            hp,hm=[price_gram(I+sign*step*dh) for sign in (1,-1)]
            recovered=(hp-hm)/(2*step)
            readings=[]
            for n in SCREENS:
                E=frame(n)[:2]
                gram=E@recovered@E.T
                d=(np.sqrt(np.linalg.det(E@hp@E.T))-np.sqrt(np.linalg.det(E@hm@E.T)))/(2*step)
                k=np.r_[1.,n]
                c=vacuum_rindler(u,n,omega)
                c_native=2*np.pi*k@T@k/omega**2
                assert abs(c-c_native)<1e-9
                readings.append(dict(ray=n.tolist(),screen_strain=gram.tolist(),priced_area=d,
                                     statistical=c,ordinary_null_stress=float(k@T@k),
                                     fixed_prediction=eta*d))
            runs.append(dict(axis=u.tolist(),stress=T.tolist(),price_strain=recovered.tolist(),
                             strain_error=float(np.max(abs(recovered-dh))),readings=readings))
        singular=np.linalg.svd(stresses,compute_uv=False)
        assert singular[-1]>0.1*singular[0]
        all_r=[r for trial in runs for r in trial["readings"]]
        data=np.array([r["statistical"] for r in all_r])
        pred=np.array([r["fixed_prediction"] for r in all_r])
        rel=float(np.linalg.norm(data-pred)/np.linalg.norm(data))
        target=(omega/OMEGAS[0])**2-1
        assert abs(rel-target)<5e-8
        rows.append(dict(omega=omega,stresses_singular=singular.tolist(),fixed_eta_relative_defect=rel,runs=runs))
    record=dict(tension=TENSION,vacuum_signed_eta_at_reference_frequency=eta,
                units="hbar=c=1; pair phi-squared amplitude=1",frequencies=rows)
    Path(__file__).with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print([(r["omega"],r["fixed_eta_relative_defect"]) for r in rows])


if __name__=="__main__":
    main()
