"""Projected SU(2) coherent intertwiners; no spinfoam/gravitational dynamics.

Exact finite recoupling basis, finite-difference Berry form, exchange evolution.
Requires numpy scipy sympy. Default sweep j=1/2,1,2,4,8 takes roughly a minute.
"""
from pathlib import Path
from functools import lru_cache
import json
import argparse
import numpy as np
from scipy.special import comb
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from sympy import Rational
from sympy.physics.wigner import clebsch_gordan
from spin_geometry import equal_area_normals, tetra_from_area_normals

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"


@lru_cache(None)
def coupled_pair(twice_j,k,m):
    """CG matrix <j,m1;j,m2|k,m>, m_i descending; Condon-Shortley convention."""
    j=Rational(twice_j,2)
    d=twice_j+1
    mat=np.zeros((d,d))
    for i in range(d):
        m1=j-i
        m2=m-m1
        ii=j-m2
        if ii.is_integer and 0<=ii<d:
            mat[i,int(ii)]=float(clebsch_gordan(j,j,k,m1,m2,m))
    return mat


class CoherentTetra:
    def __init__(self,twice_j):
        self.twice_j=twice_j
        self.j=twice_j/2
        self.d=twice_j+1
        dim=self.d**4
        basis=np.zeros((dim,self.d))
        for k in range(self.d):
            for m in range(-k,k+1):
                basis[:,k]+=((-1.)**(k-m)/np.sqrt(2*k+1))*np.kron(
                    coupled_pair(twice_j,k,m).reshape(-1),
                    coupled_pair(twice_j,k,-m).reshape(-1))
        self.basis=basis
        self.orthogonality_error=float(np.linalg.norm(basis.T@basis-np.eye(self.d)))
        assert self.orthogonality_error < 1e-10
        diag=np.array([.5*(k*(k+1)-2*self.j*(self.j+1)) for k in range(self.d)])
        self.q12=np.diag(diag)
        basis13=basis.reshape((self.d,)*5).transpose(0,2,1,3,4).reshape(dim,self.d)
        recoupling=basis.T@basis13
        assert np.linalg.norm(recoupling.T@recoupling-np.eye(self.d))<1e-10
        self.q13=(recoupling*diag)@recoupling.T
        self.triple=(self.q12@self.q13-self.q13@self.q12)/1j
        v,u=np.linalg.eigh(self.triple)
        self.volume=(u*np.sqrt(2*np.abs(v)/9))@u.conj().T

    def coherent_spin(self,n):
        theta=np.arccos(np.clip(n[2],-1,1))
        phi=np.arctan2(n[1],n[0])
        k=np.arange(self.d)
        return np.sqrt(comb(self.twice_j,k))*np.cos(theta/2)**(self.twice_j-k)*np.sin(theta/2)**k*np.exp(1j*k*phi)

    def state(self,d,phi):
        normals=equal_area_normals(d,phi)
        spin=[self.coherent_spin(n) for n in normals]
        # Calculate the singlet projector in coupled coordinates, without quadrature.
        c=np.zeros(self.d,complex)
        for k in range(self.d):
            for m in range(-k,k+1):
                c[k]+=((-1.)**(k-m)/np.sqrt(2*k+1))*(spin[0]@coupled_pair(self.twice_j,k,m)@spin[1])*(spin[2]@coupled_pair(self.twice_j,k,-m)@spin[3])
        norm=np.linalg.norm(c)
        if norm<1e-14:
            raise ValueError("Zero projected coherent state")
        return c/norm, float(norm*norm)

    def derivatives(self,d,phi,step=2e-5):
        s,_=self.state(d,phi)
        sd=(self.state(d+step,phi)[0]-self.state(d-step,phi)[0])/(2*step)
        sp=(self.state(d,phi+step)[0]-self.state(d,phi-step)[0])/(2*step)
        return s,sd-s*np.vdot(s,sd),sp-s*np.vdot(s,sp)

    def berry(self,d,phi,step=2e-5):
        _,sd,sp=self.derivatives(d,phi,step)
        return float(2*np.vdot(sd,sp).imag)


def mean_var(state,op):
    mean=float(np.vdot(state,op@state).real)
    var=max(0.,float(np.vdot(state,op@(op@state)).real)-mean**2)
    return mean,var


def classical_rhs(t,variables,coupling):
    d,phi=variables
    return [-coupling*(1-d*d/4)*np.sin(phi),-d+coupling*d*(np.cos(phi)+1)/2]


