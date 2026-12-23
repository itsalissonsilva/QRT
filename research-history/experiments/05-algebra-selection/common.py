"""Small finite-dimensional controls. Column-major vectorization; natural logs."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import null_space, eigh

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)

def kron(*xs):
    ans = np.ones((1, 1), complex)
    for x in xs:
        ans = np.kron(ans, x)
    return ans

def vec(a):
    return a.reshape(-1, order='F')

def unvec(v, d):
    return v.reshape((d, d), order='F')

def superop(fn, d):
    eye = np.eye(d*d)
    return np.column_stack([vec(fn(unvec(v, d))) for v in eye])

def channel(kraus, a, adjoint=False):
    if adjoint:
        return sum(k.conj().T @ a @ k for k in kraus)
    return sum(k @ a @ k.conj().T for k in kraus)

def haar(d, rng):
    q, r = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))

def hermitian_basis(d):
    out = [np.diag(np.eye(d)[i]).astype(complex) for i in range(d)]
    for i in range(d):
        for j in range(i+1, d):
            e = np.zeros((d,d), complex); e[i,j] = 1
            out += [(e+e.T)/np.sqrt(2), 1j*(e-e.T)/np.sqrt(2)]
    return out

def basis_from_columns(q, d):
    return [unvec(q[:,i], d) for i in range(q.shape[1])]

def fixed_basis(fn, d, rcond=1e-10):
    return basis_from_columns(null_space(superop(fn,d)-np.eye(d*d),rcond=rcond),d)

def kernel_basis(matrix, d, rcond=1e-10):
    return basis_from_columns(null_space(matrix,rcond=rcond),d)

def projector(basis):
    q = np.column_stack([vec(b) for b in basis])
    return q @ q.conj().T

def algebra_audit(basis):
    d = basis[0].shape[0]; proj = projector(basis)
    leak = lambda a: float(np.linalg.norm(vec(a)-proj@vec(a)))
    closure = max(leak(a@b) for a in basis for b in basis)
    star = max(leak(a.conj().T) for a in basis)
    comm = max(np.linalg.norm(a@b-b@a) for a in basis for b in basis)
    equations = np.vstack([np.column_stack([vec(a@b-b@a) for b in basis]) for a in basis])
    center = len(basis)-np.linalg.matrix_rank(equations,tol=1e-8)
    return dict(dimension=len(basis),center_dimension=int(center) if max(closure,star)<1e-8 else None,
                commuting_subspace_dimension=int(center),
                multiplication_leakage=closure,adjoint_leakage=star,
                max_basis_commutator=float(comm),identity_leakage=leak(np.eye(d)))

def depolarize_factor(a, dims, factor):
    dl, dr = dims
    t = a.reshape(dl,dr,dl,dr)
    if factor == 1:
        return np.kron(np.trace(t,axis1=1,axis2=3),np.eye(dr)/dr)
    return np.kron(np.eye(dl)/dl,np.trace(t,axis1=0,axis2=2))

def lindblad_heis(jumps, h=None):
    d = jumps[0].shape[0]
    if h is None: h = np.zeros((d,d),complex)
    def fn(a):
        return 1j*(h@a-a@h)+sum(j.conj().T@a@j-(j.conj().T@j@a+a@j.conj().T@j)/2 for j in jumps)
    return fn

def matrix_function(a, f):
    w, u = eigh((a+a.conj().T)/2)
    return (u*f(w))@u.conj().T

def logm_pos(a):
    w = np.linalg.eigvalsh(a)
    if w.min() <= 0:
        raise ValueError('Faithful state required; no eigenvalue clipping is used.')
    return matrix_function(a,np.log)

def entropy(a):
    w = np.linalg.eigvalsh((a+a.conj().T)/2)
    if w.min() < -1e-10: raise ValueError('Nonpositive density matrix')
    return float(-sum(p*np.log(p) for p in w if p>1e-14))

def relative_entropy(rho,sigma):
    return -entropy(rho)-float(np.trace(rho@logm_pos(sigma)).real)

def partial_trace(rho,dims,keep):
    keep = sorted(keep); dims=list(dims)
    a=rho.reshape(dims+dims)
    for i in reversed(range(len(dims))):
        if i not in keep:
            a=np.trace(a,axis1=i,axis2=i+len(dims)); dims.pop(i)
    n=int(np.prod(dims)); return a.reshape(n,n)

def trace_distance(a,b):
    return float(np.linalg.svd(a-b,compute_uv=False).sum()/2)

def bkm_hessian(rho,direction):
    p,u=eigh(rho); a=u.conj().T@direction@u
    c=np.empty((len(p),len(p)))
    for i in range(len(p)):
        for j in range(len(p)):
            c[i,j]=1/p[i] if abs(p[i]-p[j])<1e-12 else (np.log(p[i])-np.log(p[j]))/(p[i]-p[j])
    return float(np.sum(c*np.abs(a)**2))

def save(name,data):
    path=Path(__file__).parent/'results'/f'{name}.json'
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(path)
