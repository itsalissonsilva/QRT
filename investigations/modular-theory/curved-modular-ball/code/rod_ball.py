"""Use pulse-measured, interlayer spectral rods to define 3D station balls."""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse import bsr_matrix
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / '../emergent-geometry/curved-geometry' / 'code'))
from local_tomography import BETA, E, HOP, RW, patch, rod_gram


def material(x, period, amplitude):
    return 1.3 + amplitude * (np.cos(2*np.pi*x/period) - 1)


@lru_cache(maxsize=48)
def rod_profile(P, A):
    # Between two native x layers the four unoriented bond families have their
    # midpoints at the same x. Translation symmetry in y,z allows a common star.
    points, ids, rows, cols, ptr = patch(2)
    sites = rows[:, 0].astype(int)
    signs = rows[:, 1]
    ports = rows[:, 2].astype(int)
    neighbor = [ids[tuple(e if e[0] == 1 else -e)] for e in E]
    init = np.zeros((len(points),4,4),complex)
    init[ids[(0,0,0)]] = np.eye(4)
    n = len(points)*4
    raw = []
    for layer in range(P):
        x = layer + points[:,0]
        blocks = HOP[ports].copy()
        blocks[signs<0] = blocks[signs<0].conj().transpose(0,2,1)
        blocks *= material(x[sites]+rows[:,3],P,A)[:,None,None]
        diagonal = RW*(material(x+.5,P,A)+material(x-.5,P,A))/2
        blocks[signs==0] = diagonal[:,None,None]*BETA
        ham = bsr_matrix((blocks,cols,ptr),shape=(n,n)).tocsr()
        gains = []
        for pulse_time in (.02,.01):
            final = expm_multiply(-1j*pulse_time*ham,init.reshape(n,4),traceA=0)
            prob = (abs(final.reshape(-1,4,4)[neighbor])**2).sum(axis=(1,2))/4
            gains.append(8*np.sqrt(prob/(3+RW**2))/pulse_time)
        raw.append((4*gains[1]-gains[0])/3)
    grams = np.stack([rod_gram(g) for g in raw])
    avg = grams.trace(axis1=1,axis2=2)/3
    assert np.max(abs(grams-avg[:,None,None]*np.eye(3))) < 1e-11
    index = np.sqrt(avg)
    spline = CubicSpline(np.arange(P+1)+.5, np.r_[index,index[0]],bc_type='periodic')
    return spline, np.array(raw)


def radial_distances(targets, n_and_dn, steps=32):
    """Shoot geodesics on the symmetry-reduced x,rho plane. Affine interval [0,1]."""
    target = np.asarray(targets,dtype=float)
    v = target.copy()
    def derivative(q):
        x = q[:,0]
        vx,vy = q[:,2],q[:,3]
        n,dn = n_and_dn(x)
        u = dn/n
        return np.column_stack((vx,vy,u*(vy*vy-vx*vx),-2*u*vx*vy))
    def travel(vectors):
        q = np.column_stack((np.zeros_like(vectors),vectors))
        dt = 1/steps
        for _ in range(steps):
            k1 = derivative(q)
            k2 = derivative(q + dt/2*k1)
            k3 = derivative(q + dt/2*k2)
            k4 = derivative(q + dt*k3)
            q += dt/6*(k1+2*k2+2*k3+k4)
        return q[:,:2]
    size = len(target)
    delta = 2e-5
    for _ in range(8):
        dest = travel(np.vstack([v,v + [delta,0],v + [0,delta]]))
        base = dest[:size]
        residual = target-base
        jac = np.stack(((dest[size:2*size]-base)/delta,
                        (dest[2*size:]-base)/delta),axis=-1)
        if np.max(abs(residual)) < 3e-11:
            break
        v += np.linalg.solve(jac,residual[...,None])[...,0]
    else:
        raise RuntimeError('geodesic shooting failed')
    return float(n_and_dn(0.)[0])*np.linalg.norm(v,axis=1)


def regge_bounds(spline, P, split):
    """Bound all intrinsic distances on a shared-edge Freudenthal triangulation."""
    dx = 1/split
    start = np.arange(P*split)*dx
    finish = start+dx
    left, right = spline(start)**2, spline(finish)**2
    small, large = np.minimum(left,right), np.maximum(left,right)
    # Cubic extrema within a cell must also enter the metric comparison.
    for z in spline.derivative().roots(extrapolate=False):
        if not np.isfinite(z):
            continue
        z = z % P
        i = min(int(z/dx),len(start)-1)
        small[i] = min(small[i],spline(z)**2)
        large[i] = max(large[i],spline(z)**2)
    low, high = 1.,1.
    # Cube axes y and z are interchangeable. Permuting simplex axes changes
    # the position of the single longitudinal edge along the three-edge chain.
    for longitudinal in range(3):
        offsets = np.cumsum([0,*(np.eye(3,dtype=int)[longitudinal])])
        square = {}
        for i in range(4):
            for j in range(i+1,4):
                square[i,j] = (j-i)*spline(start+(offsets[i]+offsets[j])*dx/2)**2
        diag = [square[i,i+1] for i in range(3)]
        g = np.zeros((len(start),3,3))
        for i in range(3):
            g[:,i,i] = diag[i]
        for i in range(2):
            g[:,i,i+1] = g[:,i+1,i] = (square[i,i+2]-diag[i]-diag[i+1])/2
        g[:,0,2] = g[:,2,0] = (square[0,3]-square[0,2]-square[1,3]+square[1,2])/2
        eigen = np.linalg.eigvalsh(g)
        low = min(low,np.min(eigen[:,0]/large))
        high = max(high,np.max(eigen[:,2]/small))
    return np.sqrt(low),np.sqrt(high)