def glued_network(twice_j=4):
    """Two actual projected tensors glued through an invariant singlet pairing.

    Same representation on the edge, no shape matching imposed. The full Schmidt
    spectrum across this single edge is exactly flat, independent of node shape.
    """
    model=CoherentTetra(twice_j)
    d=model.d
    ca,_=model.state(1.1,.8)
    cb,_=model.state(1.7,.3)
    left=(model.basis@ca).reshape(d**3,d)
    right=(model.basis@cb).reshape(d**3,d)
    pairing=np.fliplr(np.diag([(-1.)**i for i in range(d)]))/np.sqrt(d)
    glued=left@pairing@right.T
    norm2=float(np.linalg.norm(glued)**2)
    glued/=np.sqrt(norm2)
    sv=np.linalg.svd(glued,compute_uv=False)
    weights=sv[sv>1e-10]**2
    assert len(weights)==d and np.max(abs(weights-1/d))<1e-10
    assert abs(norm2-1/d**2)<1e-12
    # Compare a physical left Q12 expectation before and after contraction.
    j=model.j
    m=j-np.arange(d)
    jp=np.zeros((d,d),complex)
    for i in range(1,d):
        jp[i-1,i]=np.sqrt((j-m[i])*(j+m[i]+1))
    jm=jp.conj().T
    spin=[(jp+jm)/2,(jp-jm)/(2j),np.diag(m)]
    qboundary=sum(np.kron(np.kron(s,s),np.eye(d)) for s in spin)
    rho_left=glued@glued.conj().T
    qbefore=float(np.vdot(ca,model.q12@ca).real)
    qafter=float(np.trace(rho_left@qboundary).real)
    assert abs(qbefore-qafter)<1e-10
    columns=[]
    for ka in range(d):
        for kb in range(d):
            la=model.basis[:,ka].reshape(d**3,d)
            rb=model.basis[:,kb].reshape(d**3,d)
            columns.append((d*la@pairing@rb.T).reshape(-1))
    embed=np.column_stack(columns)
    isometry_error=float(np.linalg.norm(embed.conj().T@embed-np.eye(d*d)))
    assert isometry_error<1e-10
    # Projective pullback on the two shape manifolds; cross Berry blocks vanish.
    def family(params):
        aa=model.state(params[0],params[1])[0]
        bb=model.state(params[2],params[3])[0]
        return embed@np.kron(aa,bb)
    params=np.array([1.1,.8,1.7,.3])
    center=family(params)
    deriv=[]
    step=1e-5
    for axis in range(4):
        shift=np.eye(4)[axis]*step
        tangent=(family(params+shift)-family(params-shift))/(2*step)
        deriv.append(tangent-center*np.vdot(center,tangent))
    berry_matrix=2*np.imag(np.array([[np.vdot(x,y) for y in deriv] for x in deriv]))
    target=np.zeros((4,4))
    target[0,1]=model.berry(params[0],params[1],step)
    target[1,0]=-target[0,1]
    target[2,3]=model.berry(params[2],params[3],step)
    target[3,2]=-target[2,3]
    berry_error=float(np.linalg.norm(berry_matrix-target))
    assert berry_error<1e-7
    return {"j":j,"open_boundary_legs":6,"fixed_shared_representation_dimension":d,
            "gluing_norm_squared":norm2,"schmidt_weights":weights.tolist(),
            "entropy_nats":float(-np.sum(weights*np.log(weights))),
            "expected_entropy_nats":float(np.log(d)),
            "left_Q12_before":qbefore,"left_Q12_after":qafter,
            "normalized_gluing_isometry_error":isometry_error,
            "shape_berry_matrix":berry_matrix.tolist(),
            "shape_berry_rank":int(np.linalg.matrix_rank(berry_matrix,tol=1e-7)),
            "berry_vs_node_direct_sum_error":berry_error,
            "shape_matched":False,"holonomy_variable_supplied":False,
            "interpretation":"Invariant contraction exists for unequal shared face shapes; edge entropy cannot diagnose mismatch"}


