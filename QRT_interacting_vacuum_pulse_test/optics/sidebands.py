"""Massive-probe sideband spectroscopy in one derivative-coupled scalar vacuum."""
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import leggauss


ROOT=Path(__file__).resolve().parent
MASS=1.
PROBE=24.
HEAVY=512.
COUPLING=1/512
KAPPA=(COUPLING/HEAVY)**2
I=np.eye(3)
AXES=np.vstack((I,(I[0]+I[1])/np.sqrt(2),(I[0]+I[2])/np.sqrt(2),(I[1]+I[2])/np.sqrt(2)))
SOURCES=np.concatenate((np.einsum("ni,nj->nij",AXES,AXES),
                         [I/3,(np.outer(I[0],I[2])+np.outer(I[2],I[0]))/2]))
LABELS=["xx","yy","zz","(x+y)/sqrt2","(x+z)/sqrt2","(y+z)/sqrt2","trace/3","xz shear"]
RAYS=np.vstack((AXES,(I[0]-I[2])/np.sqrt(2),np.array([1,-2,3])/np.sqrt(14)))


def sphere(order=14):
    z,w=leggauss(order)
    azimuth=np.arange(2*order)*np.pi/order
    z,phi=np.broadcast_arrays(z[:,None],azimuth)
    shape=np.sqrt(1-z*z)
    return np.array([shape*np.cos(phi),shape*np.sin(phi),z]).reshape(3,-1).T,np.repeat(w,2*order)/(4*order)


def transverse(n):
    # Orthogonal translation fields of the homogeneous reference congruence.
    a=np.cross(n,I[np.argmin(abs(n))])
    a=a/np.linalg.norm(a)
    return a,np.cross(n,a)


