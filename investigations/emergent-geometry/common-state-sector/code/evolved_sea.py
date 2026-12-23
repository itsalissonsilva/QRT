"""Evolve the homogeneous BCC sea into a finite-time affine material patch."""
from itertools import product
from pathlib import Path
import json
import sys

import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "../modular-theory/curved-modular-ball" / "code"))
from vacuum import BONDS, POSITIVE_X, BETA, RW

T = np.pi/3
GRAD = 0.12
RADIUS = 0.5


def stationary_symbol(n, ky, kz, a):
    x_phase = 2*np.pi*(np.fft.fftfreq(n)+0.5/n)
    hop = np.einsum("a,aij->ij", np.exp(1j * POSITIVE_X[:,1:] @ [ky,kz]), BONDS)
    forward = np.exp(1j*x_phase[:,None,None])*hop
    matrix = (RW*BETA + forward + forward.conj().transpose(0,2,1))/a
    eigen, vec = np.linalg.eigh(matrix)
    assert np.all(eigen[:,1] < 0) and np.all(eigen[:,2] > 0)
    occupied = vec[:,:,:2]
    return hop, occupied @ occupied.conj().transpose(0,2,1)


def position_form(weights, hop, a):
    n = len(weights)
    shift = sparse.coo_matrix((weights, (np.arange(n), (np.arange(n)+1) % n)),shape=(n,n)).tocsr()
    shift[n-1,0] *= -1
    forward = sparse.kron(shift, hop/a, format="csr")
    onsite = sparse.kron(sparse.diags((weights+np.roll(weights,1))*RW/(2*a)), BETA, format="csr")
    return (onsite + forward + forward.conj().T).tocsr()


def compress(flat_projector, probes):
    n = len(flat_projector)
    f = probes.reshape(n,4,-1)*np.exp(-1j*np.pi*np.arange(n)/n)[:,None,None]
    f = np.fft.fft(f, axis=0, norm="ortho")
    return f.reshape(4*n,-1).conj().T @ (flat_projector @ f).reshape(4*n,-1)