def one_benchmark(twice_j,d=1.17,phi=.91):
    model=CoherentTetra(twice_j)
    j=model.j
    state,weight=model.state(d,phi)
    normals=equal_area_normals(d,phi)
    target12=float(normals[0]@normals[1])
    target13=float(normals[0]@normals[2])
    targettriple=float(normals[0]@np.cross(normals[1],normals[2]))
    mean12,var12=mean_var(state,model.q12)
    mean13,var13=mean_var(state,model.q13)
    meant,vart=mean_var(state,model.triple)
    meanv,varv=mean_var(state,model.volume)
    berry=model.berry(d,phi)
    berryfine=model.berry(d,phi,1e-5)
    assert abs(berry-berryfine)<2e-5*max(1,j)
    assert abs(berry)>1e-3
    coupling=.7
    h=(model.q12+coupling*model.q13)/j
    t=np.linspace(0,.3,31)
    classical=solve_ivp(lambda t,y:classical_rhs(t,y,coupling),(0,.3),[d,phi],
                        t_eval=t,rtol=2e-11,atol=2e-12).y.T
    rows=[]
    for ti,(di,pi) in zip(t,classical):
        s=expm(-1j*ti*h)@state
        n=equal_area_normals(di,pi)
        rows.append([j,ti,float(np.vdot(s,model.q12@s).real/j**2),float(n[0]@n[1]),
                    float(np.vdot(s,model.q13@s).real/j**2),float(n[0]@n[2]),
                    float(np.vdot(s,h@s).real)])
    # Symplectic TDVP at the initial point, and residual off the coherent surface.
    s,sd,sp=model.derivatives(d,phi)
    ed=2*np.vdot(sd,h@s).real
    ep=2*np.vdot(sp,h@s).real
    vel=np.array([ep/berry,-ed/berry])
    exact=-1j*(h@s-np.vdot(s,h@s)*s)
    tangent=sd*vel[0]+sp*vel[1]
    residual=np.linalg.norm(exact-tangent)
    data={"j":j,"invariant_dimension":model.d,"full_projective_real_dimension":2*(model.d-1),
          "coherent_shape_real_dimension":2,"shape_berry_rank":2,
          "orthogonality_error":model.orthogonality_error,"projection_probability":weight,
          "q12_over_j2":mean12/j**2,"q12_classical":target12,"q12_error":abs(mean12/j**2-target12),
          "q13_over_j2":mean13/j**2,"q13_classical":target13,"q13_error":abs(mean13/j**2-target13),
          "q12_std_over_j2":np.sqrt(var12)/j**2,"q13_std_over_j2":np.sqrt(var13)/j**2,
          "triple_over_j3":meant/j**3,"triple_classical":targettriple,
          "triple_std_over_j3":np.sqrt(vart)/j**3,
          "volume_over_j_3half":meanv/j**1.5,
          "volume_classical":np.sqrt(2*abs(targettriple)/9),
          "volume_std_over_j_3half":np.sqrt(varv)/j**1.5,
          "berry_d_phi":berry,"berry_over_j":berry/j,
          "berry_fd_difference":abs(berry-berryfine),
          "tdvp_initial_velocity":vel.tolist(),"classical_initial_velocity":classical_rhs(0,[d,phi],coupling),
          "tdvp_schrodinger_relative_residual":float(residual/max(np.linalg.norm(exact),1e-15)),
          "exchange_trajectory_max_q12_error":float(max(abs(r[2]-r[3]) for r in rows)),
          "exchange_trajectory_max_q13_error":float(max(abs(r[4]-r[5]) for r in rows)),
          "exchange_energy_drift":float(np.ptp(np.asarray(rows)[:,-1]))}
    assert data["exchange_energy_drift"]<1e-10
    return data,rows


def run(spins=(1,2,4,8,16)):
    benchmark=[]
    trajectories=[]
    for twice_j in spins:
        data,rows=one_benchmark(twice_j)
        benchmark.append(data)
        trajectories.extend(rows)
        print(json.dumps({k:data[k] for k in ["j","q12_error","q13_error","berry_over_j","tdvp_schrodinger_relative_residual"]}),flush=True)
    DATA.mkdir(parents=True,exist_ok=True)
    output={"units":{"hbar":1,"kappa":1},"family":{"d":1.17,"phi":.91},
            "spin_interpretation":"classical coadjoint radius j; quantum area Casimir sqrt(j(j+1)); no Planck-area normalization",
            "benchmarks":benchmark,
            "claims":{"finite_computations":True,"uniform_semiclassical_convergence_proved":False,
                      "exact_invariance_of_coherent_family_under_exchange":False}}
    (DATA/"coherent_intertwiners.json").write_text(json.dumps(output,indent=2),encoding="utf-8")
    glued=[glued_network(twice_j) for twice_j in [1,2,4]]
    (DATA/"coherent_glued_network.json").write_text(json.dumps(glued,indent=2),encoding="utf-8")
    np.savetxt(DATA/"coherent_exchange_dynamics.csv",np.asarray(trajectories),delimiter=",",
               header="j,t,Q12_quantum_over_j2,Q12_classical,Q13_quantum_over_j2,Q13_classical,energy",comments="")
    return output


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--twice-spins",type=int,nargs="+",default=[1,2,4,8,16])
    args=parser.parse_args()
    run(tuple(args.twice_spins))
