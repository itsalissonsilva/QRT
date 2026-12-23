"""One real Gaussian quantum measure: vacuum, reduced kernel, cyclic gluing and determinant."""
import numpy as np
from scipy.linalg import eigh
from common import save

def potential(n,mass,coupling):
    v=np.eye(n)*mass**2
    for i in range(n-1):
        v[i,i]+=coupling;v[i+1,i+1]+=coupling;v[i,i+1]-=coupling;v[i+1,i]-=coupling
    return v

def kernel_data(v,region):
    w,u=eigh(v)
    if w.min()<=0:raise ValueError('Strictly positive oscillator potential required')
    omega=(u*np.sqrt(w))@u.T;x=(u*(.5/np.sqrt(w)))@u.T;p=omega/2
    aidx=np.array(region);bidx=np.array([i for i in range(len(v)) if i not in region])
    wa=omega[np.ix_(aidx,aidx)];wb=omega[np.ix_(bidx,bidx)];wab=omega[np.ix_(aidx,bidx)]
    d=wab@np.linalg.solve(wb,wab.T);a=wa-d/2;b=d/2
    xa=x[np.ix_(aidx,aidx)];pa=p[np.ix_(aidx,aidx)]
    xx,uu=eigh(xa);root=(uu*np.sqrt(xx))@uu.T
    nu=np.sqrt(eigh(root@pa@root,eigvals_only=True))
    if np.min(nu)<.5-1e-11:raise ValueError('Uncertainty violation')
    return a,b,nu,xa,pa

def cyclic_logz(a,b,n):
    k=len(a);q=np.kron(np.eye(n),2*a)
    for j in range(n):
        jj=slice(j*k,(j+1)*k);r=(j+1)%n;rr=slice(r*k,(r+1)*k)
        q[jj,rr]-=b;q[rr,jj]-=b.T
    sign,det=np.linalg.slogdet(q)
    if sign<=0:raise ValueError('Replica kernel not positive')
    return n*(np.linalg.slogdet(a-b)[1]-k*np.log(np.pi))/2+n*k*np.log(2*np.pi)/2-det/2

def nu_logz(nu,n):
    return float(-np.log((nu+.5)**n-(nu-.5)**n).sum())

def nu_entropy(nu):
    return float(sum((v+.5)*np.log(v+.5)-(v-.5)*np.log(v-.5) for v in nu if v>.5+1e-14))

def run():
    rows=[]
    for mass in (.5,1.3):
        for coupling in (.3,1.):
            v=potential(4,mass,coupling)
            for region in ([0],[0,1]):
                a,b,nu,xa,pa=kernel_data(v,region)
                checks=[dict(n=n,glued_logZ=cyclic_logz(a,b,n),state_logZ=nu_logz(nu,n),
                   error=abs(cyclic_logz(a,b,n)-nu_logz(nu,n))) for n in (1,2,3,4)]
                eps=1e-5;sd=-(nu_logz(nu,1+eps)-nu_logz(nu,1-eps))/(2*eps)
                rows.append(dict(mass=mass,coupling=coupling,region=region,symplectic_eigenvalues=nu.tolist(),
                  entropy=nu_entropy(nu),replica_entropy=sd,checks=checks))
    # Physical-time path integral with a fixed lattice spacing across replicas.
    omega=np.sqrt(eigh(potential(4,.7,.8),eigvals_only=True));beta=1.3
    exact=lambda b:float(-np.log(2*np.sinh(b*omega/2)).sum())
    thermal=[]
    for nt in (16,32,64,128):
        spacing=beta/nt
        def logzgrid(n):
            eig=4*np.sin(np.pi*np.arange(n*nt)/(n*nt))[:,None]**2+spacing**2*omega[None,:]**2
            return float(-np.log(eig).sum()/2)
        z1=logzgrid(1);z2=logzgrid(2)
        thermal.append(dict(time_slices=nt,spacing=spacing,logZ=z1,continuum_logZ=exact(beta),
          logZ_error=abs(z1-exact(beta)),normalized_replica_logZ=z2-2*z1,
          continuum_replica_logZ=exact(2*beta)-2*exact(beta)))
    # State-sensitive exact Gaussian comparison, with one accessible oscillator.
    v=potential(2,.8,.7);a,b,nu,x,p=kernel_data(v,[0]);kap=np.log((nu[0]+.5)/(nu[0]-.5))
    gq=kap*np.sqrt(p[0,0]/x[0,0]);gp=kap*np.sqrt(x[0,0]/p[0,0])
    coherent=[]
    for amp in (.05,.1,.2):
        coherent.append(dict(displacement=amp,delta_entropy=0.,relative_entropy=gq*amp**2/2,
          modular_energy_change=gq*amp**2/2,global_physical_energy_change=v[0,0]*amp**2/2))
    return dict(vacuum_replica=rows,thermal_determinant=thermal,coherent_perturbations=coherent,
      one_mode_modular_quadratic=dict(q_coefficient=float(gq),p_coefficient=float(gp)),
      scope='One supplied oscillator graph; its Euclidean Gaussian measure determines all entries. No gravity or dynamically selected regions are inferred.')

if __name__=='__main__':save('gaussian_replica',run())
