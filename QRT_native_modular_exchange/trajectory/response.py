"""Material sphere shape derivatives and native affine-clock response at fixed volume."""
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.special import entr
from scipy.stats import qmc
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
R = .5
GAP = .14
BMAX = .12
PHASE = np.pi/3
DIMENSION = 384*2001
EDGES = np.array(list(product((-1,1), repeat=3)))
SX = np.array([[0,1],[1,0]])
SY = np.array([[0,-1j],[1j,0]])
SZ = np.diag([1,-1])
ALPHA = np.array([np.kron(SX,p) for p in [SX,SY,SZ]])
BETA = np.kron(SZ,np.eye(2))


def sphere(b, radius):
    return np.sinh(b*radius)/b, 2*np.sinh(b*radius/2)**2/b


def geometry(phase, gap=GAP):
    b = BMAX*np.sin(phase)
    # The sinh integral keeps the volume solve stable for small bR.
    def volume(r):
        return 4*np.pi*quad(lambda s:(np.sinh(b*s)/b)**2,0,r,epsabs=1e-14)[0]
    target = 4*np.pi*R**3/3
    ell = brentq(lambda r:volume(r)-target,R/2,1.1*R,xtol=1e-14)
    radii, centers = np.array([sphere(b,ell+s) for s in [-gap/2,0,gap/2]]).T
    wvol = quad(lambda r:4*np.pi*(np.sinh(b*r)/b)**2*
                (2*np.sinh(b*(ell+r)/2)*np.sinh(b*(ell-r)/2)/(b*np.sinh(b*ell))),0,ell)[0]
    return dict(b=b, proper_radius=ell, volume=volume(ell), area=4*np.pi*radii[1]**2,
                radii=radii, centers=centers, lapse_integral=wvol)


def overlap(u,v,d):
    if d>=u+v:
        return 0.
    if d<=abs(u-v):
        return 4*np.pi*min(u,v)**3/3
    return np.pi*(u+v-d)**2*(d*d+2*d*(u+v)-3*(u-v)**2)/(12*d)


def categories(geo,a):
    inside,_,outside = geo["radii"]
    shift = np.array([geo["centers"][2]-geo["centers"][0],0.,0.])
    vol_i = 4*np.pi*inside**3/3
    vol_o = 4*np.pi*outside**3/3
    # Directed counts from the starting site of an edge. Each crossing has
    # exactly one inner (or collar) endpoint, so no extra factor of two occurs.
    outer,bridge,from_collar = 0.,0.,0.
    for edge in EDGES*a:
        oo = overlap(outside,outside,np.linalg.norm(edge))
        io = overlap(inside,outside,np.linalg.norm(edge-shift))
        outer += vol_o-oo
        bridge += vol_i-io
        from_collar += (vol_o-vol_i)-(oo-io)
    density = 1/(4*a**3)
    return density*np.array([outer,bridge,from_collar])


def flat_density(a):
    # Uniform normals of the sphere, same proper gap and same untuned detector.
    length = np.sqrt(3)*a
    return np.log(DIMENSION)*max(length-GAP,0)**2/(2*length*a**3)


class Sea:
    def __init__(self, period):
        self.period = period
        q = 2*np.pi*np.arange(period)/period
        x,y,z = np.meshgrid(q+np.pi/period,q,q,indexing="ij",sparse=True)
        cx,cy,cz = np.cos(x),np.cos(y),np.cos(z)
        coeff = np.stack([-np.sin(x)*cy*cz,-cx*np.sin(y)*cz,-cx*cy*np.sin(z),.5*(1-cx*cy*cz)],axis=-1)
        coeff /= np.linalg.norm(coeff,axis=-1)[...,None]
        self.kernel = -.5*np.fft.ifftn(coeff,axes=(0,1,2))
    def restrict(self, sites):
        delta = sites[:,None,:]-sites[None,:,:]
        ind = tuple(np.moveaxis(delta % self.period,-1,0))
        k = self.kernel[ind]*np.exp(1j*np.pi*delta[:,:,0]/self.period)[:,:,None]
        C = np.einsum("ija,ast->isjt",k,[*ALPHA,BETA]).reshape(4*len(sites),-1)
        return C+np.eye(len(C))*.5


def material_sites(reach):
    return np.array([p for p in product(range(-reach,reach+1),repeat=3)
                     if p[0]%2==p[1]%2==p[2]%2])


def entropy(c):
    if not len(c):
        return 0.
    eig = eigvalsh(c,check_finite=False)
    assert eig.min()>-2e-12 and eig.max()<1+2e-12
    eig = np.clip(eig,0,1)
    return np.sum(entr(eig)+entr(1-eig))


def measure_jumps(sea, radius, a, power, repeats=6):
    # Translation integral differentiated on its moving sphere: condition
    # one station to lie exactly at contact, and integrate its entropy jump.
    rr = radius/a
    sites = material_sites(int(np.ceil(2*rr))+1)
    sites = sites[np.linalg.norm(sites,axis=1)<2*rr+1e-10]
    sites = np.vstack((sites[np.any(sites!=0,axis=1)],np.zeros(3,int)))
    full = sea.restrict(sites)
    jumps = []
    for rep in range(repeats):
        pts = qmc.Sobol(2,scramble=True,seed=3900+rep).random_base2(power)
        z = 2*pts[:,0]-1
        phi = 2*np.pi*pts[:,1]
        normals = np.column_stack((np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z))
        values=[]
        for axis in normals:
            included = np.sum((sites+axis*rr)**2,axis=1)<rr*rr
            included[-1] = True
            dof = np.flatnonzero(np.repeat(included,4))
            c = full[np.ix_(dof,dof)]
            values.append(entropy(c)-entropy(c[:-4,:-4]))
        jumps.append(4*np.pi*radius**2*np.mean(values)/(4*a**3))
    return np.array(jumps)


