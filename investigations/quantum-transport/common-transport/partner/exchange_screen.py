"""Ground covariance, native inclusive/elastic transfer, price Gram and axial Jacobi screen."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh, sqrtm
from scipy.integrate import solve_ivp
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
PORT = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], dtype=float)
D = np.array([1.,-1.])/np.sqrt(2.)
OMEGA = 1.
GAMMA = .6
R0 = np.arctanh(GAMMA/OMEGA)/2
N0 = np.sinh(R0)**2
U0 = np.exp(2*R0)/2
RHO = .25  # one crossing of each port species per four material area units
ETA = RHO*np.log1p(1/N0)*np.sinh(2*R0)
BIAS = .0001


def entropy(n):
    return np.log1p(n)+n*np.log1p(1/n)


def quadratic(source):
    diag=np.diag([OMEGA-source,OMEGA])
    off=np.array([[0,GAMMA],[GAMMA,0]])
    return diag+off,diag-off


def bond(source, coupling=None):
    # Dimensionless oscillator quadratures [q,p]=i. Use independent
    # normal-mode diagonalization to read the carrier and the matter receiver.
    v,m=quadratic(source)
    root=sqrtm(m)
    freq2,basis=eigh(root@v@root)
    q=(root@basis/np.sqrt(freq2)) @ (root@basis).T / 2
    dual=np.linalg.solve(root,basis)
    p=(dual*np.sqrt(freq2))@dual.T/2
    occ=np.sqrt(q[0,0]*p[0,0])-.5
    u=D@q@D
    entry=dict(occupation=occ,entropy=entropy(occ),transfer=u,raw_gain=np.sqrt(3)*u,
               native_energy=.5*(np.sum(quadratic(0)[0]*q)+np.sum(quadratic(0)[1]*p))-OMEGA,
               lowest_gap=np.sqrt(freq2[0]))
    if coupling is not None:
        energies=[]
        for sign in (-1.,1.):
            well=v+2*sign*coupling*np.outer(D,D)
            energies.append(np.sqrt(eigh(root@well@root,eigvals_only=True)).sum()/2)
        entry["elastic_from_doublet"]=(energies[1]-energies[0])/(2*coupling)
    return entry


def shape(x,label,axis,derivative=0):
    # Functions and all the derivatives needed below vanish outside their support.
    def bump(center,width):
        t=(x-center)/width
        if abs(t)>=1:
            return 0.
        u=1-t*t
        if derivative==0:return u**6
        if derivative==1:return -12*t*u**5/width
        return (-12*u**5+120*t*t*u**4)/width**2
    if label=="single":
        return np.array([1.,.45,-.15,.62])*bump(.46,.30)
    if label=="equal_opposite":
        return np.array([1.,-1.,-1.,1.])*bump(.50,.35)
    return np.array([.8,-.35,.27,.16])*bump(.38,.21)-np.array([.21,.67,-.32,.85])*bump(.65,.23)


def price(gains):
    r=1/np.array(gains)
    floating=np.diag(r)-np.outer(r,r)/r.sum()
    cov=PORT.T@floating
    return cov@cov.T/4


def meters(bias,z,label,axis):
    results=[bond(bias*b) for b in shape(z,label,axis)]
    raw=np.array([r["raw_gain"] for r in results])/(np.sqrt(3)*U0)
    elastic=np.array([r["transfer"] for r in results])/U0
    velocity=(PORT.T*elastic)@PORT/4
    gram=price(raw)
    assert np.max(np.abs(gram-np.linalg.inv(velocity@velocity)))<5e-13
    return gram,velocity@velocity,sum(-RHO*(r["entropy"]-entropy(N0)) for r in results)


def connection(h,dh,axis):
    inverse=np.linalg.inv(h)
    grad=np.zeros((3,3,3))
    grad[axis]=dh
    coeff=np.empty((3,3,3))
    for j in range(3):
        for k in range(3):
            coeff[:,j,k]=inverse@(grad[j,:,k]+grad[k,:,j]-grad[:,j,k])/2
    return coeff


def ricci_kk(bias,z,label,axis,step=.0008):
    offsets=np.arange(-2,3)*step
    vals=[meters(bias,z+d,label,axis)[0] for d in offsets]
    gamma=[connection(vals[i], (vals[i+1]-vals[i-1])/(2*step),axis) for i in (1,2,3)]
    g=gamma[1]
    dg=(gamma[2]-gamma[0])/(2*step)
    ric=np.empty((3,3))
    for i in range(3):
        for j in range(3):
            ric[i,j]=dg[axis,i,j]-(np.trace(dg[:,:,i]) if j==axis else 0.)
            ric[i,j]+=sum(g[k,i,j]*np.trace(g[:,:,k]) for k in range(3))
            ric[i,j]-=sum(g[k,j,l]*g[l,i,k] for l in range(3) for k in range(3))
    inverse=np.linalg.inv(vals[2])
    k=inverse[:,axis]/np.sqrt(inverse[axis,axis])
    return k@ric@k


def measure(bias,label,axis,affine):
    normal=np.eye(3)[axis]
    screen=np.eye(3)[:,np.arange(3)!=axis]
    # All rays are launched as normals to the same flat entrance. Translation
    # symmetry implies common Hamiltonian flow for the four displaced starts.
    def velocity(_,x):
        inverse=meters(bias,x[axis],label,axis)[1]
        return (inverse@normal)/np.sqrt(normal@inverse@normal)
    flight=solve_ivp(velocity,(0.,1.),np.zeros(3),t_eval=affine,
                     rtol=3e-10,atol=1e-12,max_step=.05)
    assert flight.success
    c,area,curvature=[],[],[]
    for x in flight.y.T:
        gram,_,stat=meters(bias,x[axis],label,axis)
        area.append(np.sqrt(np.linalg.det(screen.T@gram@screen)))
        c.append(stat)
        curvature.append(ricci_kk(bias,x[axis],label,axis))
    return np.array(c),np.array(area),np.array(curvature)


def profile(label,axis):
    affine=np.linspace(0,1,51)
    minus=measure(-BIAS,label,axis,affine)
    plus=measure(BIAS,label,axis,affine)
    completion,area,ricci=[(p-m)/(2*BIAS) for p,m in zip(plus,minus)]
    rslope=GAMMA/(4*(OMEGA**2-GAMMA**2))
    slopes=np.array([[-rslope*shape(v,label,axis,j).sum() for v in affine] for j in range(3)])
    error=max(abs(completion-ETA*area))
    assert error<1e-6
    return dict(profile=label,null_axis="xyz"[axis],affine=affine.tolist(),
                completion=completion.tolist(),proper_area=area.tolist(),curvature=ricci.tolist(),
                predicted_c=(ETA*slopes[0]).tolist(),predicted_c_prime=(ETA*slopes[1]).tolist(),
                predicted_c_second=(ETA*slopes[2]).tolist(),expansion=slopes[1].tolist(),
                direct_area_and_stat_max_defect=error,
                independent_ricci_max_abs_error=max(abs(ricci+slopes[2])),
                priced_area_max_abs_error=max(abs(area-slopes[0])))


def direction(normal):
    n=np.array(normal)/np.linalg.norm(normal)
    projection=PORT@n
    return dict(direction=list(normal),entropy_weights=np.abs(projection).tolist(),
                optical_weights=((3-projection**2)/2).tolist())


def main():
    traces=[profile(label,axis) for label,axis in (("single",2),("two_lobes",2),
                                                 ("equal_opposite",2),("single",0))]
    reference=dict(omega=OMEGA,gamma=GAMMA,occupancy=N0,variance=U0,eta_per_ref_area=ETA,
                   primitive_crossing_density=RHO)
    doublets=[dict(source=s,bare_probe=t,**bond(s,t)) for s in (-.16,0,.21) for t in (.04,.02,.01)]
    controls=[direction(n) for n in ((0,0,1),(1,0,0),(1,1,0),(1,1,1))]
    out=dict(reference=reference,bond_spectrum_and_transfer=doublets,profiles=traces,
             orientations=controls)
    (HERE/"exchange_screen.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    for trace in traces:
        print(trace["profile"],trace["null_axis"],trace["direct_area_and_stat_max_defect"],
              trace["independent_ricci_max_abs_error"],flush=True)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
