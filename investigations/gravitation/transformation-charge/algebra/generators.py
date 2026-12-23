"""Local displacement brackets and unresolved latch excitations in the docking model."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import csr_matrix, diags
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[2] / "../statistical-mechanics/refinement"
for directory in ("deformation", "finitegap", "nativeward"):
    sys.path.insert(0, str(ROOT/directory))
from bracket import Cube
from finitegap import frames, local_terms, decoded_vacuum_map
from nativeward import decoded, reduced


def displacement_brackets(L):
    cube=Cube(L)
    psi=cube.packet(False)
    x=cube.x*2*np.pi/L
    k=2*np.pi/L
    xi=1.1+0.33*np.cos(x)
    zeta=.84+.46*np.sin(x)
    dxi=-.33*k*np.sin(x)
    dzeta=.46*k*np.cos(x)
    def p(weight,state):
        return .5*(weight*cube.momentum(0,state)+cube.momentum(0,weight*state))
    def norm(a):
        return np.linalg.norm(a)
    dd = p(xi,p(zeta,psi))-p(zeta,p(xi,psi))
    dd_prediction=-1j*p(xi*dzeta-zeta*dxi,psi)
    dh = -p(xi,cube.normal(zeta,psi))+cube.normal(zeta,p(xi,psi))
    lapse_prediction=1j*cube.normal(xi*dzeta,psi)
    weight=zeta*dxi
    # Symmetric with the native current to preserve Hermiticity before multiplication by i.
    strain=-1j*(cube.alpha(0,p(weight,psi))+p(weight,cube.alpha(0,psi)))
    hh = cube.normal(xi,cube.normal(zeta,psi))-cube.normal(zeta,cube.normal(xi,psi))
    hh_prediction=-4j*p(xi*dzeta-zeta*dxi,psi)
    return dict(L=L,DD_error=float(norm(dd-dd_prediction)/norm(dd)),
                DH_scalar_lapse_only=float(norm(dh-lapse_prediction)/norm(dh)),
                DH_with_triad_strain=float(norm(dh-lapse_prediction-strain)/norm(dh)),
                HH_error=float(norm(hh-hh_prediction)/norm(hh)),
                DD_scaled_norm=float(norm(dd)*L**2),DH_scaled_norm=float(norm(dh)*L**2),
                HH_scaled_norm=float(norm(hh)*L**2))


def latch_coefficients():
    eye=np.eye(4)
    a=np.kron(np.diag([0.,1.]),np.eye(2))
    b=np.kron(np.eye(2),np.diag([0.,1.]))
    flip=np.array([[0.,1.],[1.,0.]])
    local=.35*a+.55*b-.4*np.kron(flip,np.eye(2))-.3*np.kron(np.eye(2),flip)
    e0,u0=eigh(local)
    e1,u1=eigh(local+(eye+.3*b)@(.7*eye+.4*a))
    gain=(eye+.3*b)@(eye+.4*a)
    v=(np.outer(u0.T@gain@u1[:,0],u1.T@u0[:,0])+
       np.outer(u0.T@u1[:,0],u1.T@gain@u0[:,0]))/2
    d0=e0-e0[0]
    d1=e1-e1[0]
    single=(np.sum((v[1:,0]*d0[1:])**2)+np.sum((v[0,1:]*d1[1:])**2))/8
    double=np.sum((v[1:,1:]*(d0[1:,None]-d1[None,1:]))**2)/4
    return float(single),float(double)


def angular_phase():
    """Filled-sea phase of an energy-current/energy loop in a one-dimensional control."""
    rows=[]
    for third_hop in (0., .075, -.06):
        speed=2*(1-3*third_hop)
        for length in (64,256,1024,4096):
            spacing=2*np.pi/length
            p=spacing*(np.arange(length)+.5)
            def band(k):
                return -2*(np.cos(k)+third_hop*np.cos(3*k))
            def spatial(k):
                derivative=2*(np.sin(k)+3*third_hop*np.sin(3*k))
                return band(k)*derivative/speed**2
            for mode in (1,2,3,5):
                pp=p+mode*spacing
                occ=(band(p)<0).astype(float)-(band(pp)<0)
                h=(band(p)+band(pp))/2
                momentum=(spatial(p)+spatial(pp))/2
                mixed=np.dot(occ,momentum*h)/(speed*spacing**2)
                prediction=mode*(mode**2-1)/6
                idx=np.arange(length)
                right=(idx+mode)%length
                pq=csr_matrix((momentum,(right,idx)),shape=(length,length))
                hq=csr_matrix((h,(right,idx)),shape=(length,length))
                pc=(pq+pq.T)/2
                hs=(hq-hq.T)/(2j)
                bracket=(pc@hs-hs@pc).tocsr()
                sea=band(p)<0
                central=bracket.diagonal()[sea].sum()
                leak=np.linalg.norm(bracket[~sea][:,sea].data)
                assert abs(central-mixed*speed*spacing**2/(2j))<1e-10
                rows.append(dict(third_hop=third_hop,L=length,mode=mode,scaled_mixed=mixed,
                                 predicted=prediction, scaled_HH=np.dot(occ,h*h)/(speed*spacing)**2,
                                 scaled_PP=np.dot(occ,momentum**2)/spacing**2,
                                 scaled_excited_norm=leak/(speed*spacing**2)))
    assert all(abs(row["scaled_mixed"]-row["predicted"])<.0025 for row in rows if row["L"]==4096)
    assert all(max(abs(row["scaled_HH"]),abs(row["scaled_PP"]))<1e-9 for row in rows)
    return rows


def interference():
    length,mode=32,3
    p=2*np.pi*(np.arange(length)+.5)/length
    pp=p+2*np.pi*mode/length
    idx=np.arange(length)
    right=(idx+mode)%length
    pq=np.zeros((length,length))
    hq=np.zeros_like(pq)
    pq[right,idx]=-(np.sin(2*p)+np.sin(2*pp))/4
    hq[right,idx]=-(np.cos(p)+np.cos(pp))
    pc,hs=(pq+pq.T)/2,(hq-hq.T)/(2j)
    occ=(-2*np.cos(p)<0)
    phase=-(pc@hs-hs@pc).diagonal()[occ].sum().imag
    result=[]
    for step in (.2,.1,.05):
        a,b=expm(1j*step*pc),expm(1j*step*hs)
        evolution=a@b@a.conj().T@b.conj().T
        overlap=np.linalg.det(evolution[np.ix_(occ,occ)])
        result.append(dict(step=step,phase_over_step_squared=np.angle(overlap)/step**2,
                           expected=phase,overlap_magnitude=abs(overlap)))
    assert abs(result[-1]["phase_over_step_squared"]/phase-1)<.01
    return result


def leading_leakage(single,double):
    rows=[]
    for L in (8,16,32,64,128):
        cos2=np.cos(2*np.pi*(np.arange(L)+.5)/L)**2
        yz=cos2[:,None]+cos2
        bond=sum(np.sqrt(a+yz).sum() for a in cos2)/(6*L**3)
        q=2*np.pi/L
        coefficient=single+double*(.5+2*bond**2)
        rows.append(dict(L=L, wave_number=q, sine=np.sin(q), bond=bond,
                         scaled_leakage=np.sqrt(coefficient),
                         rms_per_sqrt_site_per_hopping=np.sin(q)*np.sqrt(coefficient),
                         two_excited_lower_bound_scaled=np.sqrt(double*(.5+2*bond**2))))
    return rows


def finite_ring(single,double):
    co=frames()
    on,bonds,rods,occupation=local_terms(co)
    sites=list(map(csr_matrix,on)); links=list(map(csr_matrix,bonds))
    del on,bonds,rods
    mapping=decoded_vacuum_map()
    results=[]
    for t in (.001,.0125,.05):
        h=sum(sites)+t*sum(links)
        energies,u=eigh(h.toarray(),driver="evd")
        def source(profile):
            a=sum(profile[j]*sites[j]+t*(profile[j]+profile[(j+1)%4])*links[j]/2 for j in range(4))
            a-=2*co["path_asym"]*t**2*diags(profile@np.array(occupation))
            return u.T@(a@u)
        f=source(np.array([1.,0.,-1.,0.]))
        g=source(np.array([0.,1.,0.,-1.]))
        l=6
        projected=f[:l,:l]@g[:l,:l]-g[:l,:l]@f[:l,:l]
        ground=reduced(decoded(u[:,0],mapping),(0,1),False)
        separation=energies[l]-energies[l-1]
        records=[]
        for width in (0.,1.,2.,4.,8.,16.):
            weight=np.exp(-.5*(width*(energies[:,None]-energies))**2)
            fs,gs=f*weight,g*weight
            b=fs@gs[:,:l]-gs@fs[:,:l]
            cut=reduced(decoded(u@b[:,0],mapping),(0,1),False)
            density=cut@ground.T+ground@cut.T
            here=fs[:l,:l]@gs[:l,:l]-gs[:l,:l]@fs[:l,:l]
            rows=dict(width=width, ground_leakage=np.linalg.norm(b[l:,0]),
                      low_block_norm=np.linalg.norm(b[:l]), band_to_high=np.linalg.norm(b[l:]),
                      high_intermediate_defect=np.linalg.norm(b[:l]-here)/np.linalg.norm(projected),
                      projected_drive_distortion=np.linalg.norm(here-projected)/np.linalg.norm(projected),
                      cut_trace_speed=np.sum(abs(np.linalg.eigvalsh(density)))/2)
            records.append(rows)
        prediction=2*t*np.sqrt(single+double*(.5+2*(np.sqrt(2)/4)**2))
        ratio=records[0]["ground_leakage"]/prediction
        # Virtual components of an equilibrium preparation are sampled by a
        # fixed two-site swap even if slow real-time drives avoid exciting them.
        static=-f[1:,0]/(energies[1:]-energies[0])
        def replica_slope(coeff):
            direction=np.zeros(len(energies))
            direction[1:]=coeff
            dz=decoded(u@direction,mapping)
            base=decoded(u[:,0],mapping)
            out=[]
            for matter_only in (False,True):
                v=reduced(base,(0,1),matter_only)
                dv=reduced(dz,(0,1),matter_only)
                rho=v@v.T
                dr=dv@v.T+v@dv.T
                out.append(float(2*np.sum(rho*dr)/np.sum(rho*rho)))
            return out[0]-out[1]
        low_static=static.copy()
        low_static[l-1:]=0
        high_static=static-low_static
        sewing=dict(low=replica_slope(low_static),upper=replica_slope(high_static),
                    all=replica_slope(static),upper_tangent_norm=np.linalg.norm(high_static))
        assert abs(sewing["low"]+sewing["upper"]-sewing["all"])<1e-12
        if t==.001:
            assert abs(ratio-1)<.01
            assert records[4]["band_to_high"]<1e-6*records[0]["band_to_high"]
            assert records[4]["projected_drive_distortion"]<.01
        results.append(dict(t=t,upper_separation=separation,low_bandwidth=energies[l-1]-energies[0],
                            leading_ground_leakage=prediction,measured_over_leading=ratio,filtered=records,
                            equilibrium_log_conditional_purity_slope=sewing))
    return results


def run():
    single,double=latch_coefficients()
    brackets=[displacement_brackets(L) for L in (32,64,128,256)]
    assert brackets[-1]["DD_error"]<1e-8
    assert brackets[-1]["DH_with_triad_strain"]<.01<brackets[-1]["DH_scalar_lapse_only"]
    assert brackets[-1]["HH_error"]<.01
    return dict(displacements=brackets,single_excited_coefficient=single,
                double_excited_coefficient=double,weak_hopping_cubic=leading_leakage(single,double),
                finite_hopping_ring=finite_ring(single,double),filled_sea_phase=angular_phase(),
                coherent_phase_check=interference())


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--write",action="store_true")
    args=cli.parse_args()
    with threadpool_limits(limits=1):
        data=run()
    raw=json.dumps(data,indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_suffix(".json").write_text(raw+"\n",encoding="utf-8")
    print(raw)
