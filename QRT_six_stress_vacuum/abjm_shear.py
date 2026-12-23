"""Local six-rotation holdout in the large-N ABJM holographic vacuum (units L=hbar=1)."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from threadpoolctl import threadpool_limits


ROOT=Path(__file__).resolve().parent
I=np.eye(3)
AXES=np.array([[1.,0,0],[0,1.,0],[0,0,1.],[1.,1.,0],[1.,0,1.],[0,1.,1.]])
AXES/=np.linalg.norm(AXES,axis=1)[:,None]
SCREENS=np.vstack([AXES,np.array([1.,-2.,3.])/np.sqrt(14),np.array([-2.,1.,1.])/np.sqrt(6)])
EDGES=np.vstack([I,I[0]+I[1],I[0]+I[2],I[1]+I[2]])


def vacuum():
    # The two branches are evaluated independently; no response data enter either.
    rank=2**84
    level=1
    fermi_hbar=2*np.pi*level
    diamond_coefficient=8/(2*np.pi*fermi_hbar)
    free_energy=2*rank**1.5/(3*np.sqrt(diamond_coefficient))
    eta=free_energy/(2*np.pi)
    sphere_radius=2.
    planck=sphere_radius/(32*np.pi**2*rank*level)**(1/6)
    newton_11=(2*np.pi)**8*planck**9/(16*np.pi)
    volume_7=np.pi**4*sphere_radius**7/(3*level)
    kappa2=8*np.pi*newton_11/volume_7
    def fermi_volume(energy):
        qmax=2*np.arccosh(np.exp(energy)/4)
        def upper(q):
            arg=np.exp(energy)/(4*np.cosh(q/2))
            return 2*np.arccosh(max(1.,arg))
        return 4*quad(upper,0,qmax,epsabs=1e-8)[0]
    convergence=[dict(energy=e,volume_over_diamond=fermi_volume(e)/(8*e**2)) for e in (8,16,32,64)]
    return dict(rank=str(rank),cs_level=level,L=1.,planck11_over_L=planck,
                round_sphere_F=free_energy,eta_boundary=eta,kappa2_flux=kappa2,
                normalized_product=eta*kappa2/(2*np.pi),fermi_phase_volume=convergence)


def frame(axis):
    other=I[np.argmin(abs(I@axis))]
    x=np.cross(axis,other)
    x/=np.linalg.norm(x)
    return np.array([x,np.cross(axis,x),axis])


def angular_nodes(axis,half=False,order=12):
    z,w=leggauss(order)
    if half:
        z=(z+1)/2
        w=w/2
    azimuth=np.arange(24)*2*np.pi/24
    cosine=np.repeat(z,24)
    phi=np.tile(azimuth,len(z))
    modes=np.stack([np.sqrt(1-cosine**2)*np.cos(phi),
                    np.sqrt(1-cosine**2)*np.sin(phi),cosine],axis=1)@frame(axis)
    weight=np.repeat(w,24)/24/(1 if half else 2)
    return modes,weight


def source_stress(axis,omega):
    # Symmetric, minimally coupled scalar kinetic stress evaluated from the actual pair modes.
    modes,w=angular_nodes(I[2])
    pump=(15*(modes@axis)**2-3)/2
    p=(omega/2)*np.column_stack([np.ones(len(w)),modes])
    q=p.copy()
    q[:,1:]*=-1
    metric=np.diag([-1.,1.,1.,1.])
    dot=np.einsum("bi,ij,bj->b",p,metric,q)
    tensor=-(p[:,:,None]*q[:,None,:]+q[:,:,None]*p[:,None,:])/2+dot[:,None,None]*metric/2
    return np.einsum("b,bij->ij",pump*w,tensor)


def null_spectrum_integrals():
    # z=tanh(t) removes logarithmic endpoint oscillations of Rindler modes.
    x,wx=leggauss(340)
    t,weights=leggauss(520)
    sigma=(x+1)*6
    ws=wx*6
    t=t*13
    weights=weights*13/(2*np.cosh(t)**2)
    fourier=np.cos(2*sigma[:,None]*t)
    prefactor=-2*np.pi*ws*sigma/np.sinh(np.pi*sigma)
    p2=(3*np.tanh(t)**2-1)/2
    return float(prefactor@(fourier@weights)),float(prefactor@(fourier@(weights*p2)))


def linearized_wave(stress,omega,kappa2):
    metric=np.diag([-1.,1.,1.,1.])
    trace_reversed=-2*kappa2*stress/omega**2
    # A time-coordinate transformation removes h00 on these homogeneous modes.
    return (trace_reversed-metric*np.trace(metric@trace_reversed)/2)[1:,1:]


def price_gram(strain,mass,speed):
    # Independent momentum cell sampling of fixed-energy counterpropagating KK beams.
    # price is the mean phase splitting probability, conditioned only on the native
    # on-shell preparation (all proposed communication tasks are counted).
    energy=mass/np.sqrt(1-speed**2)
    flat_p=np.sqrt(energy**2-mass**2)
    threshold_half_span=10*flat_p
    lengths=[]
    for edge in EDGES:
        directions,w=angular_nodes(edge/np.linalg.norm(edge),half=True)
        response=np.einsum("bi,ij,bj->b",directions,strain,directions)
        dot=abs(directions@edge)
        flat_phase=flat_p*dot/threshold_half_span
        price=w@flat_phase
        # Differentiate p^2 dp δ(E-E*) and the fringe covector at the flat reference.
        # Both factors change; the angular distribution is normalized on the shell.
        slope=w@(flat_phase*2*response)-price*(w@(1.5*response))
        lengths.append(2*np.dot(edge,edge)*slope/price)
    gram=np.diag(lengths[:3])
    for index,(i,j) in enumerate(((0,1),(0,2),(1,2)),3):
        gram[i,j]=gram[j,i]=(lengths[index]-lengths[i]-lengths[j])/2
    return gram


def from_directional(diag):
    t=np.diag(diag[:3])
    for k,(i,j) in enumerate(((0,1),(0,2),(1,2)),3):
        t[i,j]=t[j,i]=diag[k]-(diag[i]+diag[j])/2
    return t


def flat_components(t):
    return np.r_[np.diag(t),np.sqrt(2)*t[0,1],np.sqrt(2)*t[0,2],np.sqrt(2)*t[1,2]]


def main():
    calibration=vacuum()
    eta=calibration["eta_boundary"]
    kappa2=calibration["kappa2_flux"]
    b0,b2=null_spectrum_integrals()
    spectral=[]; packets=[]
    shear_angles=[]
    y_screen=None
    for omega in (32.,64.,96.):
        native=[]; priced=[]; grams=[]
        for axis in AXES:
            stress4=source_stress(axis,omega)
            stress=stress4[1:,1:]
            h=linearized_wave(stress4,omega,kappa2)
            gram=price_gram(h,2048/2,.5)
            swap_gram=price_gram(h,3072/2,.68)
            row=[]
            for n in SCREENS:
                e=frame(n)[:2]
                distortion=e@gram@e.T/2
                area=np.trace(distortion)
                cosine=axis@n
                c=b0+5*(3*cosine**2-1)*b2/2
                row.append(dict(ray=n.tolist(),completion=c,
                                eta_times_area=float(eta*area),
                                completion_from_null_stress=float(2*np.pi*(n@stress@n)/omega**2),
                                screen_distortion=(distortion/kappa2).tolist()))
            stress_from_rods=from_directional([omega**2*r["eta_times_area"]/(2*np.pi) for r in row[:6]])
            native.append(stress);priced.append(stress_from_rods)
            grams.append(gram)
            spectral.append(dict(omega=omega,axis=axis.tolist(),stress=stress.tolist(),
                                 price_gram_per_kappa2=(gram/kappa2).tolist(),
                                 second_clock_gram_per_kappa2=(swap_gram/kappa2).tolist(),
                                 inferred_stress=stress_from_rods.tolist(),readings=row))
        for label,coeff in [("rotated_source",np.array([0.,0.,0.,0.,1.,0.])),
                            ("pure_xz_shear",np.array([-.5,0.,-.5,0.,1.,0.])),
                            ("mixed",np.array([.21,-.38,.56,.61,-.92,.34]))]:
            t=np.einsum("i,ijk->jk",coeff,native)
            reconstructed=np.einsum("i,ijk->jk",coeff,priced)
            packets.append(dict(omega=omega,name=label,coefficients=coeff.tolist(),
                                stress=t.tolist(),stress_from_prices=reconstructed.tolist(),
                                relative_error=float(np.linalg.norm(t-reconstructed)/np.linalg.norm(t))))
            if omega==64 and label=="pure_xz_shear":
                gram=np.einsum("i,ijk->jk",coeff,grams)
                plane=I[[0,2]]
                y_screen=plane@gram@plane.T/(2*kappa2)
                for degrees in np.linspace(-90,90,25):
                    theta=np.deg2rad(degrees)
                    n=np.array([np.cos(theta),0.,np.sin(theta)])
                    e=frame(n)[:2]
                    c=float(coeff@(b0+5*(3*(AXES@n)**2-1)*b2/2))
                    shear_angles.append(dict(degrees=float(degrees),completion=c,
                                             eta_times_area=float(eta*np.trace(e@gram@e.T)/2)))
    errors=np.array([abs(meas["completion"]-meas["eta_times_area"]) for r in spectral for meas in r["readings"]])
    price_errors=[np.linalg.norm(np.array(r["stress"])-r["inferred_stress"])/np.linalg.norm(r["stress"]) for r in spectral]
    clock_errors=[np.max(abs(np.array(r["price_gram_per_kappa2"])-r["second_clock_gram_per_kappa2"])) for r in spectral]
    matrix=np.array([flat_components(np.array(r["stress"])) for r in spectral[:6]])
    singular=np.linalg.svd(matrix,compute_uv=False)
    assert singular[-1]>0.1
    assert max(errors)<1e-8 and max(price_errors)<2e-11 and max(clock_errors)<1e-12
    result=dict(calibration=calibration,hierarchy=dict(frequencies=[32,64,96],probe_J=[2048,3072]),
                rank_singular_values_at_first_frequency=singular.tolist(),
                max_abs_entropy_area_error=float(max(errors)),max_relative_stress_error=float(max(price_errors)),
                max_clock_difference_in_kappa2_units=float(max(clock_errors)),
                rotations=spectral,superpositions=packets,pure_shear_angles=shear_angles,
                pure_shear_y_screen_per_kappa2=y_screen.tolist())
    (ROOT/"abjm_shear.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("vacuum product",calibration["normalized_product"],"rank",singular,
          "entropy vs area",max(errors),"stress",max(price_errors),"clock difference",max(clock_errors))


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
