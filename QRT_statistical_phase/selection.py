"""Critical aperture assembly: regional completion, physical volume, and preparation-cost bounds."""
from itertools import product
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh_tridiagonal, expm
from scipy.special import gammaln, logsumexp, gamma


ROOT=Path(__file__).resolve().parent
S=np.array([-1,-1,1,1])
T=np.array([-1,1,-1,1])
# A length-three bar and the placement of its duplicate have independent two-position latches.
WIDTH=np.where(S<0,3,1)*np.where(T>0,2,1)
DEPTH=6//WIDTH
CAP=np.log(np.where(S<0,2,1)*np.where(T>0,3,1))
C_S=float(CAP@S/4)
TOP_S=float(WIDTH@S/4)
ETA_TOP=C_S/TOP_S
OUT=WIDTH[:,None]+WIDTH[None,:]+abs(DEPTH[:,None]-DEPTH[None,:])
OUT_S=float(np.mean(OUT*(S[:,None]+S[None,:])))
ETA_OUT=C_S/OUT_S


def gibbs(n,coupling):
    k=np.arange(n+1)
    m=(2*k-n)/float(n)
    logp=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)+coupling*n*m*m/2
    return m,np.exp(logp-logsumexp(logp))


def orientations(count,spin_moments):
    # Probability of any particular address tuple on distinct sites; t signs are unbiased.
    labels=np.array(list(product(range(4),repeat=count)))
    signs=S[labels]
    probability=np.zeros(len(labels))
    for included in product((False,True),repeat=count):
        ix=np.flatnonzero(included)
        probability+=spin_moments[len(ix)]*np.prod(signs[:,ix],axis=1)
    return labels.T,probability/(4**count)


def statistics(n,k):
    m,p=gibbs(n,k)
    powers=[np.ones_like(m),m]
    for r in range(1,4):
        powers.append((n*m*powers[r]-r*powers[r-1])/(n-r))
    mom=np.array([p@v for v in powers])
    probs={r:orientations(r,mom) for r in (2,3,4)}
    m2=p@(m*m)
    energyvar=p@((m*m-m2)**2)
    def projected_var(B):
        (i,j),p2=probs[2]
        mean=p2@B[i,j]
        centered=B-mean
        same=probs[2][1]@(centered**2).ravel()
        (i,j,l),p3=probs[3]
        adj=p3@(centered[i,j]*centered[j,l])
        (i,j,l,o),p4=probs[4]
        sep=p4@(centered[i,j]*centered[l,o])
        variance=(same+2*adj+(n-3)*sep)/n
        cond=B.mean()+np.mean(B*(S[:,None]+S[None,:]))*m+np.mean(B*S[:,None]*S[None,:])*powers[2]
        cov=p@((cond-mean)*(m*m-m2))
        return variance-cov**2/energyvar
    cap=(CAP[:,None]+CAP[None,:])/2
    top=(WIDTH[:,None]+WIDTH[None,:])/2
    rms_c=np.sqrt(projected_var(cap))
    top_error=np.sqrt(projected_var(cap-ETA_TOP*top))
    out_error=np.sqrt(projected_var(cap-ETA_OUT*OUT))
    d_t=float((CAP-ETA_TOP*WIDTH)@T/4)
    d_st=float((CAP-ETA_TOP*WIDTH)@(S*T)/4)
    np.testing.assert_allclose(top_error,np.hypot(d_t,d_st)/np.sqrt(n),rtol=1e-7)
    return dict(n=n,coupling=k,magnetization_variance=m2,binder=1-(p@m**4)/(3*m2*m2),
                rms_completion=rms_c,top_residual=top_error,closed_residual=out_error,
                relative_top=top_error/rms_c,relative_closed=out_error/rms_c,
                critical_scaled_completion=n**.25*rms_c,critical_scaled_closed_error=n**.25*out_error,
                top_area_heldout=float((p@(m*m))*TOP_S),closed_area_heldout=float(m2*OUT_S),
                capacity_heldout=float(m2*C_S))


