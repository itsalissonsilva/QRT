"""Frozen WP-X v1 Hamiltonian; no statistical or geometric target is fitted."""
from pathlib import Path
import hashlib,json
import numpy as np
from scipy.linalg import eigh

ROOT=Path(__file__).resolve().parents[1]
FREEZE_HASH="68885d10ef1c4ef031b836a8db4a1898e3e41906b8f163c38660d1c97d3a73d5"
TETS=((0,1,2,3),(0,1,3,4),(0,1,4,2))
HUBS=(5,6,7)
REGIONS={
    "R0":{"controllers":(0,1,2,3),"ports":(0,1,2,3,5)},
    "R1":{"controllers":(0,1,3,4),"ports":(0,1,3,4,6)}
}
BETA=.8
TAU=1.
XI=1.
EPS=np.array([.11,.13,.17,.19,.23])
OMEGA=.07
G0=np.pi/4
ALPHA=.05

def verify_freeze():
    digest=hashlib.sha256((ROOT/"FROZEN_MODEL_v1.md").read_bytes()).hexdigest()
    if digest!=FREEZE_HASH: raise RuntimeError("Frozen model changed: "+digest)
    return digest

def kron_all(factors):
    out=np.array([[1.]])
    for factor in factors: out=np.kron(out,factor)
    return out

def controller_paulis():
    eye=np.eye(2);z=np.diag([1.,-1.]);x=np.array([[0.,1.],[1.,0.]])
    Z=[];X=[]
    for v in range(5):
        Z.append(kron_all([z if j==v else eye for j in range(5)]))
        X.append(kron_all([x if j==v else eye for j in range(5)]))
    return Z,X

def records():
    return np.array([[1-2*((index>>(4-v))&1) for v in range(5)] for index in range(32)])

def construct_hamiltonian():
    Z,X=controller_paulis()
    HG=sum(EPS[v]*Z[v]+OMEGA*X[v] for v in range(5))
    H=np.kron(HG,np.eye(16))
    A_by_v=[]
    for v in range(5):
        adjacency=np.zeros((16,16))
        for tet,hub in zip(TETS,HUBS):
            if v not in tet: continue
            for rail in range(2):
                a,b=2*v+rail,2*hub+rail
                adjacency[a,b]+=1;adjacency[b,a]+=1
        H+=np.kron(G0*np.eye(32)+ALPHA*Z[v],adjacency)
        A_by_v.append(adjacency)
    return H,HG,Z,X,A_by_v

def build_model(use_cache=True):
    verify_freeze()
    cache=ROOT/"data"/"model_state.npz"
    if use_cache and cache.exists():
        with np.load(cache,allow_pickle=False) as data:
            if str(data["freeze_hash"])!=FREEZE_HASH: raise RuntimeError("Wrong cached model")
            H=data["H"].copy();HG=data["HG"].copy();sigma=data["sigma"].copy();ev=data["eigenvalues"].copy()
        Z,X=controller_paulis()
    else:
        H,HG,Z,X,_=construct_hamiltonian()
        ev,U=eigh(H,check_finite=True)
        probabilities=np.exp(-BETA*(ev-ev.min()))
        probabilities/=probabilities.sum()
        sigma=(U*probabilities)@U.T
        sigma=(sigma+sigma.T)/2
    return dict(H=H,sigma=sigma,eigenvalues=ev,HG=HG,Z=Z,X=X,beta=BETA,records=records())

def geometry_marginal(rho):
    return np.einsum("ambm->ab",rho.reshape(32,16,32,16))

def matter_marginal(rho):
    return np.einsum("aman->mn",rho.reshape(32,16,32,16))

def hermitian_log(matrix):
    values,U=eigh((matrix+matrix.conj().T)/2,check_finite=True)
    if np.min(values)<=0: raise ValueError("Matrix not faithful")
    return (U*np.log(values))@U.conj().T

def controller_reduce(matrix,keep):
    keep=tuple(sorted(keep));outside=tuple(v for v in range(5) if v not in keep)
    out=np.zeros((2**len(keep),2**len(keep)),dtype=matrix.dtype)
    for ext in range(2**len(outside)):
        indices=[]
        for loc in range(2**len(keep)):
            bits={}
            for j,v in enumerate(keep):bits[v]=(loc>>(len(keep)-1-j))&1
            for j,v in enumerate(outside):bits[v]=(ext>>(len(outside)-1-j))&1
            indices.append(sum(bits[v]<<(4-v) for v in range(5)))
        out+=matrix[np.ix_(indices,indices)]
    return out

def controller_lift(local,keep):
    keep=tuple(sorted(keep));outside=tuple(v for v in range(5) if v not in keep)
    out=np.zeros((32,32),dtype=local.dtype)
    for ext in range(2**len(outside)):
        indices=[]
        for loc in range(2**len(keep)):
            bits={}
            for j,v in enumerate(keep):bits[v]=(loc>>(len(keep)-1-j))&1
            for j,v in enumerate(outside):bits[v]=(ext>>(len(outside)-1-j))&1
            indices.append(sum(bits[v]<<(4-v) for v in range(5)))
        out[np.ix_(indices,indices)]=local
    return out

def local_matter_indices(ports):
    return tuple(2*p+a for p in sorted(ports) for a in range(2))

def matter_reduce(matrix,ports):
    inside=local_matter_indices(ports);outside=tuple(i for i in range(16) if i not in inside)
    out=np.zeros((1+len(inside),1+len(inside)),dtype=matrix.dtype)
    out[0,0]=np.trace(matrix[np.ix_(outside,outside)])
    out[1:,1:]=matrix[np.ix_(inside,inside)]
    return out

def matter_lift(local,ports):
    inside=local_matter_indices(ports);outside=tuple(i for i in range(16) if i not in inside)
    out=np.zeros((16,16),dtype=local.dtype)
    out[np.ix_(inside,inside)]=local[1:,1:]
    for i in outside:out[i,i]=local[0,0]
    return out

def entropy(matrix):
    values=eigh((matrix+matrix.conj().T)/2,eigvals_only=True)
    if np.min(values)<-1e-10: raise ValueError("Nonpositive state")
    values=values[values>0]
    return float(-np.sum(values*np.log(values)))