def fixed_mask_check(sea,a,geo,region):
    r = geo["radii"][region]
    center = geo["centers"][region]
    all_sites = material_sites(int(np.ceil((r+abs(center))/a))+2)
    # Use one fixed generic lattice registration; all support memberships
    # persist through an open interval around the chosen native clock phase.
    offset = a*np.array([.121,.274,.355])
    def masks(time):
        g = geometry(time)
        x = a*all_sites + offset - np.array([g["centers"][region],0,0])
        return np.linalg.norm(x,axis=1)<g["radii"][region]
    inside = masks(PHASE)
    assert all(np.array_equal(inside,masks(PHASE+dt)) for dt in [-1e-4,1e-4])
    coords = all_sites[inside]
    # h restriction needs the complete first-neighbor halo to compute
    # [h,C] inside the cut without assuming the truncated Hamiltonian acts alone.
    halo = np.unique(np.vstack([coords,*(coords+d for d in EDGES)]),axis=0)
    index = {tuple(p):i for i,p in enumerate(halo)}
    c = sea.restrict(halo)
    cols = 4*np.array([index[tuple(p)] for p in coords])[:,None]+np.arange(4)
    cols = cols.ravel()
    h = np.zeros((len(cols),4*len(halo)),complex)
    for i,p in enumerate(coords):
        row = slice(4*i,4*i+4)
        j = index[tuple(p)]
        x = a*p[0]+offset[0]
        h[row,4*j:4*j+4] = .5*(1+geo["b"]*x)*BETA/a
        for d in EDGES:
            j = index[tuple(p+d)]
            g = 1+geo["b"]*(x+a*d[0]/2)
            h[row,4*j:4*j+4] = g*(1j*np.einsum("i,ijk->jk",d,ALPHA)-.5*BETA)/(8*a)
    hc = h@c[:,cols]
    cdot = -1j*(hc-hc.conj().T)
    values,U = np.linalg.eigh(c[np.ix_(cols,cols)])
    assert values.min()>0 and values.max()<1
    kvals = np.log1p(-values)-np.log(values)
    slope = float(np.dot(kvals, np.einsum("ij,ij->j",U.conj(),cdot@U).real))
    return dict(stations=len(coords),covariance_dot_norm=np.linalg.norm(cdot),
                matter_modular_response=slope)


def main():
    initial = geometry(PHASE)
    out = []
    with threadpool_limits(limits=1):
        sea = Sea(48)
        for a,power in [(.25,7),(.2,6),(.125,4)]:
            step = .0001
            minus,plus = (geometry(PHASE+h) for h in (-step,step))
            velocities = (plus["radii"]-minus["radii"])/(2*step)
            area_dot = (plus["area"]-minus["area"])/(2*step)
            lapse_area = 6*initial["b"]*BMAX*np.cos(PHASE)*initial["lapse_integral"]
            np.testing.assert_allclose(area_dot,lapse_area,rtol=2e-6)
            eta = flat_density(a)
            counts = categories(initial,a)
            count_dot = (categories(plus,a)-categories(minus,a))/(2*step)
            np.testing.assert_allclose(count_dot[0],count_dot[1]+count_dot[2],atol=2e-8)
            md = measure_jumps(sea,initial["radii"][1],a,power)*velocities[1]
            my = measure_jumps(sea,initial["radii"][2],a,power)*velocities[2]
            sb_out,e,s_loss = count_dot*np.log(DIMENSION)
            j = md+my+sb_out
            loss = my+s_loss
            residual = e-eta*area_dot
            total = j-loss-residual
            np.testing.assert_allclose(total,md+eta*area_dot,atol=3e-7)
            def stats(x):
                return [float(np.mean(x)),float(np.std(x,ddof=1)/np.sqrt(len(x)))]
            checks = [fixed_mask_check(sea,a,initial,i) for i in [1,2]]
            dt = 2*np.pi/384
            finite = (categories(geometry(PHASE+dt),a)-categories(geometry(PHASE-dt),a))*np.log(DIMENSION)/(2*dt)
            out.append(dict(spacing=a,period=sea.period,gap=GAP,power=power,replicates=len(md),
                            flat_eta=eta,area_dot=area_dot,area_dot_from_lapse=lapse_area,
                            area_term=eta*area_dot,entropy_per_bridge=np.log(DIMENSION),
                            outer_bridge_collar_counts=counts.tolist(),
                            outer_bridge_collar_count_derivatives=count_dot.tolist(),
                            outer_bridge_collar_entropy_centered_one_tick=finite.tolist(),
                            central_matter_dot=stats(md),outer_matter_dot=stats(my),
                            central_replicates=md.tolist(),outer_replicates=my.tolist(),
                            boundary_statistic_dot=e,J=stats(j),half_L=stats(loss),
                            geometric_residual=residual,balance=stats(total),
                            fixed_mask_commutators=checks))
            print(a, out[-1]["J"],out[-1]["half_L"],residual,out[-1]["balance"],flush=True)
    base = {k:(v.tolist() if isinstance(v,np.ndarray) else v) for k,v in initial.items()}
    data = dict(reference_phase=PHASE,central_flat_volume_radius=R,
                sharp_register_dimension=DIMENSION,geometry=base,experiments=out)
    (HERE/"results.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
