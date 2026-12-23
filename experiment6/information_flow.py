"""Specified output histories, collision transmission and negative algebra-closure controls."""
from common6 import *
def exchange(theta,n,i,j):
    return expm(-.5j*theta*(local(X,i,n)@local(X,j,n)+local(Y,i,n)@local(Y,j,n)))
def history_unitary(theta,steps):
    n=steps+1;u=np.eye(2**n,dtype=complex)
    for j in range(1,n):u=exchange(theta,n,0,j)@u
    return u
def cyclic_shift(n):
    u=np.zeros((2**n,2**n),complex)
    for j in range(2**n):
        bits=[(j>>(n-1-k))&1 for k in range(n)]
        moved=bits[-1:]+bits[:-1]
        dest=sum(b<<(n-1-k) for k,b in enumerate(moved));u[dest,j]=1
    return u
def closure_controls():
    rng=np.random.default_rng(606);n=3;d=2**n
    h=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));h=(h+h.conj().T)/2
    cases={'shift':cyclic_shift(n),'generic':expm(-.17j*h),
           'onsite':kron(expm(-.17j*X),I2,I2)}
    out={}
    for name,u in cases.items():
        gens=[];rows=[]
        for t in range(3):
            ut=np.linalg.matrix_power(u,t)
            gens += [ut.conj().T@local(p,0,n)@ut for p in (X,Z)]
            b=algebra_generated(gens)
            rows.append(dict(history_length=t+1,dimension=len(b),
                         closure=algebra_audit(b)['multiplication_leakage']))
        out[name]=rows
    u=cases['shift'];v=haar(d,rng);gens=[local(p,0,n) for p in (X,Z)]
    gens += [u.conj().T@g@u for g in gens.copy()]
    b=algebra_generated(gens);bs=algebra_generated([v@g@v.conj().T for g in gens])
    out['conjugation_projector_error']=float(np.linalg.norm(projector(bs)-projector([v@g@v.conj().T for g in b]),2))
    return out
def run():
    theta=.43;steps=3;n=steps+1;d=2**n;u=history_unitary(theta,steps)
    rmem=np.array([[.5,.2],[.2,.5]],complex);renv=np.diag([.9,.1])
    rho0=kron(rmem,renv,renv,renv);rho=u@rho0@u.conj().T
    windows=[]
    for k in (1,2,3):
        keep=list(range(1,k+1));rest=[0]+list(range(k+1,n))
        ra=partial_trace(rho,[2]*n,keep);rb=partial_trace(rho,[2]*n,rest)
        # Compare in A,B order; for a full factor, any preserving expectation
        # would force this product with these uniquely determined marginals.
        order=keep+rest
        reordered=rho.reshape([2]*(2*n)).transpose(order+[n+j for j in order]).reshape(d,d)
        windows.append(dict(outputs=k,algebra_dimension=4**k,
           product_state_norm_error=float(np.linalg.svd(reordered-kron(ra,rb),compute_uv=False).sum()),
           mutual_information=entropy(ra)+entropy(rb)-entropy(rho),
           ambient_GNS_dimension=d*d,cyclic_rank=4**k))
    # Disjoint output observables commute after full pullback, despite quantum correlations.
    a=u.conj().T@local(X,1,n)@u;b=u.conj().T@local(Z,2,n)@u
    comm=float(np.linalg.norm(a@b-b@a))
    # Excited memory and vacuum environment: direct state probabilities versus analytic amplitudes.
    psi=np.zeros(d,complex);psi[2**steps]=1;psi=u@psi
    occup=[float(np.vdot(psi,local((I2-Z)/2,j,n)@psi).real) for j in range(n)]
    target=[np.cos(theta)**(2*steps)]+[np.sin(theta)**2*np.cos(theta)**(2*(j-1)) for j in range(1,n)]
    limit=[]
    for count in (20,40,80,160):
        dt=1/count;ret=np.cos(np.sqrt(.7*dt))**(2*count)
        limit.append(dict(collisions=count,dt=dt,population_retention=float(ret),
            limit=float(np.exp(-.7)),error=float(abs(ret-np.exp(-.7)))))
    return dict(theta=theta,windows=windows,output_commutator=comm,
        excitation_probabilities=occup,analytic_probabilities=[float(v) for v in target],
        amplitude_error=float(np.max(np.abs(np.array(occup)-target))),
        continuous_collision_limit=limit,closure_controls=closure_controls(),
        scope='Memory, fresh probes, output access and ordering supplied. No spatial metric or HSMI follows.')
if __name__=='__main__':save6('information_flow',run())
