"""Native BCC rotor vacuum, its Schmidt operator, finite-width rod and source tests."""
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags, eye, kron, csr_matrix
from scipy.sparse.linalg import eigsh, expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

PORT = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
SIGMA = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ALPHA = np.array([np.kron(SIGMA[0], s) for s in SIGMA])
BETA = np.kron(SIGMA[2],np.eye(2))
G = .25
RW = .5


def projected(vec, state):
    return vec-state*np.vdot(state,vec)


def instruments(half):
    k=np.arange(-half,half+1)
    means=[]
    for m in (1,2,3):
        shift=diags(np.ones(len(k)-m),-m,shape=(len(k),len(k)),format="csr")
        # State derivative -i {l,sin(m theta)}/2.
        angular=diags(k.astype(float))
        gen=(angular@(shift-shift.T)+(shift-shift.T)@angular)*(-.25)
        means.append(gen)
    C=diags([.5,.5],[-1,1],shape=(len(k),len(k)),format="csr")
    return k,C,means


def mathieu(alpha):
    half=max(14,int(np.ceil(10*np.sqrt(alpha))))
    k,C,gen=instruments(half)
    # Hamiltonian in units of the locking energy V.
    en,states=eigh_tridiagonal(k**2/(2*alpha**2),np.full(len(k)-1,-.5),select="i",select_range=(0,0))
    psi=states[:,0]
    if psi[half]<0:
        psi=-psi
    prob=psi**2
    Kpsi=-np.log(np.maximum(prob,1e-297))*psi
    AJ=eye(len(k))+G*C
    j=np.linalg.norm(AJ@psi)
    # Derivative of the measured spin-averaged independent added-carrier transfer amplitude.
    Ojpsi=(AJ@(AJ@psi))/(2*j)
    # Flat kinetic readout predicts sigma_l^2 ~ alpha/2, inferred directly before any entropy measurement.
    dq=projected(Kpsi,psi)
    distance=projected(2*alpha*C@psi,psi)
    target=projected((2*alpha/G)*Ojpsi,psi)
    sources=[]
    for ident,op in zip(["sin1","sin2","sin3","sin2-2sin1"],[*gen,gen[1]-2*gen[0]]):
        v=op@psi
        dS=2*np.vdot(v,Kpsi).real
        dJ=2*np.vdot(v,Ojpsi).real
        dC=2*np.vdot(v,C@psi).real
        sources.append(dict(source=ident,entropy=dS,completion=-dS,gain_rms=dJ,mean_cos=dC,
                            completion_predicted=-(2*alpha/G)*dJ,tangent_norm=np.linalg.norm(v)))
    return dict(alpha=alpha, energy_over_V=en[0], sigma_l2=prob@(k**2),
                seam_entropy=-np.sum(xlogy(prob,prob)),gain_rms=j,gain_coherent=1+G*np.vdot(psi,C@psi),
                max_boundary_probability=max(prob[[0,-1]]),
                schmidt_to_cos_relative=np.linalg.norm(dq-distance)/np.linalg.norm(dq),
                schmidt_to_meter_relative=np.linalg.norm(dq-target)/np.linalg.norm(dq),
                exact_cos_kinetic_identity=np.linalg.norm(C@psi-(k**2/(2*alpha**2)-en[0])*psi),
                sources=sources)


def bond_matrices():
    # Conventional box of side two BCC units, two inequivalent stations,
    # periodic y,z and antiperiodic x. A uniform gauge puts the twist on each link.
    matrices=[]
    for x in [0,1]:
        for e in PORT:
            h=np.zeros((8,8),complex)
            block=(1j*np.einsum("i,ijk->jk",e,ALPHA)-RW*BETA)/8
            start=slice(4*x,4*x+4)
            other=slice(4*(1-x),4*(1-x)+4)
            h[start,start]=h[other,other]=RW*BETA/8
            h[start,other]=block*np.exp(.5j*np.pi*e[0])
            h[other,start]=h[start,other].conj().T
            matrices.append(h)
    return np.array(matrices)


