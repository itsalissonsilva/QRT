"""Postselected preparation and rotated Petz recovery without a conditional expectation."""
from common6 import *
from scipy.integrate import quad_vec
def recovery_model(eta=.7):
    ks=[np.diag([1.,np.sqrt(eta)]),np.array([[0,np.sqrt(1-eta)],[0,0]])]
    sigma=np.array([[.6,.12],[.12,.4]],complex) # noncommutes with the damping axis
    ns=channel(ks,sigma)
    power=lambda a,z:matrix_function(a,lambda p:p.astype(complex)**z)
    sr=power(sigma,.5);ni=power(ns,-.5)
    def petz(x):return sr@channel(ks,ni@x@ni,adjoint=True)@sr
    def rotated(x,t):
        a=power(ns,.5j*t);b=power(sigma,-.5j*t)
        return b@petz(a@x@a.conj().T)@b.conj().T
    # beta_0(t)=pi/[2(cosh(pi t)+1)], and rotation parameter t/2.
    # Finite integration tail mass is exactly 1-tanh(pi*T/2).
    bound=8.
    weight=lambda t:np.pi/(2*(np.cosh(np.pi*t)+1))
    mass=float(np.tanh(np.pi*bound/2))
    def averaged(x):
        value,err=quad_vec(lambda t:weight(t)*rotated(x,t),-bound,bound,epsabs=1e-11,epsrel=1e-11)
        return value/mass
    return ks,sigma,petz,averaged,1-mass
def run():
    dim=10;q=.6;lam=(1-q)*q**np.arange(dim)/(1-q**dim)
    omega=np.zeros(dim*dim,complex);omega[np.arange(dim)*(dim+1)]=np.sqrt(lam)
    rho=np.outer(omega,omega.conj());rows=[]
    for k in (0,2,5,9):
        y=np.zeros((dim,dim),complex);y[0,k]=1/np.sqrt(lam[k])
        target=np.zeros(dim*dim);target[k]=1
        prepared=kron(y,np.eye(dim))@omega
        kraus=y/np.linalg.norm(y,2);effect=kraus.conj().T@kraus
        other=matrix_function(np.eye(dim)-effect,lambda w:np.sqrt(np.maximum(w,0)))
        avg=sum(kron(a,np.eye(dim))@rho@kron(a.conj().T,np.eye(dim)) for a in (kraus,other))
        rows.append(dict(target_B_energy=k,operator_norm=float(np.linalg.norm(y,2)),
             success_probability=float(lam[k]),preparation_error=float(np.linalg.norm(prepared-target)),
             no_signal_trace_distance=trace_distance(partial_trace(avg,[dim,dim],[1]),np.diag(lam))))
    ks,sigma,petz,avg,tail=recovery_model()
    rn=lambda r:avg(channel(ks,r))
    sm=superop(rn,2);heis=sm.conj().T
    examples=[]
    for eps in (.04,.08,.16):
        r=sigma+eps*Z/2;nr=channel(ks,r);rec=avg(nr)
        loss=relative_entropy(r,sigma)-relative_entropy(nr,channel(ks,sigma))
        fid=root_fidelity(r,rec)
        examples.append(dict(epsilon=eps,entropy_loss=loss,recovered_distance=trace_distance(r,rec),
             fidelity=fid,fidelity_bound=-2*np.log(fid),petz0_distance=trace_distance(r,petz(nr))))
    return dict(schmidt_preparation=rows,schmidt_weights=lam.tolist(),
       recovery=dict(eta=.7,reference_state_error=trace_distance(rn(sigma),sigma),
       idempotence_error=float(np.linalg.norm(sm@sm-sm,2)),
       heisenberg_unital_error=float(np.linalg.norm(heis@vec(I2)-vec(I2))),
       superoperator_rank=int(np.linalg.matrix_rank(sm)),
       quadrature_tail_mass=tail,examples=examples),
       scope='Type-I Schmidt preparation illustrates resources, not spacetime. Averaged recovery fixes a reference state but is not a projection.')
if __name__=='__main__':save6('preparation_recovery',run())
