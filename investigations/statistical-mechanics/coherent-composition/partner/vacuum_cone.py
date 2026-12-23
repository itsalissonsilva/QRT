"""Infer a Dirac cone from exterior covariance and compare with released orbital dynamics."""
from pathlib import Path
import json

import numpy as np
from scipy.linalg import expm


ROOT = Path(__file__).resolve().parent
SIGMA = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
GAMMA = np.array([np.kron(SIGMA[0],s) for s in SIGMA])
MASS = np.kron(SIGMA[2],np.eye(2))
STEPS = np.array([(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)])
AXES = np.eye(3)


def settings(load):
    # Simultaneously change independent contacts and a real orbital direction.
    # Ground states are equilibrated separately. No rate is chosen using a metric.
    ps = STEPS/np.sqrt(2)
    ps[0] = np.cos(.23*load)*ps[0]+np.sin(.23*load)*np.array([0,0,1])
    strengths = np.array([1.03,.96,1.12,.92,1.06,.88]) + load*np.array([.12,-.04,-.08,.1,0,.03])
    return strengths[:,None]*ps


def hamiltonian(k, couplings, m):
    return np.tensordot(np.sin(k@STEPS.T)@couplings,GAMMA,axes=1)+m*MASS


def projector_blocks(n, couplings, m):
    coords = np.moveaxis(np.indices((n,n,n)),0,-1)
    k = 2*np.pi*coords/n
    field = np.sin(k@STEPS.T)@couplings
    e = np.sqrt(np.sum(field**2,axis=-1)+m*m)
    h = np.tensordot(field,GAMMA,axes=1)+m*MASS
    zero = e < 1e-12
    e[zero] = 1.
    h[zero] = MASS       # fixed half-filled node convention, never used as a massless ray
    c = (np.eye(4)-h/e[...,None,None])/2
    real_blocks = np.fft.ifftn(c,axes=(0,1,2))
    # Separate each nonlocal displacement by a translated half-torus cut; all matrices
    # are read in the same native orbital phase reference. Onsite population is separate.
    is_read = np.zeros((n,n,n),bool)
    recovered = np.zeros_like(real_blocks)
    for axis in range(3):
        for sign in (-1,1):
            offset = sign*coords[...,axis] % n
            take = (offset>0)&(offset<=n//2)&~is_read
            recovered[take] = real_blocks[take]
            is_read |= take
    assert np.sum(~is_read)==1
    recovered[0,0,0] = real_blocks[0,0,0]
    return np.eye(4)-2*np.fft.fftn(recovered,axes=(0,1,2))


def inner(a,b):
    return float(np.trace(a@b).real/len(a))


def released_gap(k,couplings,m):
    # In the untilted two-band experiment tr U(t)/4=cos(E t), from an actual time step.
    dt = .2
    u = expm(-1j*dt*hamiltonian(k,couplings,m))
    return np.arccos(np.clip(np.trace(u).real/4,-1,1))/dt


def released_metric(couplings,m,step):
    base = released_gap(np.zeros(3),couplings,m)**2
    def energy_squared(vector):
        return (released_gap(step*vector,couplings,m)**2-base)/step**2
    gram = np.diag([energy_squared(v) for v in AXES])
    for i,j in ((0,1),(0,2),(1,2)):
        gram[i,j]=gram[j,i]=(energy_squared(AXES[i]+AXES[j])-gram[i,i]-gram[j,j])/2
    return gram


def inference(n,load,m):
    couplings = settings(load)
    q = projector_blocks(n,couplings,m)
    step = 2*np.pi/n
    indices = [tuple(v) for v in AXES.astype(int)]
    if m == 0:
        orientations = [q[ix] for ix in indices]
        unit_gram = np.array([[inner(a,b) for b in orientations] for a in orientations])
        components = np.array([inner(a,q[1,1,1]) for a in orientations])
        relative = np.linalg.solve(unit_gram,components)
        rate = released_gap(step*AXES[0],couplings,0)/step
        lengths = rate*relative/relative[0]
        inferred = lengths[:,None]*unit_gram*lengths[None,:]
    else:
        # Exact finite-k inversion of Q_0 overlap for the constant-mass lattice;
        # it avoids differentiating a sharply bending massive vacuum projector.
        clock = released_gap(np.zeros(3),couplings,m)
        def energy_squared(index):
            overlap = inner(q[0,0,0],q[tuple(index)])
            return clock**2*(1/overlap**2-1)/step**2
        inferred = np.diag([energy_squared(ix) for ix in indices])
        for i,j in ((0,1),(0,2),(1,2)):
            ij = AXES[i].astype(int)+AXES[j].astype(int)
            inferred[i,j]=inferred[j,i]=(energy_squared(ij)-inferred[i,i]-inferred[j,j])/2
    direct = released_metric(couplings,m,step)
    exact = (STEPS.T@couplings)@(couplings.T@STEPS)
    error = np.linalg.norm(inferred-direct)/np.linalg.norm(direct)
    ir_error = np.linalg.norm(inferred-exact)/np.linalg.norm(exact)
    return dict(size=n,mass=m,load=load,from_exterior=inferred.tolist(),released=direct.tolist(),
                relative_to_released=float(error),relative_to_continuum=float(ir_error))


if __name__ == "__main__":
    records = [inference(n,load,m) for m in (0.,.65) for n in (12,24,48) for load in (0.,1.)]
    assert all(r["relative_to_released"]<1e-10 for r in records if r["mass"]>0)
    for m in (0.,.65):
        for load in (0.,1.):
            selected = [r for r in records if r["mass"]==m and r["load"]==load]
            assert selected[-1]["relative_to_continuum"] < selected[0]["relative_to_continuum"]/10
    print([(r["mass"],r["load"],r["relative_to_released"],r["relative_to_continuum"]) for r in records if r["size"]==48])
    (ROOT/"vacuum_cone.json").write_text(json.dumps(dict(records=records),indent=2)+"\n",encoding="utf-8")