def frontier_check():
    # For small systems actually build the union of occupied priced voxels and count exterior faces.
    def count_box(indices):
        x=0
        cells=set()
        for j in indices:
            cells.update((x+dx,0,z) for dx in range(WIDTH[j]) for z in range(DEPTH[j]))
            x+=WIDTH[j]
        area=0
        for a,b,c in cells:
            for da,db,dc in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                area+=((a+da)%x,b+db,c+dc) not in cells
        return len(cells),area
    n=4
    cap,top,outer,energy,mag,spec,log_marginal=[],[],[],[],[],[],[]
    for z in product(range(4),repeat=n):
        ix=list(z)
        v,a=count_box(ix)
        assert v==6*n
        np.testing.assert_equal(a,12*n+sum(OUT[z[j],z[(j+1)%n]] for j in range(n)))
        w=WIDTH[ix].sum()
        m=S[ix].mean()
        h=-n*m*m/2
        cap.append(CAP[ix].mean())
        top.append(w/n)
        outer.append(a/n)
        energy.append(h); mag.append(m); spec.append(T[ix].mean())
        d_m=int(np.prod(np.where(S[ix]>0,2,1)*np.where(T[ix]<0,3,1)))
        # Each matter eigenstate in the flag block has probability p_z/d_M.
        log_marginal.append(-h-np.log(d_m))
    cap,top,outer,en,mag,spec,log_marginal=map(np.array,(cap,top,outer,energy,mag,spec,log_marginal))
    weights=np.exp(-en-logsumexp(-en))
    def cov(x,y):
        return weights@((x-weights@x)*(y-weights@y))
    rows=[]
    for b in (mag,spec,mag*spec,np.sin(1.7*mag+.8*spec)):
        b=b-cov(b,en)/cov(en,en)*en
        c,t,o=[cov(x,b) for x in (cap,top,outer)]
        assert abs(c-cov(log_marginal,b)/n)<1.e-13
        rows.append(dict(completion=c,top=t,outer=o,modular_balance=c-cov(log_marginal,b)/n))
    assert abs(rows[0]["completion"]-ETA_OUT*rows[0]["outer"])<1e-12
    # Absolute held-out spectator source exp(h sum_i t_i); even at criticality it has a genuine direction.
    witness=dict(capacity=CAP@T/4,area=WIDTH@T/4,scaled_prediction=ETA_TOP*(WIDTH@T/4))
    return dict(boxes=4**n,volume=6*n,rows=rows,spectator_field=witness)


def rates(n,k):
    m=(2*np.arange(n+1)-n)/n
    up=n*(1-m)/4*(1+np.tanh(k*(m+1/n)))
    down=n*(1+m)/4*(1-np.tanh(k*(m-1/n)))
    return up,down


def spectral(n,k):
    up,down=rates(n,k)
    eig=eigh_tridiagonal(up+down,-np.sqrt(up[:-1]*down[1:]),select="i",select_range=(0,2),
                         eigvals_only=True)
    assert eig[1]>0 and abs(eig[0])<2e-11
    return dict(n=n,coupling=k,gap=eig[1],root_n_gap=np.sqrt(n)*eig[1])


def dynamics():
    n=4; k=1.; nu=.7
    configs=list(product(range(4),repeat=n))
    index={c:j for j,c in enumerate(configs)}
    states=np.array(configs)
    m=S[states].mean(1)
    r=T[states].mean(1)
    w=(S[states]*T[states]).mean(1)
    d=CAP[states].mean(1)-ETA_TOP*WIDTH[states].mean(1)
    p=np.exp(k*n*m*m/2-logsumexp(k*n*m*m/2))
    d=d-p@d
    gen=np.zeros((len(states),)*2)
    for row,state in enumerate(configs):
        for j,flag in enumerate(state):
            for mask,rate in [(2,(1-S[flag]*np.tanh(k*(m[row]-S[flag]/n)))/2),(1,nu/2)]:
                nxt=list(state); nxt[j]=flag^mask
                gen[row,index[tuple(nxt)]]+=rate
                gen[row,row]-=rate
    np.testing.assert_allclose(p[:,None]*gen,(p[:,None]*gen).T,atol=1.e-14)
    d_t=float((CAP-ETA_TOP*WIDTH)@T/4)
    d_st=float((CAP-ETA_TOP*WIDTH)@(T*S)/4)
    rows=[]
    for time in (0.,.45,1.4,3.):
        evolved=expm(time*gen)
        tag=S[states[:,0]]
        spin_correlation=(p*tag)@(evolved@tag)
        observed=(p*d)@(evolved@d)
        predicted=np.exp(-nu*time)*(d_t*d_t+d_st*d_st*spin_correlation)/n
        np.testing.assert_allclose(observed,predicted,atol=5e-14)
        rows.append(dict(time=time,measured=observed,predicted=predicted,spin_correlation=spin_correlation))
    return dict(size=n,refresh_rate=nu,rows=rows)


if __name__=="__main__":
    sizes=[32,128,512,2048,8192,32768]
    rows=[statistics(n,k) for k in (.65,1.,1.3) for n in sizes]
    critical=[r for r in rows if r["coupling"]==1.]
    coeff=np.sqrt(12)*gamma(.75)/gamma(.25)
    assert abs(np.sqrt(sizes[-1])*critical[-1]["magnetization_variance"]/coeff-1)<.02
    assert critical[-1]["relative_closed"]<critical[0]["relative_closed"]/4
    result=dict(width=WIDTH.tolist(),depth=DEPTH.tolist(),eta_top=ETA_TOP,eta_closed=ETA_OUT,
                critical_variance_constant=coeff,frontier=frontier_check(),moments=rows,
                gaps=[spectral(n,k) for k in (.65,1.) for n in (64,256,1024,4096)],
                dynamics=dynamics())
    (ROOT/"selection.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(critical[0],critical[-1],result["dynamics"]["rows"][-1])
