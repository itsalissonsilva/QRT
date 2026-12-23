"""Ground-state response for independent physical port sources and move rates."""
from pathlib import Path
import json

import numpy as np
from scipy.linalg import eigh
from scipy.special import entr
from threadpoolctl import threadpool_limits


HERE=Path(__file__).resolve().parent


def evaluate(z,activity,ports=3,capacity=8):
    labels=[(x,w) for x in range(2**ports) for w in range(2**(capacity-x.bit_count())) if not w&(w>>1)]
    x=np.array([a for a,_ in labels])
    n=np.array([capacity-a.bit_count() for a,_ in labels])
    weight=np.array([z**b.bit_count() for _,b in labels],float)
    ref=np.sqrt(weight/weight.sum())
    p=np.bincount(x,ref**2)
    k=-np.log(p[x])
    # Pure two-bank Schmidt calibration with weights z^k divided by Z_n(z).
    log_z=np.array([0.,np.log1p(z)])
    occ=np.array([0.,z/(1+z)])
    flat=[]
    for size in range(2,66):
        total=np.logaddexp(log_z[1],np.log(z)+log_z[0])
        colors=np.exp(log_z[1]-total)*occ[1]+np.exp(np.log(z)+log_z[0]-total)*(1+occ[0])
        log_z[:]=log_z[1],total
        occ[:]=occ[1],colors
        if size>=64:
            flat.append(total-np.log(z)*colors)
    a0=np.sqrt(3.)
    eta=(flat[1]-flat[0])/a0
    f=k+eta*a0*n
    index={v:i for i,v in enumerate(labels)}
    g=np.zeros((len(labels),)*2)
    def join(i,label,rate):
        j=index[label]
        ratio=ref[j]/ref[i]
        g[i,i]+=rate*ratio
        g[j,j]+=rate/ratio
        g[i,j]-=rate
        g[j,i]-=rate
    for i,(a,b) in enumerate(labels):
        for j in range(n[i]):
            other=b^(1<<j)
            if other>b and not other&(other>>1):
                join(i,(a,other),1.)
        for j in range(ports-1):
            if (a>>j)&3==1:
                join(i,(a^(3<<j),b),.7)
        loc=ports-a.bit_count()-1
        if loc>=0 and not a&(1<<loc):
            join(i,(a|(1<<loc),b%(1<<(n[i]-1))),activity)
    values,u=eigh(g)
    assert np.abs(values[0])<1e-11 and values[1]>0
    np.testing.assert_allclose(abs(u[:,0]),ref,atol=2e-13)
    def matrix_elements(ob):
        return u[:,1:].T@(ref*(ob-(ref**2)@ob))
    def susceptibility(left,right):
        return float(2*(matrix_elements(left)/values[1:])@matrix_elements(right))
    cent=ref*(f-(ref**2)@f)
    variance=cent@cent
    chi=susceptibility(f,f)
    lower=2*variance**2/(cent@g@cent)
    assert chi>0 and chi>=lower*(1-1e-8)
    sources=[]
    actual=[]
    for mask in range(1,2**ports):
        ob=((x&mask)==mask).astype(float)
        actual.append(ob)
        ds=susceptibility(k,ob)
        area=susceptibility(a0*n,ob)
        defect=susceptibility(f,ob)
        np.testing.assert_allclose(ds+eta*area,defect,atol=4e-14)
        sources.append(dict(occupied_mask=mask,dS_matter=ds,dA=area,observable_defect=defect))
    # No combined residual is used in choosing the one-, two-, and three-body probes.
    primitive=np.vstack([np.ones_like(f),*actual]).T
    fit=np.linalg.lstsq(primitive,f,rcond=None)[0]
    np.testing.assert_allclose(primitive@fit,f,atol=2e-13)
    np.testing.assert_allclose(fit[1:]@np.array([r["observable_defect"] for r in sources]),chi,atol=5e-13)
    h=3e-5
    def measure(field):
        state=eigh(g-field*np.diag(actual[0]),subset_by_index=[0,0])[1][:,0]**2
        return np.array([entr(np.bincount(x,state)).sum(),a0*(state@n)])
    finite=(measure(h)-measure(-h))/(2*h)
    np.testing.assert_allclose(finite,[sources[0]["dS_matter"],sources[0]["dA"]],atol=5e-7)
    return dict(activity=z,exchange_rate=activity,dimension=len(labels),ports=ports,capacity=capacity,
                eta=eta,gap=values[1],matter_probabilities=p.tolist(),variance=variance,
                chi_FF=chi,susceptibility_lower_bound=lower,sources=sources,site_centered=finite.tolist())


def run():
    data=[evaluate(z,a) for z in (1.,2.) for a in (.65,1.3,2.6)]
    for offset in (0,3):
        for row in data[offset:offset+3]:
            np.testing.assert_allclose(row["matter_probabilities"],data[offset]["matter_probabilities"])
    return data


if __name__=="__main__":
    with threadpool_limits(limits=1):
        data=run()
    (HERE/"virtual.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
