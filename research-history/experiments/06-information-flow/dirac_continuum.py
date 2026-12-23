"""Controlled local quantum-walk continuum and held-out covariance/causality tests."""
from common6 import *
def symbol(k,a,m=.7,v=1):
    return expm(-1j*m*a*X)@expm(-1j*v*k*a*Z)
def effective_h(k,a,m=.7,v=1):
    u=symbol(k,a,m,v);c=float(np.trace(u).real/2)
    w=np.array([(1j*np.trace(p@u)/2).real for p in (X,Y,Z)])
    s=np.linalg.norm(w)
    return np.arctan2(s,c)/a*sum(x*p for x,p in zip(w/s,(X,Y,Z)))
def energy(k,a,m=.7,v=1):
    # atan2 avoids acos precision loss at small spacing.
    h=effective_h(k,a,m,v);return float(np.linalg.eigvalsh(h)[-1])
def continuum_rows():
    m=.7;t=2.;ks=np.linspace(-2,2,161);rows=[]
    for a in (.2,.1,.05,.025):
        n=round(t/a);ev=gen=cov=project=disp=0.
        for k in ks:
            h=m*X+k*Z;ha=effective_h(k,a,m)
            ev=max(ev,np.linalg.norm(np.linalg.matrix_power(symbol(k,a,m),n)-expm(-1j*t*h),2))
            gen=max(gen,np.linalg.norm(ha-h,2))
            project=max(project,np.linalg.norm(ha/energy(k,a,m)-h/np.sqrt(m*m+k*k),2)/2)
            disp=max(disp,abs(energy(k,a,m)**2-m*m-k*k))
        massshell=0.
        for k in (-1.7,-.8,.35,1.4):
            e=energy(k,a,m)
            for eta in (.2,.6):
                ep=e*np.cosh(eta)-k*np.sinh(eta);kp=k*np.cosh(eta)-e*np.sinh(eta)
                s=expm(-eta*Z/2)
                d=X@(e*I2-effective_h(k,a,m));dp=X@(ep*I2-effective_h(kp,a,m))
                cov=max(cov,np.linalg.norm(s@d@np.linalg.inv(s)-dp,2))
                massshell=max(massshell,abs(2*(np.cos(a*ep)-np.cos(a*m)*np.cos(a*kp))/a**2))
        rows.append(dict(a=a,time=t,momentum_band=2.,evolution_error=float(ev),
             analytic_evolution_bound=t*a*m*2,generator_error=float(gen),
             vacuum_projector_error=float(project),mass_shell_error=float(disp),
             heldout_spinor_covariance_error=float(cov),heldout_boost_dispersion_error=float(massshell)))
    return rows
def realspace_walk(cells,a,m=.7,v=1):
    shift=np.zeros((2*cells,2*cells),complex)
    for j in range(cells):
        shift[2*((j+v)%cells),2*j]=1
        shift[2*((j-v)%cells)+1,2*j+1]=1
    return np.kron(np.eye(cells),expm(-1j*m*a*X))@shift
def run():
    cells=101;steps=18;u=realspace_walk(cells,.1)
    psi=np.zeros(2*cells,complex);origin=cells//2;psi[2*origin]=1
    out=np.linalg.matrix_power(u,steps)@psi
    probs=np.sum(abs(out.reshape(cells,2))**2,axis=1)
    outside=abs(np.arange(cells)-origin)>steps
    # Geometry-label removal with retained operational port projectors.
    cells2=11;uu=realspace_walk(cells2,.1);rng=np.random.default_rng(620)
    g=haar(2*cells2,rng);ug=g@uu@g.conj().T;perm=rng.permutation(cells2)
    ports=[np.diag(np.repeat(np.eye(cells2)[j],2)) for j in perm]
    pg=[g@p@g.conj().T for p in ports]
    weights=lambda unit,ps:np.array([[np.trace(p@unit@q@unit.conj().T).real/2 for q in ps] for p in ps])
    w=weights(uu,ports);wg=weights(ug,pg)
    generic=weights(haar(2*cells2,rng),ports)
    neg=[]
    for a in (.1,.05,.025):
        k=1.1;e=energy(k,a,v=2);eta=.4
        ep=e*np.cosh(eta)-k*np.sinh(eta);kp=k*np.cosh(eta)-e*np.sinh(eta)
        neg.append(dict(a=a,v=2,wrong_common_metric_residual=float(abs(ep**2-4*kp**2-.7**2))))
    return dict(continuum=continuum_rows(),causal_support=dict(cells=cells,steps=steps,
       outside_probability=float(probs[outside].sum()),norm=float(probs.sum()),boundary_reached=False),
       port_reconstruction=dict(cells=cells2,permutation=perm.tolist(),
           degree_per_port=np.sum(w>1e-8,axis=1).tolist(),
           generic_degree=np.sum(generic>1e-8,axis=1).tolist(),
           conjugation_error=float(np.max(abs(w-wg)))),
       unequal_velocity_negative_control=neg,
       scope='Spatial shift, cells, two components and time step are supplied. Lorentzian continuum is controlled reconstruction, not background-independent locality selection.')
if __name__=='__main__':save6('dirac_continuum',run())