def fock(one, configs):
    num=len(configs)
    out=np.zeros((num,num),complex)
    index={v:j for j,v in enumerate(configs)}
    for col,bits in enumerate(configs):
        for b in range(8):
            if not bits & (1<<b):
                continue
            tmp=bits^(1<<b)
            for a in range(8):
                if tmp & (1<<a):
                    continue
                parity=((bits&((1<<b)-1)).bit_count()+(tmp&((1<<a)-1)).bit_count())%2
                out[index[tmp|(1<<a)],col]+=one[a,b]*(-1)**parity
    return out


def certification():
    hs=bond_matrices()
    matrix=sum(hs)
    ew,U=np.linalg.eigh(matrix)
    m=[np.trace(U[:,:4].conj().T@h@U[:,:4]).real for h in hs]
    vertices=sorted((float(np.sum(np.linalg.eigvalsh(np.einsum("a,aij->ij",1+G*np.array(p),hs))[:4])),p)
                    for p in product([-1,1],repeat=len(hs)))
    assert vertices[0][1]==(1,)*8
    # On larger even primitive tori with symmetric antiperiodic twists, all four outgoing edges equivalent.
    bloch=[]
    for l in [4,8,16,32]:
        phase=np.array(list(product(2*np.pi*(np.arange(l)+.5)/l,repeat=3)))
        phase=np.column_stack([phase,-np.sum(phase,axis=1)])
        d=-np.sin(phase)@PORT/4
        w=RW*(1-np.cos(phase)).sum(axis=1)/4
        e=np.sqrt(np.sum(d*d,axis=1)+w*w)
        me=-2*e.mean()/4
        bloch.append(dict(primitive_period=l,half_filling_gap=2*e.min(),bond_energy=me,
                          microscopic_lock=-G*me))
    return dict(extremal_vertices=256,minimum=vertices[0][0],above_to_next=vertices[1][0]-vertices[0][0],
                sign_corner=vertices[0][1],free_bond_energies=m,other_boxes=bloch),hs,m


def schmidt_vector(psi,configs):
    k_count=psi.shape[0]
    slab=np.zeros((k_count,16,16),complex)
    ix=np.array(configs)&15
    jx=np.array(configs)>>4
    slab[:,ix,jx]=psi
    u,s,vh=np.linalg.svd(slab,full_matrices=False)
    weights=s**2
    modular=(u*(-np.log(np.maximum(weights,1e-297))*s)[:,None,:])@vh
    return modular[:,ix,jx],-np.sum(xlogy(weights,weights))