def metric_bounds(spline):
    def critical(d):
        roots=spline.derivative(d).roots(extrapolate=False)
        return np.r_[spline.x,roots[np.isfinite(roots)]]
    minimum=float(min(spline(critical(1))))
    d1=float(max(abs(spline(critical(2),1))))
    d2=float(max(abs(spline(spline.x,2))))
    # K_xT=(n')^2/n^4-n''/n^3 and K_TT=-(n')^2/n^4 for n^2 delta.
    kmax=d1**2/minimum**4+d2/minimum**3
    return minimum,d1,kmax


@lru_cache(maxsize=96)
def ball_details(P, A, R=None):
    P = int(P)
    R = P/8 if R is None else float(R)
    with threadpool_limits(limits=1):
        spline,gains = rod_profile(P,A)
    minimum,first_bound,curvature_bound = metric_bounds(spline)
    # All candidate points for d < R satisfy |p| < R/min n. An extra
    # shell tracks membership stability. No station wraps around the torus.
    radial_bound = np.ceil(R/minimum) + 1.
    max_i = int(radial_bound)
    coords = np.array([v for v in product(range(-max_i,max_i+1),repeat=3)
                       if v[0]%2==v[1]%2==v[2]%2 and np.dot(v,v)<=radial_bound**2],int)
    cases,inverse = np.unique(np.column_stack((abs(coords[:,0]),np.sum(coords[:,1:]**2,axis=1))),
                              axis=0,return_inverse=True)
    targets = np.column_stack((cases[:,0],np.sqrt(cases[:,1])))
    def measured(x):
        return spline(x),spline(x,1)
    def continuum(x):
        j = material(x,P,A)
        return 1/j, (A*2*np.pi/P*np.sin(2*np.pi*x/P))/j**2
    distances = radial_distances(targets, measured)[inverse]
    continuous = radial_distances(targets, continuum)[inverse]
    keep = distances < R
    double_step = radial_distances(targets, measured,64)[inverse]
    shooting_error = float(np.max(abs(double_step-distances)))
    # Certify membership of the piecewise Euclidean metric as well. Refining
    # virtual geometric cells adds no hardware sites or matter degrees of freedom.
    for split in (1,2,4,8,16,32,64,128,256,512,1024):
        lower,upper = regge_bounds(spline,P,split)
        if np.max(upper*(distances[keep]+shooting_error)) < R and np.min(lower*(distances[~keep]-shooting_error)) > R:
            break
    else:
        # For finer virtual meshes bound every tet without materializing it.
        # |(log n^2)'| <= 2 max|n'|/min n from the extrema of the spline.
        D=2*first_bound/minimum
        for _ in range(36):
            split *= 2
            delta=np.expm1(D/split)
            lower,upper=np.sqrt(1-7*delta),np.sqrt(1+7*delta)
            if np.max(upper*(distances[keep]+shooting_error)) < R and np.min(lower*(distances[~keep]-shooting_error)) > R:
                break
        else:
            raise RuntimeError('unresolved Regge boundary at supplied radius')
    injectivity_lower = float(np.pi/np.sqrt(max(curvature_bound,1e-30)))
    assert np.max(distances)<injectivity_lower
    return dict(points=coords[keep],distances=distances[keep],station_count=int(keep.sum()),
                candidate_count=len(coords),P=P,A=A,R=R,
                continuum_membership_disagreements=int(np.sum((continuous<R)!=keep)),
                max_inside_distance_error=float(np.max(abs(continuous[keep]-distances[keep]))),
                min_boundary_margin=float(np.min(abs(distances-R))),
                max_inside=float(np.max(distances[keep])),min_outside=float(np.min(distances[~keep])),
                pulse_gain_error=float(np.max(abs(gains-material(np.arange(P)[:,None]+.5,P,A)))),
                universal_cover_injectivity_lower=injectivity_lower,
                integrator_doubling_delta=shooting_error,regge_subdivisions_per_lattice_step=split,
                regge_distance_ratio_bounds=[float(lower),float(upper)])


def ball_points(P,A,R=None):
    return ball_details(P,A,R)['points'].copy()


def main():
    from geometry import ball_geometry
    records = []
    for P in (24,32,40,48):
        for A in (0.,.15,-.15,.30,-.30):
            d = ball_details(P,A)
            out = {k:v for k,v in d.items() if k not in ('points','distances')}
            out['points'] = d['points'].tolist()
            out['distances'] = d['distances'].tolist()
            other = ball_geometry(P,d['R'],A)
            p_to_d = {tuple(p):s for p,s in zip(other['points'],other['distance'])}
            rod_to_d = {tuple(p):s for p,s in zip(d['points'],d['distances'])}
            out['independent_polar_solver_mask_disagreements'] = len(p_to_d.keys() ^ rod_to_d.keys())
            out['max_distance_difference_vs_polar_solver'] = float(max(abs(d0-p_to_d[p]) for p,d0 in rod_to_d.items() if p in p_to_d))
            records.append(out)
            print(P,A,d['station_count'],d['regge_subdivisions_per_lattice_step'],d['min_boundary_margin'],flush=True)
    dest = ROOT/'results'/'rod_balls.json'
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(records,indent=1,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
