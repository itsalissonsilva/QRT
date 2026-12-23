"""Eight continuum rotors on the filled BCC quotient. Total even-excitation Galerkin solve."""
from itertools import combinations_with_replacement
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import LinearOperator, eigsh, cg
from scipy.stats import qmc
from threadpoolctl import threadpool_limits

from locked import G, BETA, certification, fock, instruments, schmidt_vector


def electronic():
    _,hs,means=certification()
    configs=np.array([v for v in range(256) if v.bit_count()==4])
    h=np.array([fock(mat,configs.tolist()) for mat in hs])
    e,u=np.linalg.eigh(sum(h))
    # Periodicity makes bulk eigenvectors real up to a fixed basis gauge; retain complex arithmetic.
    mass=np.zeros((8,8),complex)
    mass[:4,:4]=BETA
    mass=fock(mass,configs.tolist())
    mg=sum(h)@mass-mass@sum(h)
    return configs,h,e,u,mg,means[0],mass


def live(alpha,shells,obs):
    configs,h,mvals,mvec,massgen,m,mass=obs
    V=-G*m
    half=max(16,int(np.ceil(9*np.sqrt(alpha))))
    k,C,gen=instruments(half)
    # Only even functions occur in the unique ground at each seam. Diagonalize precisely this sector.
    ev=np.zeros((len(k),half+1))
    ev[half,0]=1.
    for l in range(1,half+1):
        ev[half-l,l]=ev[half+l,l]=2**-.5
    small=ev.T@((k**2/(2*alpha**2))[:,None]*ev-C@ev)
    e,u=np.linalg.eigh(small)
    modes=ev@u[:,:shells+1]
    modes[:,0]*=np.sign(modes[half,0])
    e=e[:shells+1]*V
    # C≈I. The free part can therefore be preconditioned by independent rotor excitations and matter gaps.
    csmall=modes.T@(C@modes)-np.eye(shells+1)
    states=[]
    for n in range(shells+1):
        for excited in combinations_with_replacement(range(8),n):
            states.append(tuple(np.bincount(excited,minlength=8).astype(int)))
    labels=np.array(states)
    idx={row:i for i,row in enumerate(states)}
    differences=[]
    for edge in range(8):
        ii=[];jj=[];weights=[]
        for j,row in enumerate(states):
            for n in range(shells+1):
                r=list(row)
                r[edge]=n
                i=idx.get(tuple(r))
                if i is not None:
                    ii.append(i);jj.append(j);weights.append(csmall[n,row[edge]])
        differences.append(coo_matrix((weights,(ii,jj)),shape=(len(states),len(states))).tocsr())
    # Work in eigenbasis of electronic flat band so the unperturbed product Hamiltonian is diagonal.
    hs=np.array([mvec.conj().T@mat@mvec-m*np.eye(70) for mat in h])
    diagonal=(1+G)*(mvals-mvals[0])[None,:]+np.sum(e[labels]-e[0],axis=1)[:,None]
    def apply(vector):
        a=vector.reshape(len(states),70)
        z=diagonal*a
        for op,mat in zip(differences,hs):
            z+=G*(op@a)@mat.T
        return z.ravel()
    # A small deterministic product ground start has large overlap at the specified alpha.
    guess=np.zeros(diagonal.size,complex); guess[0]=1
    H=LinearOperator((guess.size,guess.size),matvec=apply,dtype=complex)
    values,vec=eigsh(H,k=1,which='SA',v0=guess,tol=3e-9,ncv=18,maxiter=4000)
    z=vec[:,0]
    resid=np.linalg.norm(apply(z)-values[0]*z)
    z*=np.exp(-1j*np.angle(z[0]))
    state=z.reshape(-1,70)
    e_mass=mvec.conj().T@mass@mvec
    # Ground-state perturbations of native Hamiltonian terms at fixed meters.
    # The projected inverse includes both the rotor recoil and electronic excitations.
    static_ops={"local_mass":state@e_mass.T,
                "one_rotor_kinetic":(e[labels[:,0]]+V)[:,None]*state+V*(differences[0]@state),
                "one_wilson_bond":((1+G)*state+G*(differences[0]@state))@(hs[0]+m*np.eye(70)).T}
    projected=LinearOperator(H.shape,matvec=lambda w:apply(w)-values[0]*w+z*np.vdot(z,w),dtype=complex)
    inv_pre=1/np.maximum(.75*V/alpha,diagonal.ravel());inv_pre[0]=1.
    pre=LinearOperator(H.shape,matvec=lambda w:inv_pre*w,dtype=complex)
    derivatives={}; inversion={}
    for name,drive in static_ops.items():
        rhs=-drive.ravel()+z*np.vdot(z,drive.ravel())
        dv,flag=cg(projected,rhs,M=pre,rtol=4e-11,atol=1e-13)
        assert flag==0
        inversion[name]=np.linalg.norm(projected@dv-rhs)
        derivatives[name]=dv.reshape(-1,70)@mvec.T
    # Exact microscopic commutator [H,M_A] acting on the vacuum. In the angular
    # representation of H the generator is multiplicative in every C_e.
    derivatives['native_time_mass_commutator']=(apply(static_ops['local_mass'].ravel())-values[0]*static_ops['local_mass'].ravel()).reshape(-1,70)@mvec.T
    inversion['native_time_mass_commutator']=resid
    z=state@mvec.T
    normalization=np.linalg.norm(z)
    AJ=1.*diags(np.ones(len(k)))+G*C
    AJ2=AJ@AJ
    J2=modes.T@(AJ2@modes)
    flat=modes[:,0]
    bare_diag=-(np.log(np.maximum(flat**2,1e-290))*flat)
    dtheta=gen[0]@modes
    # Reduce to the complete first-link oscillator density.
    others={}
    for a,row in enumerate(states):
        others.setdefault(row[1:],[]).append((row[0],a))
    rho=np.zeros_like(J2,complex)
    for block in others.values():
        nums,positions=zip(*block)
        sub=z[list(positions)]
        rho[np.ix_(nums,nums)]+=sub@sub.conj().T
    j=np.sqrt(np.trace(rho@J2).real)
    dj=np.trace(rho@(modes.T@(AJ2@dtheta))).real/j
    # Schmidt eigenvectors of the complete site algebra. Integrate over its exact
    # endpoint charge blocks by randomized Sobol with an analytic product control.
    p=flat**2
    cdf=np.cumsum(p);cdf[-1]=1.
    baseline=mvec[:,0]
    K0,_=schmidt_vector(baseline[None,:],configs)
    dS0=2*np.vdot(gen[0]@flat,bare_diag).real
    dMass0=2*np.vdot(massgen@baseline,K0[0]).real
    # The product reference modular *vector* can be contracted exactly against a
    # general static response vector. Sample only its correction in the coupled vacuum.
    gprod=np.zeros_like(z)
    entcoeff=modes.T@bare_diag
    gprod[0]=K0[0]+8*entcoeff[0]*baseline
    for index,lab in enumerate(labels):
        if np.count_nonzero(lab)==1:
            gprod[index]=entcoeff[np.sum(lab)]*baseline
    static_base={name:2*np.vdot(v,gprod).real for name,v in derivatives.items()}
    meter_slopes={name:[] for name in derivatives}
    for edge in range(8):
        groups={}
        for a,row in enumerate(states):
            groups.setdefault(row[:edge]+row[edge+1:],[]).append((row[edge],a))
        J2vec=np.zeros_like(z)
        for block in groups.values():
            n,ix=zip(*block)
            J2vec[list(ix)]=J2[np.ix_(n,n)]@z[list(ix)]
        grant=np.sqrt(np.vdot(z,J2vec).real)
        for name,v in derivatives.items():
            meter_slopes[name].append(np.vdot(v,J2vec).real/grant)
    batches=[]
    static_batches=[]
    for seed in (17,31,59,83):
        samples=qmc.Sobol(8,scramble=True,seed=seed).random_base2(12)
        accum=np.zeros(3)
        static_sum={name:0. for name in derivatives}
        for sample in np.array_split(samples,16):
            sel=np.searchsorted(cdf,sample)
            logprob=np.sum(np.log(p[sel]),axis=1)
            ratios=modes[sel]/flat[sel][...,None]
            first=dtheta[sel[:,0]]/flat[sel[:,0],None]
            weights=np.ones((len(sel),len(labels)))
            for edge in range(1,8):
                weights*=ratios[:,edge,labels[:,edge]]
            product_weights=weights*ratios[:,0,labels[:,0]]
            amp=product_weights@z
            dam=(weights*first[:,labels[:,0]])@z
            K,_=schmidt_vector(amp,configs)
            K-=logprob[:,None]*amp
            Kbase=K0-logprob[:,None]*baseline
            prod_dir=first[:,:1]*baseline
            accum[0]+=2*(np.vdot(dam,K)-np.vdot(prod_dir,Kbase)).real
            accum[1]+=2*(np.vdot(amp@massgen.T,K)-np.vdot(np.broadcast_to(massgen@baseline,amp.shape),Kbase)).real
            accum[2]+=np.sum(abs(amp)**2)-len(amp)
            for name,v in derivatives.items():
                static_sum[name]+=2*np.vdot(product_weights@v,K-Kbase).real
        batches.append([dS0+accum[0]/len(samples),dMass0+accum[1]/len(samples),1+accum[2]/len(samples)])
        static_batches.append({name:static_base[name]+ss/len(samples) for name,ss in static_sum.items()})
    avg=np.mean(batches,axis=0)
    error=np.std(batches,axis=0,ddof=1)/np.sqrt(len(batches))
    static=[]
    for name,djlist in meter_slopes.items():
        slopes=np.array([row[name] for row in static_batches]); pred=-2*alpha/G*sum(djlist)
        static.append(dict(source=name,delta_completion=float(-slopes.mean()),se=float(slopes.std(ddof=1)/2),
                           individual_rod_gains=djlist,flat_seam_prediction=pred,
                           defect=-slopes.mean()-pred,linear_solve_residual=inversion[name]))
    return dict(alpha=alpha,shells=shells,configs=len(states),dimension=len(states)*70,norm=normalization,
                energy_relative=values[0],ritz=resid,highest_shell_weight=np.sum(abs(z[np.sum(labels,axis=1)==shells])**2),
                gain=j,dJ=dj,squeeze_S=avg[0],mass_S=avg[1],integration_norm=avg[2],se=error.tolist(),
                product_squeeze_entropy=dS0,product_mass_entropy=dMass0,flat_prediction=2*alpha/G*dj,
                phase_scrambles=batches,prediction_defect=-(avg[0]-2*alpha/G*dj),static=static)


def main():
    obs=electronic()
    rows=[]
    for alpha,level in [(8,1),(8,2),(8,3),(32,2),(32,3)]:
        r=live(alpha,level,obs)
        rows.append(r)
        print(alpha,level,r["dimension"],r["squeeze_S"],r["mass_S"],r["se"],flush=True)
    assert max(x["ritz"] for x in rows)<1e-7
    assert abs(rows[-1]["mass_S"])>2 and abs(rows[-1]["prediction_defect"])<.02
    Path(__file__).with_name("all_rotors.json").write_text(json.dumps(rows,indent=2)+"\n")


if __name__=='__main__':
    with threadpool_limits(1):
        main()

