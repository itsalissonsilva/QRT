"""Stationary standing flavor coherence and the actual Wilson-control gain tangent."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import spherical_jn
from threadpoolctl import threadpool_limits


ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/"QRT_stationary_relationship_scaling"/"control"))
from critical_control import ALPHA, BETA, GAMMA, SPIN_WEIGHT


def bands(k):
    co=np.cos(k)
    d=np.column_stack((-np.sin(k[:,0])*co[:,1]*co[:,2],-np.sin(k[:,1])*co[:,2]*co[:,0],
                       -np.sin(k[:,2])*co[:,0]*co[:,1],.5*(1-np.prod(co,axis=1))))
    H=np.einsum("ka,aij->kij",d,[*ALPHA,BETA])
    return H,(np.eye(4)-H/np.linalg.norm(d,axis=1)[:,None,None])/2


def microscopic(L,harmonic,direction=(1,1,1)):
    # A primitive BCC Brillouin zone and a twist compatible with x reflection.
    kx=2*np.pi*((np.arange(L)+.5)/L-.5)
    yz=np.pi*((np.arange(L//2)+.5)/(L//2)-.5)
    ky,kz=np.meshgrid(yz,yz,indexing="ij")
    q=harmonic*2*np.pi/L
    count=L*len(yz)**2
    edge=np.array(direction)
    onsite=np.zeros((4,4),complex)
    neighbor=np.zeros_like(onsite)
    # The standing bilinear connects k and its reflected equal-energy partner.
    # Fourier records below retain both branches at the same physical q.
    resonant=[]
    herr=0.
    for x in kx:
        k=np.column_stack((np.full(ky.size,x),ky.ravel(),kz.ravel()))
        H,P=bands(k)
        onsite+=P.sum(axis=0)/count
        neighbor+=np.einsum("k,kij->ij",np.exp(-1j*(k@edge)),P)/count
        if abs(abs(np.angle(np.exp(2j*x)))-q)<1e-10:
            mirror=k.copy()
            mirror[:,0]*=-1
            Hr,Pr=bands(mirror)
            b=P@Pr
            herr=max(herr,np.max(abs(H@b-b@Hr)))
            resonant.append((k,mirror,b))
    PR=np.block([[onsite,neighbor],[neighbor.conj().T,onsite]])
    T=np.trace(PR).real
    V=np.trace(PR@PR).real
    ell=(1-SPIN_WEIGHT)/8
    def gain(z):
        mean=ell*z*T
        return np.sqrt((1+GAMMA*mean)**2+GAMMA**2*(ell**2*(T-z*z*V)+SPIN_WEIGHT**2/2))
    z=brentq(lambda t:gain(t)-1,-1.,1.)
    zp=np.sqrt(1-z*z)
    def rod_tangent(B):
        dmu=2*zp*np.trace(B).real
        dsq=2*z*T*dmu-4*z*zp*np.trace(PR@B).real
        return (2*GAMMA*ell*dmu+GAMMA**2*ell**2*dsq)/(2*gain(z))
    def local_B(start):
        site=np.asarray([start,np.asarray(start)+edge])
        B=np.zeros((2,2,4,4),complex)
        for k,mirror,b in resonant:
            for i,j in np.ndindex(2,2):
                B[i,j]+=np.einsum("k,kij->ij",np.exp(1j*(k@site[i]-mirror@site[j])),b)/count
        B=B.transpose(0,2,1,3).reshape(8,8)
        assert np.max(abs(B-B.conj().T))<3e-13
        return B
    xs=np.arange(0,L//2)
    values=np.array([rod_tangent(local_B([x,x%2,x%2])) for x in xs])
    midpoint_phase=np.cos(q*(xs+.5))
    amplitude=values[0]/midpoint_phase[0]
    assert np.max(abs(values-amplitude*midpoint_phase))<3e-11
    assert herr<3e-12 and abs(amplitude)>1e-4
    return dict(period=L,harmonic=harmonic,q=q,flat_flavor_polarization=z,flat_rms=gain(z),
                gain_cosine_slope=amplitude,uniform_gain_slope=rod_tangent(PR),
                largest_commutator=herr,largest_gain_residual=np.max(abs(values-amplitude*midpoint_phase)),
                sampled_bonds=[dict(midpoint_x=x+.5,gain_tangent=v) for x,v in zip(xs,values)])


def finite_check():
    # One real BCC torus. Compare fixed ball entropies and gain signals of
    # opposite *exact* Slater eigenstates without a continuum approximation.
    L=8
    q=2*np.pi/L
    ks=np.array(np.meshgrid(2*np.pi*((np.arange(L)+.5)/L-.5),
                            np.pi*((np.arange(L//2)+.5)/(L//2)-.5),
                            np.pi*((np.arange(L//2)+.5)/(L//2)-.5),
                            indexing="ij")).reshape(3,-1).T
    H,P=bands(ks)
    # General fixed set of stations, including an entire reference edge.
    coord=np.array([r for r in np.ndindex(7,7,7) if np.linalg.norm(np.array(r)-3)<2.5
                    and (r[0]-3)%2==(r[1]-3)%2==(r[2]-3)%2])-3
    chosen=np.vstack(([0,0,0],[1,1,1],[r for r in coord if tuple(r) not in {(0,0,0),(1,1,1)}]))
    f=np.exp(1j*(chosen@ks.T))/np.sqrt(len(ks))
    idx=np.arange(len(ks)).reshape(L,L//2,L//2)[::-1].ravel()
    active=abs(abs(np.angle(np.exp(2j*ks[:,0])))-q)<1e-10
    b=(P@P[idx])*active[:,None,None]
    v=np.sqrt(np.maximum(0,np.trace(b@b.conj().transpose(0,2,1),axis1=1,axis2=2).real/2))
    eigen=[]
    params=microscopic(L,1)
    z=params["flat_flavor_polarization"]
    Z=np.kron(np.eye(8),[[z,np.sqrt(1-z*z)],[np.sqrt(1-z*z),-z]])
    def project(factors,kernel):
        return np.einsum("rk,sk,kij->risj",f,factors.conj(),kernel,optimize=True).reshape(4*len(f),-1)
    base=project(f,P)
    for theta in (-.04,0.,.04):
        cos=project(f,P*np.cos(2*theta*v)[:,None,None])
        sine=project(f[:,idx],b*(2*theta*np.sinc(2*theta*v/np.pi))[:,None,None])
        blocks=np.array([[.5*(base+cos),.5*sine],[.5*sine,.5*(base-cos)]])
        C=blocks.transpose(2,0,3,1).reshape(2*len(base),-1)
        p=np.clip(np.linalg.eigvalsh(C),0,1)
        live=(p>1e-14)&(p<1-1e-14)
        ent=-np.sum(p[live]*np.log(p[live])+(1-p[live])*np.log1p(-p[live]))
        E=C[:16,:16]
        mean=np.trace(E@Z).real
        variance=np.trace(E-Z@E@Z@E).real
        ell=(1-SPIN_WEIGHT)/8
        j=np.sqrt((1+GAMMA*ell*mean)**2+GAMMA**2*(ell**2*variance+SPIN_WEIGHT**2/2))
        eigen.append(dict(theta=theta,material_ball_entropy=ent,rms=j))
    deriv=(eigen[2]["rms"]-eigen[0]["rms"])/.08
    predicted=params["sampled_bonds"][0]["gain_tangent"]
    assert abs(eigen[0]["material_ball_entropy"]-eigen[2]["material_ball_entropy"])<1e-10
    assert abs(deriv/predicted-1)<.002
    return dict(stations=len(f),states=eigen,numerical_gain_slope=deriv,analytic_gain_slope=predicted)


def main():
    with threadpool_limits(limits=1):
        rows=[microscopic(L,m) for L,m in ((32,1),(64,1),(64,3),(96,3))]
        check=finite_check()
        slopes=[microscopic(32,1,(1,y,z))["gain_cosine_slope"] for y,z in
                ((1,1),(1,-1),(-1,1),(-1,-1))]
        np.testing.assert_allclose(slopes,slopes[0],rtol=2e-12)
    zeta=np.pi/2
    volume_mean=3*spherical_jn(1,zeta)/zeta
    surface_mean=spherical_jn(0,zeta)
    for row in rows:
        row["material_radius"]=zeta/row["q"]
        row["uniform_rotation_per_unit_texture"]=-row["gain_cosine_slope"]*volume_mean/row["uniform_gain_slope"]
        row["fractional_area_slope"]=-2*row["gain_cosine_slope"]*(surface_mean-volume_mean)
    out=dict(stationary_profiles=rows,fixed_mask_verification=check,zeta=zeta,
             four_edge_gain_slopes=slopes,
             ball_average_cosine=volume_mean,surface_average_cosine=surface_mean)
    (ROOT/"standing.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print([(r["period"],r["harmonic"],r["gain_cosine_slope"],r["fractional_area_slope"]) for r in rows],check)


if __name__=="__main__":
    main()
