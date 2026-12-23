"""Retain both Wilson spin copies. Reduce only the regional partial trace."""
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh
from threadpoolctl import threadpool_limits
from station import N, CONFIGS, bundles, frame_space, fock


def marginal(rho, d):
    r = rho.reshape(d,16,d,16)
    return [rho, np.trace(r, axis1=0,axis2=2), np.trace(r, axis1=1,axis2=3)]


def local_reductions(d, states):
    masks = np.array(CONFIGS)
    loc = masks % 4
    rem = masks // 4
    la = (loc[:,None] + 4*loc[None,:]).ravel()
    rb = (rem[:,None] + 64*rem[None,:]).ravel()
    crossing = np.array([v.bit_count() for v in rem])[:,None]*np.array(
        [v.bit_count() for v in loc])[None,:]
    sign = ((-1)**crossing.ravel())/np.sqrt(d)
    density = {k:np.zeros((d*16,d*16),complex) for k in states}
    for env in product(range(d),repeat=3):
        mats = {}
        for k, state in states.items():
            a = np.zeros((d,16,4096),complex)
            for local in range(d):
                origin = np.ravel_multi_index(tuple((np.array(env)-local)%d), (d,)*3)
                a[local,la,rb] = state.reshape(d**3,-1)[origin]*sign
            mats[k] = a.reshape(d*16,-1)
        for k, a in mats.items():
            density[k] += a@mats["ground"].conj().T
    base = marginal(density.pop("ground"), d)
    mats, entropies = [], []
    for r in base:
        p, u = np.linalg.eigh(r)
        vals = -np.log(np.maximum(p,1e-28))*(p>1e-28)
        mats.append((u*vals)@u.conj().T)
        entropies.append(float(p@vals))
    slopes = {}
    for name, v in density.items():
        full, matter, frame = [float(np.trace(k@(r+r.conj().T)).real)
                               for k,r in zip(mats,marginal(v,d))]
        slopes[name] = dict(full=full, matter=matter, frames=frame,
                            conditional=full-matter, correlation=full-matter-frame)
    return entropies, slopes


def run():
    d, g = 3, .25
    phases, kinetic, c = frame_space(d)
    n = len(phases)
    i = sp.eye(70,format="csr")
    def lift(h):
        return sp.kron(i,h,format="csr")+sp.kron(h,i,format="csr")
    b = [sp.kron(sp.diags(1+g*c[:,e]),lift(h),format="csr")
         for e,h in enumerate(bundles())]
    ks = [sp.kron(k,sp.eye(4900),format="csr") for k in kinetic]
    ham = sum(b)+sum(ks)
    split = [ks[e]+(b[e]+b[(e-1)%4])/2 for e in range(4)]
    rng = np.random.default_rng(2026)
    ew,u = eigsh(ham,k=1,which="SA",tol=3e-12,
                 v0=rng.normal(size=ham.shape[0]))
    psi = u[:,0]
    mass = sp.kron(sp.eye(n),lift(fock(np.diag([1.,-1.,0,0,0,0,0,0]))),format="csr")
    b2 = (1+g*c)**2
    j = np.sqrt(np.sum(np.abs(psi.reshape(n,-1))**2,axis=1)@b2)
    states, out = {"ground":psi}, {}
    for key,op in (("lapse0",split[0]),("lapse_alt",split[0]-split[1]+split[2]-split[3]),
                   ("mass0",mass),("uniform",ham)):
        v = ham@(op@psi)-op@(ham@psi)
        states[key]=v
        dp = 2*np.sum(np.real(v.reshape(n,-1).conj()*psi.reshape(n,-1)),axis=1)
        dif = (np.roll(phases,-1,axis=1)-phases)%d
        bins = np.minimum(dif,d-dif)
        _,group=np.unique(bins,axis=0,return_inverse=True)
        out[key] = dict(gain_rms=(dp@b2/(2*j)).tolist(),
                        joint_cos_record_total_variation_speed=float(.5*np.sum(np.abs(
                            np.bincount(group,weights=dp)))),
                        tangent_norm=float(np.linalg.norm(v)),
                        site_energy=[float(2*np.vdot(v,h@psi).real) for h in split])
    ents, slopes = local_reductions(d,states)
    for k in out:
        out[k]["station0_modular"]=slopes[k]
    return dict(angle_points=d, coupling=g, sites=N, half_filling_per_copy=4, spin_copies=2,
                dimension=ham.shape[0],energy=float(ew[0]),
                residual=float(np.linalg.norm(ham@psi-ew[0]*psi)),gain_rms=j.tolist(),
                station0_entropies_full_matter_frames=ents,probes=out)


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        data=run()
    dest=Path(__file__).with_name("two_spin_d3.json")
    dest.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(dest.name,data["energy"],data["residual"])
