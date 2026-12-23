"""Release pure three-station matter-source preparations with no alternating Fourier component."""
import argparse
import json
import numpy as np
from scipy import sparse as sp
from scipy.linalg import eigh
from scipy.sparse.linalg import cg, LinearOperator
from threadpoolctl import threadpool_limits
from optimal_rods import HERE, CONFIGS, N, RW, SIGX, SIGZ, bundles, frame_space, vacuum
from station import fock


def calculate(d):
    phases,kin,cosine = frame_space(d)
    n = len(phases)
    gain = 1+.25*cosine
    h = sp.kron(sum(kin),sp.eye(70),format="csr")
    for e,b in enumerate(bundles()):
        h += sp.kron(sp.diags(gain[:,e]),b,format="csr")
    e0,psi = vacuum(h,np.random.default_rng(100).normal(size=h.shape[0]))
    delta = h-e0*sp.eye(h.shape[0],format="csr")
    def center(v):
        return v-psi*np.vdot(psi,v)
    reduced = LinearOperator(h.shape,dtype=complex,matvec=lambda v:delta@v+psi*np.vdot(psi,v))
    ia,ib = np.array(CONFIGS)%64,np.array(CONFIGS)//64
    def slab(state):
        m = np.zeros((n,64,4),complex)
        m[:,ia,ib]=state.reshape(n,70)
        return m.transpose(1,0,2).reshape(64,-1)
    m = slab(psi)
    u,s,_ = np.linalg.svd(m,full_matrices=False)
    pos=s>1e-14
    k = (u[:,pos]*(-2*np.log(s[pos])))@u[:,pos].conj().T
    star = np.sqrt(np.sum(abs(psi.reshape(n,70))**2,axis=1)@(gain**2))
    rop = psi[:,None]*np.repeat(gain**2/(2*star),70,axis=0)
    il,ir = np.s_[:2],np.s_[2:4]
    base = []
    for part in ("mass_left","mass_right","vector","wilson"):
        raw = np.zeros((8,8),complex)
        if part.startswith("mass"):
            if part=="mass_left": raw[il,il] = SIGZ
            else: raw[ir,ir] = SIGZ
        else:
            raw[il,ir] = np.exp(1j*np.pi/N)*(.5j*SIGX if part=="vector" else -.5*RW*SIGZ)
            raw[ir,il] = raw[il,ir].conj().T
        # 1 + lattice translation forbids momentum pi for every channel.
        local = raw+np.roll(raw,(2,2),(0,1))
        base.append(sp.kron(sp.eye(n),fock(local),format="csr"))
    x = []
    for b in base:
        v,info=cg(reduced,center(b@psi),atol=1e-14,rtol=2e-12,maxiter=2500)
        assert not info
        x.append(center(v))
    jac = 2*(rop.conj().T@np.stack(x,axis=1)).real
    modular = np.array([2*np.vdot(k@m,slab(v)).real for v in x])
    assert np.max(abs(np.array([1.,-1.,1.,-1.])@jac))<1e-10
    left,sing,right=np.linalg.svd(jac)
    assert sing[2]>1e-6 and sing[3]<1e-10
    # This one-dimensional coefficient kernel uses the gain instrument only.
    blind=right[-1]
    if blind[np.abs(blind).argmax()]<0: blind=-blind
    b=sum(weight*op for weight,op in zip(blind,base))
    def entropy(state):
        q=np.linalg.svd(slab(state),compute_uv=False)**2
        return -q[q>0]@np.log(q[q>0])
    def getrods(state):
        return np.sqrt(np.sum(abs(state.reshape(n,70))**2,axis=1)@(gain**2))
    step=.0005
    minus,plus=[vacuum(h-a*b,psi)[1] for a in (-step,step)]
    direct=(entropy(plus)-entropy(minus))/(2*step)
    dj=(getrods(plus)-getrods(minus))/(2*step)
    assert abs(direct-modular@blind)<1e-6 and abs(dj).max()<2e-8
    return dict(angles=d,receiver=[0,1,2],source_labels=["M0+M1","M1+M2","V0+V1","W0+W1"],
                material_period=4,reference_energy=e0,gain_matrix=jac.tolist(),
                alternating_response_per_source=(np.array([1,-1,1,-1])@jac).tolist(),
                rod_singular_values=sing.tolist(),modular_covector=modular.tolist(),
                unit_coefficient_null_source=blind.tolist(),rod_slopes=(jac@blind).tolist(),
                completion_slope=-modular@blind,finite_difference_step=step,
                direct_completion_slope=-direct,direct_gain_slopes=dj.tolist())


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("--angles",type=int,default=3)
    d=a.parse_args().angles
    with threadpool_limits(1):
        row=calculate(d)
    (HERE/f"bandlimited_d{d}.json").write_text(json.dumps(row,indent=2)+"\n",encoding="utf-8")
    print(d,row["rod_singular_values"],row["completion_slope"],row["direct_completion_slope"],row["direct_gain_slopes"])

