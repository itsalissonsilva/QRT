"""Small finite-dimensional WP-S models. No imports or writes in earlier work packages."""
import itertools
import math
import numpy as np
from scipy.linalg import expm, block_diag

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)

def kron(*xs):
    out = np.array([1.])
    for x in xs:
        out = np.kron(out, x)
    return out

def local(a, site, n):
    return kron(*(a if j == site else I for j in range(n)))

def collision(theta, steps):
    n = steps + 1
    w = np.eye(2**n, dtype=complex)
    for j in range(1, n):
        h = (local(X, 0, n) @ local(X, j, n) + local(Y, 0, n) @ local(Y, j, n))/2
        w = expm(-1j*theta*h) @ w
    psi0 = np.zeros(2**n, complex)
    psi0[2**(n-1)] = 1
    return w, w @ psi0

def schmidt_weights(psi, dims, keep):
    keep = tuple(keep)
    rest = tuple(i for i in range(len(dims)) if i not in keep)
    m = np.asarray(psi).reshape(dims).transpose(keep+rest).reshape(math.prod(dims[i] for i in keep), -1)
    return np.linalg.svd(m, compute_uv=False)**2

def f_weights(weights, alpha, tol=1e-12):
    p = np.asarray(weights)
    if alpha == 0:
        return float(np.count_nonzero(p > tol))
    # Drop only numerical null singular values in finite matrix experiments.
    return float(np.sum(p[p > tol]**alpha))

def fpure(psi, dims, keep, alpha):
    return f_weights(schmidt_weights(psi, dims, keep), alpha)

def haar(d, rng):
    a = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    q, r = np.linalg.qr(a)
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))

def partial_trace(rho, dims, keep):
    keep = tuple(keep)
    rest = tuple(i for i in range(len(dims)) if i not in keep)
    dk = math.prod(dims[i] for i in keep)
    dr = math.prod(dims[i] for i in rest)
    a = rho.reshape(tuple(dims)*2).transpose(keep+rest+tuple(i+len(dims) for i in keep+rest)).reshape(dk,dr,dk,dr)
    return np.einsum('arbr->ab', a)

def apply_channel(kraus, rho):
    return sum(k @ rho @ k.conj().T for k in kraus)

def choi(kraus):
    d = kraus[0].shape[1]
    return sum(np.outer(k.reshape(-1), k.reshape(-1).conj()) for k in kraus)/d

def pow_psd(a, power):
    w, v = np.linalg.eigh((a+a.conj().T)/2)
    if power < 0 and w.min() <= 1e-13:
        raise ValueError('This implementation requires a faithful reference for negative powers')
    w = np.maximum(w, 0)
    return (v * w**power) @ v.conj().T

def q_sandwiched(rho, sigma, alpha):
    if alpha < 1:
        raise ValueError('Dichotomy spectral branch here is alpha >= 1')
    a = pow_psd(sigma, (1-alpha)/(2*alpha))
    return float(np.trace(pow_psd(a @ rho @ a, alpha)).real)

def relative_coefficients(p, q, degree=4):
    p, q = np.asarray(p), np.asarray(q)
    if np.any(p <= 0) or np.any(q <= 0):
        raise ValueError('positive classical weights required')
    l = np.log(p/q)
    return np.array([np.sum(p*l**k)/math.factorial(k) for k in range(degree+1)])

def distances(features, metric='hellinger'):
    a = np.asarray(features)
    if metric == 'hellinger':
        a = np.sqrt(a)
        return np.linalg.norm(a[:,None,:]-a[None,:,:], axis=-1)
    return np.sum(abs(a[:,None,:]-a[None,:,:]), axis=-1)/2

def geometry_diagnostics(d):
    n = len(d)
    j = np.eye(n)-np.ones((n,n))/n
    gram = -j @ (d*d) @ j/2
    ev = np.linalg.eigvalsh(gram)
    four = [d[a,c]**2+d[b,e]**2-d[a,b]**2-d[b,c]**2-d[c,e]**2-d[e,a]**2
            for a,b,c,e in itertools.permutations(range(n),4)]
    return dict(eigenvalues=ev.tolist(), rank=int(sum(ev > 1e-10)),
                euclidean=bool(ev.min() >= -1e-10), max_four_point_excess=float(max(four,default=0)))

def reconstructed_v1(d):
    """Independent intrinsic-volume diagnostic from pair data, only ranks <= 3."""
    from scipy.spatial import ConvexHull
    n=len(d); j=np.eye(n)-np.ones((n,n))/n
    ev,vec=np.linalg.eigh(-j@(d*d)@j/2)
    if ev.min() < -1e-10:
        return None
    mask=ev>1e-10; pts=vec[:,mask]*np.sqrt(ev[mask]); rank=pts.shape[1]
    if rank==0: return 0.
    if rank==1: return float(np.ptp(pts[:,0]))
    if rank>3: return None
    hull=ConvexHull(pts)
    if rank==2: return float(hull.area/2)
    edges={}
    for f,face in enumerate(hull.simplices):
        for edge in itertools.combinations(face,2):
            edges.setdefault(tuple(sorted(edge)),[]).append(f)
    total=0.
    for (a,b),faces in edges.items():
        assert len(faces)==2
        normal1,normal2=hull.equations[faces,:-1]
        angle=np.arccos(np.clip(normal1@normal2,-1,1))
        total+=np.linalg.norm(pts[a]-pts[b])*angle
    return float(total/(2*np.pi))

def cut_price(shared_sites, cut, alpha):
    s, c = set(shared_sites), set(cut)
    return 1. if s & c and s-c else float(alpha)

def cut_wire_matrix(n, alpha, cuts):
    d = np.zeros((n,n))
    for i in range(n):
        for j in range(i):
            d[i,j] = d[j,i] = np.mean([cut_price([i,j], c, alpha) for c in cuts])
    return d

def all_cuts(n):
    return [set(c) for k in range(1,n) for c in itertools.combinations(range(n),k) if 0 in c]