def exact_active(alpha,hs,bond_energy):
    V=-G*bond_energy
    inertia=alpha**2/V
    half=max(12,int(np.ceil(8*np.sqrt(alpha))))
    k,C,generators=instruments(half)
    states=[x for x in range(256) if x.bit_count()==4]
    h=fock(hs[0],states)
    flat=fock(hs.sum(axis=0),states)
    # All other relative coordinates at the locked vacuum value.
    base=(1+G)*flat-G*h
    dim=len(states)
    H=kron(diags(k**2/(2*inertia)),eye(dim))+kron(eye(len(k)),csr_matrix(base))+G*kron(C,csr_matrix(h))
    E0=np.linalg.eigvalsh((1+G)*flat)[0]
    # The endpoint minimum of the concave electronic energy is a rigorous lower bound.
    assert np.linalg.eigvalsh(base-G*h)[0]>E0
    trial=np.outer(np.exp(-k**2/(2*alpha)),np.linalg.eigh(flat)[1][:,0]).flatten()
    vals,v=eigsh(H.tocsc(),k=1,sigma=E0-.15*V/alpha,which="LM",tol=2e-12,v0=trial)
    psi=v[:,0].reshape(len(k),dim)
    resnorm=np.linalg.norm(H@psi.ravel()-vals[0]*psi.ravel())
    K,S=schmidt_vector(psi,states)
    AJ=eye(len(k))+G*C
    j=np.linalg.norm(AJ@psi)
    Oj=(AJ@(AJ@psi))/(2*j)
    cond=np.sum(abs(psi)**2,axis=1)
    s_cond=-np.sum(xlogy(cond,cond))
    def diagnostics(name,d):
        v=d.reshape(psi.shape)
        dS=2*np.vdot(v,K).real
        dJ=2*np.vdot(v,Oj).real
        return dict(source=name,dS=dS,dSmax=-dS,dJ=dJ,ratio_to_seam_prediction=(dS/(2*alpha/G*dJ) if abs(dJ)>1e-12 else None),
                    absolute_defect=-dS+(2*alpha/G)*dJ)
    rows=[diagnostics("squeeze"+str(i+1),op@psi) for i,op in enumerate(generators)]
    # A longitudinal matter operation synthesized by commutation of two native energy pulses.
    generator=flat@h-h@flat
    rows.append(diagnostics("matter_bond_commutator",psi@generator.T))
    mass_one=np.zeros((8,8),complex)
    mass_one[:4,:4]=BETA
    mass=fock(mass_one,states)
    generator=flat@mass-mass@flat
    rows.append(diagnostics("matter_local_mass_commutator",psi@generator.T))
    rows.append(diagnostics("combined_mass_and_squeeze",generators[0]@psi+psi@generator.T))
    native_mass=psi@(base@mass-mass@base).T+G*(C@psi)@(h@mass-mass@h).T
    rows.append(diagnostics("actual_H_and_local_mass_commutator",native_mass))
    rows.append(diagnostics("actual_H_mass_and_squeeze",generators[0]@psi+native_mass))
    # Every hermitian generator on just the relative rotor: Hilbert-Schmidt norm of its Ward commutator.
    failure=K-(2*alpha/G)*Oj
    def gradient(mat):
        v=mat@psi.conj().T
        return v-v.conj().T
    rotor_res=np.linalg.norm(gradient(failure))/np.linalg.norm(gradient(K))
    # Independent full restriction / entropy finite difference at fixed material seam.
    step=1.e-4
    entropy_check=(schmidt_vector(expm_multiply(step*generators[0],psi),states)[1]-
                   schmidt_vector(expm_multiply(-step*generators[0],psi),states)[1])/(2*step)
    overlap=np.linalg.svd(psi,compute_uv=False)**2
    return dict(alpha=alpha, inertia=inertia, sector_dimension=int(H.shape[0]), E=vals[0],ritz_norm=resnorm,
                conditional_seam_entropy=-S,entropy_end_charge=s_cond,matter_conditional_block_entropy=S-s_cond,
                matter_rotor_entanglement=-np.sum(xlogy(overlap,overlap)),gain_rms=j,
                mean_cos=np.vdot(psi,C@psi).real,regional_entropy_finite_difference=entropy_check,
                rotor_commutator_relative_defect=rotor_res, sources=rows)


def main():
    cert,bonds,mean=certification()
    approximate=[mathieu(x) for x in [1,2,4,8,16,32,64,128]]
    exact=[exact_active(x,bonds,mean[0]) for x in [1,2,4,8,16,32]]
    assert max(x["ritz_norm"] for x in exact)<1e-10
    assert max(abs(x["sources"][0]["dS"]-x["regional_entropy_finite_difference"]) for x in exact)<1e-6
    assert abs(exact[-1]['sources'][-2]['dS'])>3. and abs(exact[-1]['sources'][-2]['dJ'])<1e-11
    assert approximate[-1]["schmidt_to_meter_relative"]<.01
    result=dict(coupling=G,wilson=RW,locking=cert,independent_rotor=approximate,interacting_active_link=exact)
    Path(__file__).with_name("locked.json").write_text(json.dumps(result,indent=2)+"\n")
    for x in exact:
        print(x["alpha"],x["rotor_commutator_relative_defect"],x["sources"][0],x["sources"][-1])


if __name__=="__main__":
    with threadpool_limits(1):
        main()

