"""Equilibration of an independently calibrated material boundary by conservative exchange."""
import json
from itertools import product
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import logsumexp
from selection import ROOT,S,T,CAP,WIDTH,OUT,ETA_OUT,ETA_TOP


def run(n,rates,refresh):
    addresses=np.array(list(product(range(4),repeat=n)),int)
    radix=4**np.arange(n-1,-1,-1)
    ids=np.arange(len(addresses))
    spins=S[addresses]
    flags=T[addresses]
    m=spins.mean(1)
    energy=m*m
    law=np.exp(.85*n*energy/2-logsumexp(.85*n*energy/2))
    c=CAP[addresses].mean(1)
    upper=WIDTH[addresses].mean(1)
    outside=12+OUT[addresses,np.roll(addresses,-1,axis=1)].mean(1)
    h=energy-law@energy
    def norm(v):
        return np.sqrt(law@(v*v))
    def fixed_energy(v):
        v=v-law@v
        return v-(law@(v*h))/(law@(h*h))*h
    def invariant(v):
        out=np.zeros_like(v)
        for q in np.unique(m):
            ix=m==q
            out[ix]=law[ix]@v[ix]/law[ix].sum()
        return out

    ij=[]; kl=[]; val=[]
    laplacian=np.zeros((n,n))
    def edges(target,value):
        ij.extend((ids,ids)); kl.extend((target,ids)); val.extend((value+0.*ids,-value+0.*ids))
    for i,rate in enumerate(rates):
        j=(i+1)%n
        delta=2*(addresses[:,j]//2-addresses[:,i]//2)
        edges(ids+delta*(radix[i]-radix[j]),rate)
        edges(ids+((addresses[:,i]^1)-addresses[:,i])*radix[i],refresh/2)
        laplacian[i,j]+=rate; laplacian[j,i]+=rate
        laplacian[i,i]-=rate; laplacian[j,j]-=rate
    gen=coo_matrix((np.concatenate(val),(np.concatenate(ij),np.concatenate(kl))),
                   shape=(len(ids),len(ids))).tocsr()
    assert np.max(abs(gen@energy))<1.e-13
    closed_defect=fixed_energy(c-ETA_OUT*outside)
    open_defect=fixed_energy(c-ETA_TOP*upper)
    assert norm(invariant(closed_defect))<2.e-14 and norm(invariant(open_defect))<2.e-14
    physical=[m,flags[:,0],(spins*np.roll(spins,-1,axis=1)).mean(1),
              np.sin(.65*spins[:,0]+.73*flags[:,1]-.4*spins[:,2]*spins[:,3])]
    scores=np.stack([fixed_energy(b) for b in physical],axis=1)
    records=[]
    d_t=(CAP-ETA_TOP*WIDTH)@T/4
    d_st=(CAP-ETA_TOP*WIDTH)@(S*T)/4
    material=(CAP-ETA_TOP*WIDTH)[addresses[:,0]]
    material=material-law@material
    for time in (0.,.35,1.,3.,10.,30.):
        now=expm_multiply(time*gen,np.column_stack([c,closed_defect,open_defect,material,spins[:,0]]))
        walk=expm(time*laplacian)[0]
        prediction=np.exp(-refresh*time)*flags[:,0]*(d_t+d_st*(spins@walk))
        assert max(abs(now[:,3]-prediction))<4.e-13
        assert max(abs(now[:,4]-spins@walk))<4.e-13
        records.append(dict(t=time,conditional=now[:,0]@(law[:,None]*scores),
                            signed_closed_residual=now[:,1]@(law[:,None]*scores),
                            worst_closed=norm(now[:,1]),worst_top=norm(now[:,2]),
                            local_kernel_error=max(abs(now[:,3]-prediction))))
    if refresh>0:
        assert records[-1]["worst_closed"]<1.e-7 and abs(records[-1]["conditional"][0])>.01
    else:
        assert records[-1]["worst_closed"]>.01
    # Pair-aligning pulse changes an internal step with no top-area or capacity slope.
    seam_test=[float(law@(scores[:,2]*observable)) for observable in (c,upper,outside)]
    assert max(abs(v) for v in seam_test[:2])<1.e-12 and abs(seam_test[-1])>.005
    # A sharp preparation and a mixture with a different energy distribution but the same mean.
    finite={}
    if n==5:
        def state(signs,secondary):
            return int((2*(np.array(signs)>0)+(np.array(secondary)>0).astype(int))@radix)
        i=state([-1,1,1,1,1],[1,1,1,1,1])
        j=state([-1,-1,-1,1,1],[-1,-1,1,-1,1])
        k=state([1,1,1,1,1],[-1,-1,-1,-1,-1])
        difference=np.zeros(len(ids)); difference[[i,j,k]]=[-1,2/3,1/3]
        assert abs(difference@energy)<1.e-14 and abs(difference@(energy**2))>.1
        obs=n*np.column_stack([c,outside])
        initial=difference@obs
        late=difference@expm_multiply(30*gen,obs)
        if refresh>0:
            np.testing.assert_allclose(late,[np.log(2),5.],atol=6.e-9,rtol=0)
        finite=dict(mean_m_change=difference@m,mean_energy_change=-n*(difference@energy)/2,
                    initial_total_changes=initial,final_total_changes=late)
    return dict(n=n,rates=list(rates),refresh=refresh,states=len(ids),seam_holdout=seam_test,
                invariant_coverage_error=norm(invariant(closed_defect)),history=records,finite_preparation=finite)


if __name__=="__main__":
    cases=[run(5,rates,nu) for rates,nu in (([.6]*5,.75),([.35,.9,.45,.7,1.1],.75),
                                               ([.6]*5,0.))]
    (ROOT/"exchange.json").write_text(json.dumps(cases,indent=2,default=lambda x:x.tolist())+"\n",encoding="utf-8")
    print([(c["refresh"],c["seam_holdout"],[r["worst_closed"] for r in c["history"]]) for c in cases])
