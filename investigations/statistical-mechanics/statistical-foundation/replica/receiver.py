"""Clock-resolved conditional replica on the existing massless BCC Wilson sea."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.diag([1., -1.])
RW = 0.5


def symbol(k, cycz, transverse, q=0., chirality=1):
    return (np.sin(k)[:, None, None]*cycz*chirality*SY
            + np.cos(k)[:, None, None]*transverse*SX
            + RW*(np.cos(q/2)-np.cos(k)*cycz)[:, None, None]*SZ)


def wave(k, u, v, chirality):
    h = symbol(k, u, v, chirality=chirality)
    e = np.sqrt(np.sum(np.abs(h)**2, axis=(1, 2))/2)
    return e, [(np.eye(2)+s*h/e[:, None, None])/2 for s in (-1, 1)]


def restrict(m, indices, q=0.):
    n = len(m)
    dif = indices[:, None]-indices[None, :]
    block = (np.fft.ifft(m, axis=0)[dif % n]
             * np.exp(1j*(np.pi*dif/n+q*(indices[:, None]+0.5)))[:, :, None, None])
    d = m.shape[-1]
    return block.transpose(0, 2, 1, 3).reshape(d*len(indices), -1)


def binary(p):
    p = np.clip(p, 0., 1.)
    return -xlogy(p, p)-xlogy(1-p, 1-p)


def log_weight(p, clip):
    p = np.clip(p, clip, 1-clip)
    return np.log1p(-p)-np.log(p)


def transfer_derivative(ep, e, tp, t, eps):
    diff = ep-e
    near = abs(diff) < 1e-9
    result = np.divide(tp-t, diff, out=np.zeros_like(e), where=~near)
    mid = (ep[near]+e[near])/2
    result[near] = -eps**2*mid*np.exp(-0.5*(eps*mid)**2)
    return result


def fiber(n, width, py, pz, eps, orders=(1, 2), chirality=1):
    k = 2*np.pi*(np.arange(n)+.5)/n
    u = np.cos(py)*np.cos(pz)
    v = np.hypot(np.sin(py)*np.cos(pz), np.sin(pz)*np.cos(py))
    e, projs = wave(k,u,v,chirality)
    t = np.exp(-.5*(e*eps)**2)
    left = -width//2
    sites = np.arange(left, left+width)
    split = np.r_[sites[:width//2], sites[width//2:]+n//2-width//2]
    c = (t*t)[:,None,None]*projs[0]
    p, vec = eigh(restrict(c,sites), check_finite=False, driver="evd")
    one = binary(p).sum()
    p2, vec2 = eigh(restrict(c,split), check_finite=False, driver="evd")
    two = binary(p2).sum()
    bulk = binary(t*t).mean()
    K = (vec*log_weight(p,1e-13))@vec.conj().T
    K2 = (vec2*log_weight(p2,1e-13))@vec2.conj().T
    dilation = (-2*(eps*e)**2)[:,None,None]*c
    surface_dilation = (np.vdot(K2,restrict(dilation,split))-np.vdot(K,restrict(dilation,sites))).real/2
    k_lo = (vec*log_weight(p,1e-10))@vec.conj().T
    weights2 = (1-2*p)/((1-p)**2+p**2)*2
    renyi2 = (vec*weights2)@vec.conj().T
    out = {"flat_surf": (two-one)/2, "flat_surf_bulk": (one-width*bulk)/2,
           "flat_slab_entropy":one, "full_output_entropy_density":bulk,"flat_surf_dilation":surface_dilation}
    for m in orders:
        q = 2*np.pi*m/width
        ep, ps = wave(k+q,u,v,chirality)
        tp = np.exp(-.5*(ep*eps)**2)
        src = symbol(k+q/2,u,v,q=q,chirality=chirality)
        field = np.zeros_like(src)
        detector = np.zeros_like(src)
        for i, sp in enumerate((-1,1)):
            for j, s in enumerate((-1,1)):
                occp, occ = float(sp==-1), float(s==-1)
                block = ps[i]@src@projs[j]
                divided_t = transfer_derivative(sp*ep,s*e,tp,t,eps)
                detector += (divided_t*(occp*tp+occ*t))[:,None,None]*block
                if i != j:
                    field += (tp*t*(occp-occ)/(sp*ep-s*e))[:,None,None]*block
        def tangent(mat):
            part = restrict(mat,sites,q)
            return (part+part.conj().T)/2
        delta_in = tangent(field)
        delta_read = tangent(detector)
        delta = delta_in+delta_read
        out[f"m{m}"] = np.array([np.vdot(K,delta_in).real,np.vdot(K,delta_read).real,
                                   np.vdot(k_lo-K,delta).real,np.vdot(renyi2,delta).real])
    return out


def integrate(width, eps, order):
    n = 4*width
    nodes, weights=leggauss(order)
    points=(nodes+1)*np.pi/4
    weights=weights*np.pi/4
    agg = {}
    for i, py in enumerate(points):
        for j in range(i+1):
            row = fiber(n,width,py,points[j],eps)
            # Positive square, both spin blocks (equivalent after x reflection), d^2k/(2pi)^2.
            w=weights[i]*weights[j]*(1 if i==j else 2)*8/(2*np.pi)**2
            for key,value in row.items():
                agg[key]=agg.get(key,0.)+w*value
    eta = -agg["flat_surf"]
    response=[]
    for m in (1,2):
        matter, read, clip_change, renyi2 = agg.pop(f"m{m}")
        area = -4.*(-1)**m
        response.append(dict(waves=m, fixed_volume_area=area,
                             matter_K= matter, receiver_K=read, total_K=matter+read,
                             completion=-matter-read, flat_prediction=eta*area,
                             defect=-matter-read-eta*area, ratio=(matter+read)/(-eta*area),
                             log_clip_effect=clip_change, renyi2_derivative=renyi2))
    return dict(width=width,period=n,clock_width=eps,gauss_order=order,eta=eta,
                flat_dilation_ratio=agg['flat_surf_dilation']/(2*eta),**agg,response=response)


def exact_check():
    """Independent dense real-space frozen projector, output filter and finite differences."""
    n,w,eps,py,pz=32,8,2.7,.27,.43
    idx=np.arange(-n//2,n//2)
    keep=np.flatnonzero((idx>=-w//2)&(idx<w//2))
    slots=(2*keep[:,None]+np.arange(2)).ravel()
    u=np.cos(py)*np.cos(pz)
    v=np.hypot(np.sin(py)*np.cos(pz),np.sin(pz)*np.cos(py))
    def dense(s,m,ch):
        j=1+s*np.cos(2*np.pi*m*(idx+1)/w)
        hop=u*ch*SY/(2j)+(v*SX-RW*u*SZ)/2
        h=np.zeros((n,2,n,2),complex)
        for i in range(n):
            z=(i+1)%n
            h[i,:,i,:]=RW*(j[i]+j[i-1])*SZ/2
            h[i,:,z,:]=j[i]*hop*(-1 if z==0 else 1)
            h[z,:,i,:]=h[i,:,z,:].conj().T
        e,b=eigh(h.reshape(2*n,2*n))
        occ=b[:,e<0]
        P=occ@occ.conj().T
        T=(b*np.exp(-.5*(eps*e)**2))@b.conj().T
        return P,T
    rows=[]
    for ch in (-1,1):
        f=fiber(n,w,py,pz,eps,chirality=ch)
        P0,_=dense(0.,1,ch)
        for m in (1,2):
            def direct(s):
                P,T=dense(s,m,ch)
                def S(cov):
                    return binary(np.linalg.eigvalsh(cov[np.ix_(slots,slots)])).sum()
                return np.array([S(T@P@T),S(T@P0@T)])
            step=1e-4
            slope=(direct(step)-direct(-step))/(2*step)
            field,det=f[f"m{m}"][:2]
            err=float(max(abs(slope-[field+det,det])))
            assert err<3e-6,(slope,field,det,err)
            rows.append(dict(chirality=ch,waves=m,dense_relaxed=slope[0],dense_prompt=slope[1],
                             divided_difference_error=err))
    return rows


def main():
    with threadpool_limits(1):
        checks=exact_check()
        settings=[(16,3,8),(32,3,8),(48,3,8),(64,3,8),(64,3,12),
                  (32,5,8),(64,5,8),(96,5,8),(96,5,12),
                  (96,8,10),(192,8,10),(192,12,12),(256,12,12)]
        rows=[]
        for w,eps,n in settings:
            row=integrate(w,eps,n)
            rows.append(row)
            print(w,eps,n,round(row["eta"],7),[round(x["ratio"],4) for x in row["response"]],flush=True)
        (HERE/"slabs.json").write_text(json.dumps(dict(dense_checks=checks,rows=rows),indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()

