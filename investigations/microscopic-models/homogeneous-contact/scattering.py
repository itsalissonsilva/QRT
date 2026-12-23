"""Translation-invariant hopping and contact scattering. Units J = hbar = 1."""
import json
from itertools import combinations, product
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import root
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply

target = np.array([5/6,1/2,1/2,1/6])
width = .06
nodes, weights = np.polynomial.legendre.leggauss(240)


def design():
    s = (4+np.sqrt(22))/(6*np.sqrt(5))
    c = -np.sqrt(1-s*s)
    return np.array([3/np.sqrt(10)-c-np.sqrt(2)*s,
                     3/np.sqrt(10)-c+np.sqrt(2)*s, np.arccos(c)])


def transmission(x,y,k):
    s,c = np.sin(k),np.cos(k)
    return 4*s*s/(4*s*s+(x*y+c*(x+y))**2+s*s*(x-y)**2)


def scattering(params, sigma=0., quad=(nodes,weights)):
    x,y,center = params
    if sigma:
        t,w = quad
        k = (t+1)*np.pi/2
        w = w*np.exp(-.5*((k-center)/sigma)**2)
        w /= w.sum()
    else:
        k,w = np.array([center]),np.ones(1)
    return np.array([transmission(i,j,k)@w for i,j in product((x,y),repeat=2)])


def diagnostics(p):
    return dict(probabilities=p.tolist(), chi=float(p[0]+p[3]-p[1]-p[2]),
                max_error=float(np.max(abs(p-target))))


def time_evolution(params, sigma, radius=680, launch=-140, time=235.):
    # Initial position packet is common to all four sectors, launched from the left.
    x,y,k0 = params
    sites = np.arange(-radius,radius+2)
    psi = np.exp(1j*k0*sites-sigma**2*(sites-launch)**2)
    psi /= np.linalg.norm(psi)
    hopping = -np.ones(len(sites)-1)
    results = []
    for u,v in product((x,y),repeat=2):
        potential = u*(sites==0)+v*(sites==1)
        h = diags([hopping,potential,hopping],[-1,0,1],format="csr")
        out = expm_multiply(-1j*time*h,psi,traceA=-1j*time*(u+v))
        assert abs(np.vdot(out,out)-1) < 2.e-10
        results.append(float(np.linalg.norm(out[sites>=2])**2))
    return np.array(results)


def network(probs, coefficient=None):
    # Use only the propagated probabilities to compute the area.
    edges = [(x,y) for x,y in combinations(range(6),2) if x//2 != y//2]
    faces = list(product((0,1),(2,3),(4,5)))
    B = np.array([[float(i in f and j in f) for i,j in edges] for f in faces])
    z = null_space(np.ones((1,12)))
    ref = np.diag([9.,3.,3.,1.])/16
    pauli = [np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    def read(rho):
        vals = np.linalg.eigvalsh(rho)
        assert vals.min() > 0
        entropy = -B@np.sum(vals*np.log(vals),axis=1)
        lengths = 1/(np.diagonal(rho,axis1=1,axis2=2).real@probs)
        a,b,c = np.array([lengths[r>0] for r in B]).T
        s = (a+b+c)/2
        return np.array([np.sqrt(s*(s-a)*(s-b)*(s-c)),entropy])
    eps = 1.e-5
    trial = []
    for i,j in list(product(range(4),repeat=2))[1:]:
        for w in z.T:
            dx = w[:,None,None]*np.kron(pauli[i],pauli[j])/4
            trial.append((read(ref+eps*dx)-read(ref-eps*dx))/(2*eps))
    area,entropy = np.stack(trial,axis=-1)
    eta = 6*np.sqrt(3)*(2/3)**3*np.log(3)
    if coefficient is not None:
        eta = coefficient
    return dict(directions=len(trial),eta=float(eta),
                relative_error=float(np.linalg.norm(eta*area-entropy)/np.linalg.norm(entropy)),
                joint_rank=int(np.linalg.matrix_rank(np.vstack([area,entropy]),tol=1.e-7)))


def run():
    plane = design()
    assert np.max(abs(scattering(plane)-target)) < 1.e-12
    def mismatch(par, sigma):
        return (scattering(par,sigma)-target)[[0,1,3]]
    def det(par,sigma):
        eps = 1.e-6
        cols = [(mismatch(par+v,sigma)-mismatch(par-v,sigma))/(2*eps)
                for v in np.eye(3)*eps]
        return float(np.linalg.det(np.column_stack(cols)))
    sol = root(mismatch,plane,args=(width,),tol=1.e-12)
    assert sol.success and np.linalg.norm(sol.fun)<1.e-11
    packet = sol.x
    check = scattering(packet,width,np.polynomial.legendre.leggauss(480))
    assert np.max(abs(check-target))<1.e-11
    direct = time_evolution(packet,width)
    controls = dict(uncorrected=scattering(plane,width),
                    increase_high_by_one_percent=scattering(packet*[1,1.01,1],width),
                    shift_k=scattering(packet+[0.,0.,.02],width),
                    only_one_site=np.array([transmission(i,0.,plane[2])
                                            for i,j in product(plane[:2],repeat=2)]))
    return dict(plane_wave=dict(parameters=plane.tolist(), jacobian_det=det(plane,0.),
                                 **diagnostics(scattering(plane))),
                normalizable=dict(parameters=packet.tolist(), width=width,
                                  jacobian_det=det(packet,width),**diagnostics(check)),
                propagation=diagnostics(direct),network=network(direct),
                controls={k:diagnostics(p) for k,p in controls.items()},
                shifted_network=network(controls['shift_k']))


if __name__ == '__main__':
    path = Path(__file__).with_name('results.json')
    data = run()
    if '--verify' in sys.argv:
        def compare(a,b):
            if isinstance(a,dict):
                assert a.keys()==b.keys()
                for k in a:
                    compare(a[k],b[k])
            else:
                np.testing.assert_allclose(a,b,atol=1.e-8,rtol=1.e-6)
        compare(data,json.loads(path.read_text(encoding='utf-8')))
        print('Verified scattering, calibration, wave packet propagation, controls and network.')
    else:
        path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
        for name,row in data.items():
            print(name,row)
