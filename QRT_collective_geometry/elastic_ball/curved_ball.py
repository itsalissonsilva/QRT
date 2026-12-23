"""Curved-ball responses of the calibrated unpinned BCC link oscillator vacuum."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import cholesky, eigvalsh
from scipy.optimize import brentq
from scipy.special import xlogy
from scipy.stats import qmc
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
MASS, STIFFNESS = .2, 1.072219621216242


class ElasticBox:
    """Store scalar station Fourier kernels. Build edge submatrices on demand."""

    def __init__(self, period):
        self.period = period
        k = 2*np.pi*np.arange(period)/period
        cx = np.cos(k+np.pi/period)
        cy = np.cos(k)
        lam = 8*(1-cx[:,None,None]*cy[None,:,None]*cy[None,None,:])
        base = np.sqrt(MASS*STIFFNESS)
        root = np.sqrt(lam)
        self.diag = (.5/(4*base), 2*base)
        # (f(lambda)-f(16))/(16-lambda), rationalized at the optical degeneracy.
        filters = (.5/(4*base*root*(4+root)), -.5*base/(4+root))
        idx = np.arange(period)
        phase = np.exp(1j*np.pi*idx/period)[:,None,None]
        self.kernels = []
        for coeff in filters:
            field = np.fft.ifftn(coeff)*phase
            assert np.max(abs(field.imag)) < 1e-12
            self.kernels.append(field.real.copy())

    def covariances(self, midpoints):
        # Integer labels refer to midpoints (i+.5,j+.5,k+.5). Every such point
        # labels one BCC link. The orientation of its dy,dz follows site parity.
        sites = midpoints.copy()
        sites[:,1:] += (sites[:,1:]-sites[:,:1]) % 2
        other = 2*midpoints+1-sites
        n = len(sites)
        pos = np.eye(n)*self.diag[0]
        mom = np.eye(n)*self.diag[1]
        for left,right in ((sites,sites),(sites,other),(other,sites),(other,other)):
            dx,dy,dz = [left[:,j,None]-right[None,:,j] for j in range(3)]
            twist = 1-2*((dx//self.period)%2)
            keys = (dx%self.period, dy%self.period,dz%self.period)
            pos += twist*self.kernels[0][keys]
            mom += twist*self.kernels[1][keys]
        return pos,mom


def entropy(x,p):
    if len(x)==0:
        return 0.
    lower = cholesky(x,lower=True,check_finite=False)
    nu = np.sqrt(eigvalsh(lower.T @ p @ lower, check_finite=False))
    assert nu.min() > .5-1e-10
    occ = np.maximum(nu-.5,0.)
    return float(np.sum((1+occ)*np.log1p(occ)-xlogy(occ,occ)))


class BallSampler:
    def __init__(self, box, outer):
        n = int(np.ceil(2*outer))+2
        self.grid = np.indices((2*n+1,)*3,dtype=int).reshape(3,-1).T-n
        self.box = box

    def inclusion(self, ordinates, inner, outer, at_inner):
        # Translation-averaged shape derivative. Condition a [111] midpoint
        # at the origin to be on the moving sphere; orient its outward normal.
        mu,phi = 2*ordinates[0]-1,2*np.pi*ordinates[1]
        n = np.array([mu,np.sqrt(1-mu**2)*np.cos(phi),np.sqrt(1-mu**2)*np.sin(phi)])
        center = -(inner if at_inner else outer)*n
        rad2 = np.sum((self.grid-center)**2,axis=1)
        selected = (rad2<outer**2)&np.any(self.grid!=0,axis=1)
        sites = self.grid[selected]
        small = rad2[selected]<inner**2
        # New oscillator is last; all increments measured on the same state.
        x,p = self.box.covariances(np.vstack((sites,np.zeros((1,3),dtype=int))))
        def increment(which):
            ix = np.r_[np.flatnonzero(which),len(sites)]
            xa,pa = x[np.ix_(ix,ix)],p[np.ix_(ix,ix)]
            return entropy(xa,pa)-entropy(xa[:-1,:-1],pa[:-1,:-1])
        # E=1/2[S(inner)+S(outer)-S(collar)] by purity. Increasing inner
        # places the oscillator inside and removes it from the collar.
        coll = increment(~small)
        if at_inner:
            return (increment(small)+coll)/2
        return (increment(np.ones_like(small))-coll)/2

    def measurement(self,center,inner,outer):
        rad2 = np.sum((self.grid-center)**2,axis=1)
        keep = rad2<outer**2
        subset = rad2[keep]<inner**2
        x,p = self.box.covariances(self.grid[keep])
        def cut(s):
            return entropy(x[np.ix_(s,s)],p[np.ix_(s,s)])
        return (cut(subset)+entropy(x,p)-cut(~subset))/2


def geometry(R,eps,k):
    # k=c R^2 is dimensionless. Hold volume of the material radius R fixed.
    volume = lambda A: 3*quad(lambda s:s*s/(A+k*s*s)**3,0.,1.)[0]
    A = brentq(lambda A:volume(A)-1,.6,1.4,xtol=1e-14)
    def coordinate(distance):
        fn = lambda r: quad(lambda x:1/(A+k*(x/R)**2),R,r)[0]-distance
        return brentq(fn,.05*R,2*R+eps,xtol=2e-14)
    return coordinate(-eps/2),coordinate(eps/2),4*np.pi*R**2/(A+k)**2,volume(A)


def surface_slopes(box,R,eps,power,reps):
    a=eps/2
    inner,outer=R-a,R+a
    sampler = BallSampler(box,outer)
    def velocity(s):
        return .4*s+s*s/R+s**3/(3*R**2)
    slopes=[]
    for seed in range(reps):
        dirs=qmc.Sobol(2,scramble=True,seed=3837+seed).random_base2(power)
        sample=[]
        for at_inner,r in ((True,inner),(False,outer)):
            jumps=[sampler.inclusion(n,inner,outer,at_inner) for n in dirs]
            sample.append(float(4*np.pi*r*r*np.mean(jumps)))
        slopes.append(sample)
    grads=np.asarray(slopes)
    boundary=grads.sum(axis=1)
    actual=grads @ np.array([velocity(-a),velocity(a)])
    predicted=-.4*R*boundary
    dilation=grads@np.array([inner,outer])
    finite=1-5*eps**2/(12*R**2)
    np.testing.assert_allclose(actual,finite*predicted+(.4+a*a/(3*R**2))*dilation,atol=2e-11)
    direct=(geometry(R,eps,1e-5)[2]-geometry(R,eps,-1e-5)[2])/2e-5
    np.testing.assert_allclose(direct,-16*np.pi*R**2/5,rtol=1e-8)
    def stats(values):
        return dict(mean=float(np.mean(values)),replicate_se=float(np.std(values,ddof=1)/np.sqrt(reps)))
    return dict(period=box.period,radius=R,gap=eps,replicate_samples=len(dirs),replicates=reps,
                input_boundary_derivatives=slopes,flat_eta=stats(boundary/(8*np.pi*R)),
                actual_slope=stats(actual),area_prediction=stats(predicted),
                difference=stats(actual-predicted),dilation_slope=stats(dilation),
                actual_over_prediction=float(actual.mean()/predicted.mean()),
                continuum_ratio=finite,area_slope=direct)


def check_real_space():
    from itertools import product
    L=6
    allsites=[r for r in product(range(L),repeat=3) if r[0]%2==r[1]%2==r[2]%2]
    index={v:i for i,v in enumerate(allsites)}
    inc=np.zeros((len(allsites),L**3))
    labels=np.array(list(product(range(L),repeat=3)))
    for col,mid in enumerate(labels):
        site=mid.copy()
        site[1:]+=(site[1:]-site[0])%2
        end=2*mid+1-site
        inc[index[tuple(site%L)],col]=1
        inc[index[tuple(end%L)],col]=1 if end[0]<L else -1
    lam,v=np.linalg.eigh(16*np.eye(L**3)-inc.T@inc)
    w=np.sqrt(MASS*STIFFNESS*lam)
    direct=((v*(.5/w))@v.T,(v*(.5*w))@v.T)
    fft=ElasticBox(L).covariances(labels)
    err=max(float(np.max(abs(a-b))) for a,b in zip(direct,fft))
    assert err<1e-12
    return err


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--power',type=int,default=4)
    parser.add_argument('--reps',type=int,default=4)
    parser.add_argument('--refine',action='store_true',help='Refine the reported R=2.5, gap=2 result.')
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        err=check_real_space()
        if args.refine:
            row=surface_slopes(ElasticBox(48),2.5,2.,6,6)
            (HERE/'refined.json').write_text(json.dumps(row,indent=2)+'\n',encoding='utf-8')
            print(row['actual_slope'],row['difference'])
            return
        rows=[]
        for L,R,eps in ((48,2.5,1.),(48,2.5,2.),(48,3.5,1.),(48,3.5,2.),(80,2.5,2.)):
            row=surface_slopes(ElasticBox(L),R,eps,args.power,args.reps)
            rows.append(row)
            print(L,R,eps,row['actual_slope'],row['area_prediction'],row['difference'],flush=True)
            (HERE/'results.json').write_text(json.dumps(dict(real_space_error=err,rows=rows),indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
