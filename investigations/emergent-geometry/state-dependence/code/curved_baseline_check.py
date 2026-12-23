"""Independent direct transverse Fourier sum for the archived curved rod ball."""
import hashlib
import json
from pathlib import Path
import sys
import time

import numpy as np
from scipy.linalg import eigh
from scipy.special import expit
from threadpoolctl import threadpool_limits


ROOT=Path(__file__).resolve().parents[1]
PREVIOUS=ROOT.parent/'../modular-theory/curved-modular-ball'
sys.path.insert(0,str(PREVIOUS/'code'))
from rod_ball import ball_points

P=32
A=.30
R=4.
STEPS=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
PAULI=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ALPHA=np.array([np.kron(PAULI[0],v) for v in PAULI]); BETA=np.kron(PAULI[2],np.eye(2))
WILSON=.5
LINKS=(1j*np.einsum('ij,jkl->ikl',STEPS,ALPHA)-WILSON*BETA)/8


def J(x):
    return 1.3+A*(np.cos(2*np.pi*x/P)-1)


def onsites(x):
    return WILSON*(J(x+.5)+J(x-.5))/2


def project(points):
    x=np.arange(-P//2,P//2)
    site=np.arange(P)
    layers=points[:,0]+P//2
    n=len(points)
    cov=np.zeros((4*n,4*n),complex)
    momenta=2*np.pi*np.fft.fftfreq(P//2,d=2.)
    gap=np.inf
    for ky in momenta:
        for kz in momenta:
            h=np.zeros((P,4,P,4),complex)
            for step,link in zip(STEPS,LINKS):
                raw=site+step[0]
                sign=np.where((raw<0)|(raw>=P),-1,1)
                factor=sign*J(x+step[0]/2)*np.exp(1j*(ky*step[1]+kz*step[2]))
                h[site,:,raw%P,:] += factor[:,None,None]*link
            h=h.reshape(4*P,4*P)
            h=h+h.conj().T+np.kron(np.diag(onsites(x)),BETA)
            e,u=eigh(h,driver='evr',check_finite=False)
            gap=min(gap,float(np.min(abs(e))))
            occ=(e<0)
            assert np.sum(occ)==2*P
            occupied=u[:,occ].reshape(P,4,2*P)[layers]
            phase=np.exp(1j*(ky*points[:,1]+kz*points[:,2]))/(P//2)
            modes=(occupied*phase[:,None,None]).reshape(4*n,2*P)
            cov += modes@modes.conj().T
    return (cov+cov.conj().T)/2,gap


def regional_h(points):
    n=len(points); ids={tuple(v):i for i,v in enumerate(points)}
    links=np.zeros((n,4,n,4),complex)
    for i,p in enumerate(points):
        for step,matrix in zip(STEPS,LINKS):
            j=ids.get(tuple(p+step))
            if j is not None:
                links[i,:,j,:]=J(p[0]+step[0]/2)*matrix
    native=links.reshape(4*n,4*n)
    return native+native.conj().T+np.kron(np.diag(onsites(points[:,0])),BETA)


def difference(a,b):
    return dict(max_abs=float(np.max(abs(a-b))),relative_fro=float(np.linalg.norm(a-b)/np.linalg.norm(b)))


def run():
    points=np.asarray(ball_points(P,A,R=R),int)
    reference=PREVIOUS/'results/P32_T32_R4_A+0.3.npz'
    with np.load(reference,allow_pickle=False) as archive:
        assert np.array_equal(points,archive['points'])
        start=time.perf_counter()
        C,gap=project(points)
        elapsed=time.perf_counter()-start
        H=regional_h(points)
        e,V=eigh(C,driver='evr',check_finite=False)
        reference_clip=float(archive['clip']); kernels={}
        for clip in (1e-10,reference_clip,1e-14):
            nu=np.clip(e,clip,1-clip)
            eps=np.log1p(-nu)-np.log(nu)
            k=(V*eps)@V.conj().T
            kernels[str(clip)]=dict(difference_to_archived_K=difference(k,archive['K']),
                clipped_modes=int(np.sum((e<clip)|(e>1-clip))),
                recovered_C_max_abs=float(np.max(abs((V*expit(-eps))@V.conj().T-C))))
        record=dict(P=P,amplitude=A,proper_radius=R,points=len(points),operator_dimension=len(e),
                regenerated_rod_membership_and_order_equal=True,archive_sha256=hashlib.sha256(reference.read_bytes()).hexdigest(),
                negative_band_gap=gap,direct_projection_seconds=elapsed,
                covariance_difference=difference(C,archive['C']),native_h_difference=difference(H,archive['local_hamiltonian']),
                occupation_range=[float(e.min()),float(e.max())],archive_clip=reference_clip,regularization=kernels)
    assert record['covariance_difference']['max_abs']<1e-12 and record['native_h_difference']['max_abs']<1e-13
    assert kernels[str(reference_clip)]['difference_to_archived_K']['relative_fro']<1e-7
    return record


if __name__=='__main__':
    with threadpool_limits(limits=1):
        result=run()
    dst=ROOT/'results/curved_baseline_check.json'; dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2),flush=True)