def fiber(n,a,ky,kz,planes,ticks,exterior="clip", direct=False):
    hop, projector = stationary_symbol(n,ky,kz,a)
    x = (np.arange(n)-n//2+.5)*a
    if exterior == "clip":
        ramp = np.clip(GRAD*x, -.25, .25)
    elif exterior == "early_clip":
        # A diagnostic exterior just beyond the ball, inside its backward cone.
        ramp = np.clip(GRAD*x, -.084, .084)
    elif exterior == "static":
        ramp = np.zeros(n)
    else:
        raise ValueError(exterior)
    h0 = position_form(np.ones(n),hop,a)
    v = position_form(ramp,hop,a)
    indices = ((planes+n//2)[:,None]*4 + np.arange(4)).ravel()
    final = np.eye(4*n, dtype=complex)[:,indices]
    initial_cov = compress(projector,final)
    direct_error = None
    if direct:
        eig, vec = eigh(h0.toarray(),check_finite=False)
        occupied = vec[:,eig<0]
        direct_error = float(np.max(abs(initial_cov - occupied[indices]@occupied[indices].conj().T)))
        assert direct_error < 1e-12
    back = final.copy()
    dt = T/ticks
    for step in reversed(range(ticks)):
        gen = 1j*dt*(h0 + np.sin((step+.5)*dt)*v)
        term = back
        out = back.copy()
        # Eighth-order Taylor evaluation of each midpoint exponential.
        for power in range(1,9):
            term = (gen @ term)/power
            out += term
        back = out
    evolved_cov = compress(projector,back)
    gram_error = float(np.max(abs(back.conj().T@back - np.eye(len(indices)))))
    assert gram_error < 2e-8
    return initial_cov, evolved_cov, gram_error, direct_error


def candidate_sites(a):
    # Smooth proper ball in h=J^-2 delta. The independent finite-star rod
    # integrations below check possible shell crossings.
    from affine_modular_ball import rod_distance
    b = GRAD*np.sin(T)
    count = int(np.ceil(RADIUS * 1.2/a)) + 1
    all_sites = np.array([p for p in product(range(-count,count+1),repeat=3) if p[0]%2==p[1]%2==p[2]%2])
    xyz = all_sites*a
    dist = 2*np.arcsinh(b*np.linalg.norm(xyz,axis=1)/(2*np.sqrt(1+b*xyz[:,0])))/b
    inside = dist < RADIUS
    changed = 0
    shell = abs(dist-RADIUS)<2*RADIUS*b*a/np.exp(-b*(RADIUS+.1))
    for i in np.flatnonzero(shell):
        measured = rod_distance(xyz[i],a,b=b) < RADIUS
        changed += int(measured != inside[i])
        inside[i] = measured
    return all_sites[inside],changed


def smooth_probes(sites,a):
    xyz = sites*a
    r = np.linalg.norm(xyz,axis=1)/RADIUS
    weights = np.exp(-1/np.maximum(1e-7,1-np.minimum(r*r,1)))
    smears = weights[:,None]*np.column_stack([np.ones(len(sites)),xyz])
    q, _ = np.linalg.qr(smears)
    return np.kron(q,np.eye(4))


def metrics(base, evolved, q):
    delta = evolved-base
    projected = q.conj().T@delta@q
    reference = q.conj().T@base@q
    return dict(max_entry_change=float(np.max(abs(delta))), covariance_relative_fro=float(np.linalg.norm(delta)/np.linalg.norm(base)),
                smooth_covariance_relative_fro=float(np.linalg.norm(projected)/np.linalg.norm(reference)))


def complete(nx,nt,a,ticks):
    sites,changed = candidate_sites(a)
    planes,planeids = np.unique(sites[:,0],return_inverse=True)
    indices=(4*planeids[:,None]+np.arange(4)).ravel()
    base=np.zeros((len(indices),)*2,complex)
    evolved=np.zeros_like(base)
    phases=2*np.pi*np.fft.fftfreq(nt//2,2)
    norm_error=0.
    direct_error=None
    for iy,ky in enumerate(phases):
        for iz,kz in enumerate(phases):
            f,e,err,check=fiber(nx,a,ky,kz,planes,ticks,direct=(iy==iz==0))
            if check is not None:
                direct_error=check
            norm_error=max(norm_error,err)
            phase=np.repeat(np.exp(1j*sites[:,1:]@[ky,kz]),4)
            factors=phase[:,None]*phase.conj()/len(phases)**2
            select=np.ix_(indices,indices)
            base += f[select]*factors
            evolved += e[select]*factors
    q=smooth_probes(sites,a)
    report=metrics(base,evolved,q)
    kernels=[]
    for cov in (base,evolved):
        occupations,u=eigh(cov,check_finite=False)
        assert min(occupations)>1e-12 and max(occupations)<1-1e-12
        val=np.log1p(-occupations)-np.log(occupations)
        projected=u.conj().T@q
        kernels.append(projected.conj().T@(val[:,None]*projected))
    report.update(projected_k_relative_fro=float(np.linalg.norm(kernels[1]-kernels[0])/np.linalg.norm(kernels[0])),
                  nx=nx,nt=nt,spacing=a,box=[nx*a,nt*a,nt*a],ticks=ticks,sites=len(sites),fibers=len(phases)**2,
                  finite_rod_mask_changes=changed,backwards_gram_max_error=norm_error,direct_initial_projector_error=direct_error)
    print("complete",report,flush=True)
    return report


def selected(nx,a,ticks,exterior="clip"):
    planes=np.arange(-int(.49/a),int(.49/a)+1)
    x=planes*a
    w=np.exp(-1/np.maximum(1e-7,1-(x/RADIUS)**2))
    basis=np.linalg.qr(np.column_stack((w,x*w)))[0]
    q=np.kron(basis,np.eye(4))
    cases=[]
    for ky,kz in ((0.,0.),(np.pi/4,0.),(np.pi/4,np.pi/2)):
        f,e,err,_=fiber(nx,a,a*ky,a*kz,planes,ticks,exterior)
        row=metrics(f,e,q)
        row.update(ky=ky,kz=kz,backwards_gram_max_error=err)
        cases.append(row)
    report=dict(nx=nx,a=a,ticks=ticks,exterior=exterior,box_x=nx*a,fibers=cases)
    print("selected",nx,a,ticks,exterior,[(r["smooth_covariance_relative_fro"]) for r in cases],flush=True)
    return report


def main():
    with threadpool_limits(limits=1):
        data=dict(T=T,R=RADIUS,gradient=GRAD,clip=.25,complete=[],selected=[])
        destination=ROOT/"results"/"evolved_sea.json"
        def save():
            destination.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
        for n,a,k,mode in ((32,.25,32,"clip"),(64,.125,48,"clip"),(128,.0625,96,"clip"),
                            (128,.0625,192,"clip"),(192,.0625,96,"clip"),(128,.0625,96,"early_clip"),
                            (64,.125,48,"static")):
            data["selected"].append(selected(n,a,k,mode)); save()
        for n,nt,a,k in ((24,24,.25,24),(32,32,.25,32),(32,32,.25,64),(32,24,.1875,32)):
            data["complete"].append(complete(n,nt,a,k)); save()


if __name__=="__main__":
    main()
