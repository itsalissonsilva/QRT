"""Two finite discrimination rates and a pure-state tangent under total-spin readout."""
from math import log
from pathlib import Path
import json

import numpy as np
from scipy.special import gammaln, logsumexp


def log_law(n, a):
    k=np.arange(n//2+1,dtype=float)
    mult=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)+np.log((n-2*k+1)/(n-k+1))
    size=n-2*k+1
    if a==.5:
        p=mult+np.log(size)-n*log(2.)
    else:
        h=(1-a)/a
        p=mult+(n-k)*log(a)+k*log(1-a)+np.log(-np.expm1(size*log(h)))-np.log1p(-h)
    return p-logsumexp(p)


def divergence(log_p,log_q):
    return float(np.exp(log_p)@(log_p-log_q))


def log_pooled(p):
    return np.array([logsumexp([p[j]+p[k-j] for j in range(max(0,k-len(p)+1),min(k,len(p)-1)+1)])
                     for k in range(2*len(p)-1)])


def main():
    a=.75
    input_D=a*log(2*a)+(1-a)*log(2*(1-a))
    rows=[]
    for n in (2,8,32,128,512,2048):
        p=log_law(n,a)
        q=log_law(n,.5)
        measured=divergence(p,q)
        pooled=divergence(log_pooled(p),log_pooled(q))
        first=input_D-measured/n
        second=(2*measured-pooled)/(2*n)
        assert -1e-10<=first<=log(n+1)/n+1e-12
        assert -1e-10<=second<=log(n+1)/n+1e-12
        rows.append(dict(copies=n,first_loss_per_copy=first,pooling_loss_per_copy=second,
                         upper_bound=log(n+1)/n))
    report=dict(a=a,quantum_discrimination_per_copy=input_D,
                pure_completion_slope=log(a/(1-a)),collective_pointer_slope=0.,measurements=rows)
    Path(__file__).with_suffix(".json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(rows[-1])


if __name__=="__main__":
    main()