def shell(omega,radius_ratio,branch,order=14):
    E=omega/2
    r=np.sqrt(E**2-MASS**2)
    unit,weight=sphere(order)
    p=r*unit
    q_ij=2*np.einsum("pi,pj->pij",p,p)
    stress=q_ij-2*E*E*I
    source=weight[None,:]*np.einsum("sij,pij->sp",SOURCES,stress)
    q0=-2*E*E*source.sum(axis=1)
    metric=np.einsum("sp,pij->sij",source,q_ij)  # spatial strain divided by kappa
    t=np.einsum("sp,pij->sij",source,stress)
    step=radius_ratio*PROBE

    def transfer(momentum,full,side=branch):
        # Independent exchange via both possible time-ordered assignments of p and q.
        # Return [M^2+|k|^2−(l0+sign*omega)^2] delta chi / (incoming chi*kappa).
        energy=np.sqrt(PROBE**2+momentum@momentum)
        outgoing=energy+side*omega
        kdot=p@momentum
        product=[]
        for sign in (-1,1):
            incoming_dot=side*(E*energy-sign*kdot)
            outgoing_dot=side*(E*outgoing+sign*kdot)
            intermediate_sq=PROBE**2+MASS**2+2*incoming_dot
            form=HEAVY**2/(HEAVY**2-intermediate_sq) if full else 1.
            product.append(-incoming_dot*outgoing_dot*form)
        return source@(product[0]+product[1])

    def reconstruct(full):
        lapse=transfer(np.zeros(3),full)/(PROBE*(PROBE+branch*omega))
        energy=np.sqrt(PROBE**2+step**2)
        def length_slope(x):
            return (transfer(step*x,full)-energy*(energy+branch*omega)*lapse)/step**2
        l=np.array([length_slope(v) for v in AXES]).T
        strain=np.array([np.diag(row[:3]) for row in l])
        for col,(i,j) in enumerate(((0,1),(0,2),(1,2)),3):
            strain[:,i,j]=strain[:,j,i]=l[:,col]-(l[:,i]+l[:,j])/2
        # Direct aperture readings along two independent transverse tangents on each ray.
        areas=[]
        for n in RAYS:
            a,b=transverse(n)
            areas.append((length_slope(a)+length_slope(b))/2)
        return lapse,strain,np.array(areas).T

    z0,h0,d0=reconstruct(False)
    z,h,d=reconstruct(True)
    expected=(np.trace(metric,axis1=1,axis2=2)[:,None]-np.einsum("ni,sij,nj->sn",RAYS,metric,RAYS))/2
    rel=lambda x,y:float(np.linalg.norm(x-y)/np.linalg.norm(y))
    assert rel(z0,q0)<1.e-12 and rel(h0,metric)<1.e-12
    assert rel(d0,expected)<1.e-12 and rel(h,metric)<.025
    # Use the independent stress only after the probe reconstruction.
    shear_index=7
    g=metric[shear_index,0,2]/t[shear_index,0,2]
    scalar=np.trace(metric[6])/np.trace(t[6])
    assert abs(g-1)<1e-12 and abs(scalar+r*r/(3*E*E-r*r))<1.e-12
    modular=2*np.pi*np.einsum("ni,sij,nj->sn",RAYS,t,RAYS)/omega**2
    # A shear-only no-free-parameter sign witness on the two tilted screens.
    assert np.sign(d[shear_index,4])==-np.sign(modular[shear_index,4])
    assert np.sign(d[shear_index,6])==-np.sign(modular[shear_index,6])
    # A second, deliberately uncorrected, experiment uses the local crest frequency of the
    # transmitted massive beam during a real cos(omega*t) pulse. Take the derivative at its crest.
    def frequency_change(momentum):
        energy=np.sqrt(PROBE**2+momentum@momentum)
        def amplitude(branch):
            denominator=energy**2-(energy+branch*omega)**2
            return transfer(momentum,True,branch)/(2*denominator)
        return -omega*(amplitude(-1)-amplitude(1))
    clock_lapse=-2*frequency_change(np.zeros(3))/PROBE
    test_energy=np.sqrt(PROBE**2+step**2)
    def optical_length(x):
        return (-2*test_energy*frequency_change(step*x)-clock_lapse*test_energy**2)/step**2
    fringe_area=np.stack([(optical_length(a)+optical_length(b))/2 for a,b in map(transverse,RAYS)],axis=1)
    assert rel(fringe_area,expected)<.03
    result=dict(omega=omega,k_over_probe_mass=radius_ratio,frequency_sideband=branch,
                relative_local_limit_error=rel(d0,expected),finite_mediator_area_difference=rel(d,expected),
                finite_mediator_strain_difference=rel(h,metric),
                raw_crest_area_difference=rel(fringe_area,expected),spin0_over_spin2=scalar/g,
                eta_trace_over_eta_shear=(3*E*E-r*r)/(2*r*r),eta_shear=-4*np.pi/(KAPPA*omega**2),
                shear_response=[dict(ray=RAYS[n].tolist(),modular=modular[7,n],area=KAPPA*d[7,n],
                                     raw_crest_area=KAPPA*fringe_area[7,n],
                                     local_area=KAPPA*expected[7,n]) for n in (4,6)])
    if radius_ratio==.55 and branch==1:
        result.update(lapse_z_over_kappa=z.tolist(),measured_strain_over_kappa=h.tolist(),
                      local_strain_over_kappa=metric.tolist(),measured_area_over_kappa=d.tolist(),
                      modular=modular.tolist(),stress=t.tolist(),local_area_over_kappa=expected.tolist(),
                      source_singular_values=np.linalg.svd(t[:6].reshape(6,9),compute_uv=False).tolist())
    return result


if __name__=="__main__":
    rows=[shell(omega,k,branch) for omega in (2.6,3.2,3.6) for k in (.35,.55,.85) for branch in (-1,1)]
    fine=shell(3.2,.55,1,26)
    difference=np.max(abs(np.array(fine["measured_area_over_kappa"])-
                          next(x for x in rows if x["omega"]==3.2 and "measured_area_over_kappa" in x)["measured_area_over_kappa"]))
    assert difference<1.e-10
    record=dict(units="per pair shell, angular dOmega/(4pi), hbar=c=1, real pair matrix element",
                matter_mass=MASS,probe_mass=PROBE,mediator_mass=HEAVY,
                dimensionful_transition_coupling=COUPLING,kappa=KAPPA,
                sources=LABELS,rays=RAYS.tolist(),quadrature_change=float(difference),cases=rows)
    (ROOT/"sidebands.json").write_text(json.dumps(record,indent=2)+"\n")
    print("max finite-exchange difference",max(x["finite_mediator_area_difference"] for x in rows))
    print("representative",[x for x in rows if x["omega"]==3.2 and x["k_over_probe_mass"]==.55 and x["frequency_sideband"]==-1][0])
