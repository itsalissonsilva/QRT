"""Autonomous path readout. Basis |a,b,c,d>, with a path excitation on c or d."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import expm, null_space
from scipy.sparse import csr_matrix, kron, diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import j0

theta0 = 1.27
states = np.array([list(map(int, f"{i:04b}")) for i in range(16)])
initial = np.where(states[:,2:].sum(1) == 1)[0]
a, b, c, d = states[initial].T
target = np.diag(5/6-(a+b)/3)
identity = np.eye(8)


def theory(time, theta):
    f = j0(2*np.sqrt(3)*time)
    h = np.mean(j0(4*time*np.sin((theta+2*np.pi*np.arange(3))/6)))
    return float(f), float(h)


def exact(time, theta):
    f, h = theory(time, theta)
    return target + np.diag(f*(a+b-1)/3-h*(c-.5))


def build(length, theta, tilt=0.):
    # Each site is a track coordinate with sixteen internal configurations.
    cycle = np.zeros((16,16))
    xy = np.zeros((16,16))
    for i,(x,y,z,w) in enumerate(states):
        cycle[8*y+4*z+2*x+w,i] = 1
        if z != w:
            xy[8*x+4*y+2*w+z,i] = 1
    axis = np.sqrt(1-tilt**2)*xy + tilt*np.diag(states[:,2]-states[:,3])
    rotation = expm(-.5j*theta*axis)
    assert np.allclose(np.diag(states.sum(1))@cycle,cycle@np.diag(states.sum(1)))
    assert np.allclose(np.diag(states.sum(1))@rotation,rotation@np.diag(states.sum(1)))
    seam = (np.arange(-length,length)%3 == 2).astype(float)
    forward = sum(kron(diags(w, -1),csr_matrix(v),format="csr")
                  for w,v in [(1-seam,cycle),(seam,rotation@cycle)])
    return (forward+forward.getH()).tocsr()


def direct(length, theta, times, tilt=0.):
    # Propagate the full eight-column inclusion, without a gauge transformation.
    h = build(length,theta,tilt)
    psi = np.zeros((h.shape[0],8), complex)
    psi[length*16+initial,np.arange(8)] = 1
    last = 0.
    success = np.tile(states[:,2] == 0,2*length+1)
    for time in times:
        psi = expm_multiply((-1j*(time-last))*h,psi,traceA=0.)
        last = time
        assert np.linalg.norm(psi.conj().T@psi-identity) < 2.e-10
        block = psi[success,:]
        yield time,block.conj().T@block


def summary(length,theta,time,e):
    f,h = theory(time,theta)
    wanted = abs(f)/3+abs(h)/2
    return dict(half_length=length,angle=theta,time=time,f=f,h=h,
                infinite_error=wanted,finite_error=float(np.linalg.norm(e-target,2)),
                difference=float(np.linalg.norm(e-exact(time,theta),2)),
                initially_empty_c=np.diag(e)[::2].real.tolist())


def network(effect, time):
    # Predict the calibration from the Hamiltonian, independently of measured probabilities.
    f,h = theory(time,theta0)
    p_theory = 2/3-f/6+h/2
    eta = float(6*np.sqrt(3)*p_theory**3*np.log(3)/(1-f))
    # Take the incoming pure path |01>. Differentiate 15 traceless link generators.
    e = effect[::2,::2]
    from itertools import product,combinations
    edges = [(x,y) for x,y in combinations(range(6),2) if x//2 != y//2]
    faces = list(product((0,1),(2,3),(4,5)))
    B = np.array([[float(i in face and j in face) for i,j in edges] for face in faces])
    balanced = null_space(np.ones((1,12)))
    ref = np.diag([9.,3.,3.,1.])/16
    p = float(np.trace(ref@e).real)
    assert abs(p-p_theory) < 1.e-10
    eta_inf = float(6*np.sqrt(3)*(2/3)**3*np.log(3))
    pauli = [np.eye(2), np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    def readings(rho):
        vals = np.linalg.eigvalsh(rho)
        assert np.min(vals) > 0
        ent = -B@np.sum(vals*np.log(vals),axis=1)
        lengths = 1/np.trace(rho@e,axis1=1,axis2=2).real
        x,y,z = np.array([lengths[r>0] for r in B]).T
        s = (x+y+z)/2
        return np.array([np.sqrt(s*(s-x)*(s-y)*(s-z)), ent])
    eps = 1.e-5
    columns = []
    for i,j in list(product(range(4),repeat=2))[1:]:
        for weights in balanced.T:
            tangent = weights[:,None,None]*np.kron(pauli[i],pauli[j])/4
            columns.append((readings(ref+eps*tangent)-readings(ref-eps*tangent))/(2*eps))
    area,ent = np.stack(columns,axis=-1)
    def error(eta):
        return float(np.linalg.norm(eta*area-ent)/np.linalg.norm(ent))
    return dict(p=p, directions=len(columns), eta=eta, eta_inf=eta_inf,
                error_instantaneous=error(eta), error_limiting=error(eta_inf),
                joint_rank=int(np.linalg.matrix_rank(np.vstack((area,ent)),tol=1.e-7)))


def run():
    early = []
    for t,e in direct(105,theta0,[1.,3.,10.,20.,30.]):
        early.append(summary(105,theta0,t,e))
    measured = network(e,30.)
    assert max(row["difference"] for row in early) < 1.e-10
    assert measured["joint_rank"]==6 and measured["error_instantaneous"] < 1.e-7
    late = [summary(12,theta0,t,e) for t,e in direct(12,theta0,[2.,10.,25.,50.,100.])]
    sweep = []
    for angle in [0.,.21,.87,np.pi,4.91,2*np.pi]:
        t,e = next(direct(60,angle,[14.]))
        sweep.append(summary(60,float(angle),t,e))
    assert max(row['difference'] for row in sweep)<1.e-10
    assert late[-1]['difference'] > .01
    # A longitudinal component retains part of the initial path polarization.
    z = .6
    time, tilted = next(direct(60,theta0,[14.],tilt=z))
    f,h = theory(time,theta0)
    sigma = np.array([[-z,np.sqrt(1-z*z)],[np.sqrt(1-z*z),z]])
    parallel = .5*z*np.kron(np.eye(4),sigma)
    tilt_prediction = exact(time,theta0)-((1+2*f)/3-h)*parallel
    err = float(np.linalg.norm(tilted-tilt_prediction,2))
    assert err < 1.e-10
    tilt_control = dict(tilt=z,time=time,difference=err,
                        asymptotic_operator_error=float(np.linalg.norm(parallel/3,2)),
                        empty_path_offset=z*z/6)
    scaling = []
    for start in [10,100,1000,10000]:
        times = np.linspace(start,2*start,10*start+1)
        f = j0(2*np.sqrt(3)*times)
        h = np.mean([j0(4*times*np.sin((theta0+2*np.pi*j)/6)) for j in range(3)],axis=0)
        errs = abs(f)/3+abs(h)/2
        scaling.append(dict(start=start,step=.1,largest_sampled_error=float(max(errs))))
    return dict(direct=early, network_time_30=measured, finite_track=late,
                angle_sweep=sweep, tilt=tilt_control, infinite_grid=scaling)


if __name__ == "__main__":
    path = Path(__file__).with_name("results.json")
    data = run()
    if "--verify" in sys.argv:
        def compare(a,b):
            if isinstance(a,dict):
                assert a.keys() == b.keys()
                for k in a:
                    compare(a[k],b[k])
            elif isinstance(a,list):
                assert len(a)==len(b)
                for x,y in zip(a,b):
                    compare(x,y)
            else:
                np.testing.assert_allclose(a,b,atol=1.e-8,rtol=1.e-6)
        compare(data,json.loads(path.read_text(encoding="utf-8")))
        print("Verified direct evolution, finite track, six angles, grid and 165 network directions.")
    else:
        path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
        for name, rows in data.items():
            print(name)
            if isinstance(rows,dict):
                print(rows)
            else:
                for row in rows:
                    print([round(x,8) for x in row.values() if isinstance(x,(int,float))])
