"""Join two local matter preparations in the existing four-station vacuum from independent readouts."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh, cg, LinearOperator
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"../gravitation/boundary-charges"/"frames"))
from station import frame_space, bundles, fock, SIGZ


def solve(size, sites):
    phases, kinetic, cc = frame_space(size)
    ident_m = sp.eye(70)
    ident_r = sp.eye(len(phases))
    h = sum(sp.kron(t,ident_m,format="csr") for t in kinetic)
    for a,b in enumerate(bundles()):
        h += sp.kron(sp.diags(1+.25*cc[:,a]),b,format="csr")
    seed = np.random.default_rng(37).normal(size=h.shape[0])
    en,u = eigsh(h,k=1,which="SA",v0=seed,tol=2e-13)
    e0 = en[0]
    psi=u[:,0]
    forces=[]
    for site in sites:
        m = np.zeros((8,8))
        m[2*site:2*site+2,2*site:2*site+2]=SIGZ
        forces.append(sp.kron(ident_r,fock(m),format="csr"))
    def center(vec):
        return vec-psi*np.vdot(psi,vec)
    op=LinearOperator(h.shape,matvec=lambda v:h@v-e0*v+psi*np.vdot(psi,v),dtype=complex)
    raw=np.column_stack([center(a@psi) for a in forces])
    cols=[]
    for a in raw.T:
        z,info=cg(op,a,rtol=2e-13,atol=1e-14)
        assert info==0
        cols.append(center(z))
    z=np.column_stack(cols)
    chi=2*(raw.conj().T@z).real
    assert np.max(np.abs(chi-chi.T))<1e-11
    chi=(chi+chi.T)/2
    # Independently prepare with local mass operations only. Infer both
    # target matter slopes from finite ground-state differences.
    physical=np.array([.37,-.21])
    bias=sum(k*a for k,a in zip(physical,forces))
    step=2e-4
    def read(s):
        _,ev=eigsh(h-s*bias,k=1,which="SA",v0=psi,tol=1e-13)
        vec=ev[:,0]
        prob=np.sum(abs(vec.reshape(-1,70))**2,axis=1)
        rods=np.sqrt(prob@((1+.25*cc)**2))
        seam=prob@(cc[:,sites[0]]*cc[:,sites[1]])
        vals=np.array([np.vdot(vec,a@vec).real for a in forces])
        return vals,rods,seam
    plus,minus=read(step),read(-step)
    b,r,prod=[(x-y)/(2*step) for x,y in zip(plus,minus)]
    common=np.linalg.solve(chi,b)
    solutions=[]
    for i,j in ((0,1),(1,0)):
        c1=b[i]/chi[i,i]
        residual=b[j]-chi[j,i]*c1
        schur=chi[j,j]-chi[j,i]**2/chi[i,i]
        a2=residual/schur
        coeff=np.zeros(2)
        coeff[i]=c1-chi[i,j]/chi[i,i]*a2
        coeff[j]=a2
        assert np.max(abs(coeff-common))<1e-12
        solutions.append(dict(first_station=int(sites[i]),unobserved_mass_after_first=float(chi[j,i]*c1),
                              second_mass_innovation=residual,additional_energy_cost=residual**2/(2*schur),
                              coefficients=coeff.tolist()))
    t=z@common
    origin=(abs(psi.reshape(-1,70))**2).sum(axis=1)
    dp=2*(psi.conj()*t).real.reshape(-1,70).sum(axis=1)
    rods=dp@((1+.25*cc)**2)/(2*np.sqrt(origin@((1+.25*cc)**2)))
    seam=dp@(cc[:,sites[0]]*cc[:,sites[1]])
    err=float(max(np.max(abs(rods-r)),abs(seam-prod)))
    assert err<3e-8
    return dict(angles=size,stations=sites,chi=chi.tolist(),measured_matter=b.tolist(),
                measured_rods=r.tolist(),predicted_rods=rods.tolist(),
                measured_cosine_product=prod,predicted_cosine_product=seam,
                energy_cost=b@common/2,orders=solutions,held_out_max_abs_error=err)


if __name__=="__main__":
    with threadpool_limits(1):
        rows=[solve(3,[0,1]),solve(3,[1,2]),solve(5,[0,1])]
    # A translated physical preparation must transport the rod response with it.
    assert np.max(np.abs(np.roll(rows[0]["measured_rods"],1)-rows[1]["measured_rods"]))<1e-8
    (HERE/"sequential.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    print([(r["angles"],r["chi"][0][1],r["held_out_max_abs_error"]) for r in rows])

