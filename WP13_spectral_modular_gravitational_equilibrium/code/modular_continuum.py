"""WP13D: controlled Galerkin diagnostics of a SUPPLIED chiral modular net.

Not a calculation of modular operators selected by the principal finite chain.
The continuum standard pair / U(1)-current net is specified in WP13D.
Finite matrices do not possess a proper common-standard inclusion.
Run: python -X utf8 path/to/modular_continuum.py
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm, eigh
from scipy.special import jv, gamma

ROOT = Path(__file__).resolve().parents[1]


def bump(theta, centre, width):
    z = (theta-centre)/width
    ans = np.zeros_like(theta)
    inside = abs(z)<1
    ans[inside] = np.exp(-1/(1-z[inside]**2))
    return ans


def compact_current(theta, centre, radius, power=8):
    """q(theta)=i p Fourier[f](p), p=e^theta.

    Real f(x)=(1-((x-centre)/radius)^2)^power on its compact support.
    Fourier sign is +ipx; this maps translation of support by +s to e^{isp}.
    Norm dtheta equals the chiral-current norm integral p |Fourier[f]|² dp.
    """
    p = np.exp(theta)
    arg = p*radius
    transform = radius*np.sqrt(np.pi)*gamma(power+1)*(2/arg)**(power+.5)*jv(power+.5,arg)
    return 1j*p*transform*np.exp(1j*p*centre)


def unit(v):
    return v/np.linalg.norm(v)


def continuum_diagnostics(n, radius):
    theta = np.linspace(-radius,radius,n,endpoint=False)
    step = 2*radius/n
    freq = 2*np.pi*np.fft.fftfreq(n,d=step)
    p = np.exp(theta)
    U = lambda s,v: np.exp(1j*s*p)*v
    # L_M=log Delta_M=2 pi i d/dtheta. No principal-log branch is used.
    LM = lambda v: np.fft.ifft((-2*np.pi*freq)*np.fft.fft(v))
    M = lambda t,v: np.fft.ifft(np.exp(-2j*np.pi*t*freq)*np.fft.fft(v))
    N = lambda t,v: U(1,M(t,U(-1,v)))
    V = lambda t,v: N(-t,M(t,v))
    Pd = lambda v: (U(1,LM(U(-1,v)))-LM(v))/(2*np.pi)
    packets = [unit(bump(theta,c,w)*np.exp(1j*k*theta))
               for c,w,k in [(-.5,.75,0.),(.2,.8,.6),(.7,.65,-.4)]]
    # Finite P difference is Hermitian and traceless; it CANNOT be positive.
    eye = np.eye(n,dtype=complex)
    pdmat = np.column_stack([Pd(eye[:,i]) for i in range(n)])
    herm_error = np.linalg.norm(pdmat-pdmat.conj().T)
    pdmat = (pdmat+pdmat.conj().T)/2
    ev, eigvec = eigh(pdmat)
    exp_pd = lambda s,v: eigvec@(np.exp(1j*s*ev)*(eigvec.conj().T@v))
    relation_rows=[]
    for t in (-.12,-.06,.06,.12):
        for s in (.2,.45):
            correct=[]; wrong=[]; cocycle=[]; generator=[]; translation=[]
            for v in packets:
                lhs=M(t,U(s,M(-t,v)))
                correct.append(np.linalg.norm(lhs-U(np.exp(-2*np.pi*t)*s,v)))
                wrong.append(np.linalg.norm(lhs-U(np.exp(2*np.pi*t)*s,v)))
                cocycle.append(np.linalg.norm(V(t,v)-U(1-np.exp(2*np.pi*t),v)))
                generator.append(np.linalg.norm(Pd(v)-p*v)/np.linalg.norm(p*v))
                translation.append(np.linalg.norm(exp_pd(s,v)-U(s,v)))
            relation_rows.append(dict(t=t,s=s,covariance_defect=max(correct),
                wrong_sign_defect=max(wrong),cocycle_defect=max(cocycle),
                derived_generator_defect=max(generator),derived_translation_defect=max(translation)))
    comm=max(np.linalg.norm(V(-.09,V(.06,v))-V(.06,V(-.09,v))) for v in packets)
    # Genuine localized current smearings provide observable commutator witnesses.
    # f support (2,4) lies in N=A(1,infty). g supports lie below 1.
    q=unit(compact_current(theta,3.,1.))
    probes=[unit(compact_current(theta,c,r)) for c,r in [(.35,.45),(.7,.28),(-.3,.6)]]
    local=[]
    for t in (-.12,-.06,0.,.20,.25):
        transformed=M(t,q)
        a=np.exp(-2*np.pi*t)
        exact=compact_current(theta-2*np.pi*t,3.,1.)
        # Unitary continuum normalization is the original norm, not a fitted norm.
        exact/=np.linalg.norm(compact_current(theta,3.,1.))
        # W(q)=exp(i(a*(q)+a(q))): commutator norm =2|sin Im<q,g>|.
        witness=max(2*abs(np.sin(np.vdot(g,transformed).imag)) for g in probes)
        local.append(dict(t=t,exact_transformed_support=[2*a,4*a],
             expected_halfside_preservation=bool(t<=0),
             weyl_commutator_witness=float(witness),
             flow_vector_error=float(np.linalg.norm(transformed-exact))))
    # The opposite chiral boost uses M(-t), yielding the opposite dilation law.
    dual=max(np.linalg.norm(M(-.08,U(.3,M(.08,v)))-U(np.exp(2*np.pi*.08)*.3,v)) for v in packets)
    # Tensor-factor translations commute exactly, without a fitted cross constant.
    pair=np.outer(packets[0],packets[1])+.2*np.outer(packets[2],packets[0])
    pair/=np.linalg.norm(pair)
    plus=lambda s,w: np.column_stack([U(s,w[:,j]) for j in range(n)])
    minus=lambda s,w: np.vstack([U(s,w[j,:]) for j in range(n)])
    cross=np.linalg.norm(plus(.2,minus(.3,pair))-minus(.3,plus(.2,pair)))
    return dict(n=n,rapidity_radius=radius,rapidity_step=step,
        physical_momentum_range=[float(p.min()),float(p.max())],
        relation_rows=relation_rows,cocycle_commutator_defect=float(comm),
        derived_generator_hermiticity_error=float(herm_error),
        derived_generator_trace=float(ev.sum()),
        derived_generator_min_eigenvalue=float(ev.min()),
        derived_generator_max_eigenvalue=float(ev.max()),
        packet_positive_expectations=[float(np.vdot(v,pdmat@v).real) for v in packets],
        localization_witnesses=local,opposite_chiral_covariance_defect=float(dual),
        tensor_translation_commutator=float(cross),
        scope='Galerkin approximation to supplied continuum modular generators; no finite HSMI asserted.')


def finite_cyclicity_control():
    I=np.eye(2,dtype=complex)
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]],complex)
    Z=np.diag([1.,-1.]).astype(complex)
    basis=[np.kron(a,I)/2 for a in (I,X,Y,Z)]
    b=np.column_stack([a.ravel() for a in basis]);proj=b@b.conj().T
    product=np.kron(np.diag([.7,.3]),np.diag([.6,.4]))
    correlated=expm(-(.4*np.kron(Z,I)+.3*np.kron(I,Z)+.6*np.kron(X,X)))
    correlated/=np.trace(correlated)
    rows=[]
    for label,rho in [('product',product),('correlated',correlated)]:
        ev,u=eigh(rho);logrho=(u*np.log(ev))@u.conj().T;root=(u*np.sqrt(ev))@u.conj().T
        rank=np.linalg.matrix_rank(np.column_stack([(a@root).ravel() for a in basis]))
        for t in (-.2,.2):
            flow=expm(1j*t*logrho)
            imgs=np.column_stack([(flow@a@flow.conj().T).ravel() for a in basis])
            rows.append(dict(state=label,t=t,leakage=float(np.linalg.norm((np.eye(16)-proj)@imgs,2)),
                N_cyclic_rank=int(rank),ambient_GNS_dimension=16))
    return rows


def main():
    rows=[]
    for n,r in [(64,5.),(128,5.5),(256,6.),(512,6.5)]:
        out=continuum_diagnostics(n,r);rows.append(out)
        print('grid',n,'cocycle',max(x['cocycle_defect'] for x in out['relation_rows']),flush=True)
    finite=finite_cyclicity_control()
    first,last=rows[0],rows[-1]
    errors=lambda r,k:max(x[k] for x in r['relation_rows'])
    assert errors(last,'covariance_defect')<errors(first,'covariance_defect')/10
    assert errors(last,'cocycle_defect')<errors(first,'cocycle_defect')/10
    assert errors(last,'derived_generator_defect')<errors(first,'derived_generator_defect')/10
    assert errors(last,'derived_translation_defect')<errors(first,'derived_translation_defect')/10
    assert last['cocycle_commutator_defect']<first['cocycle_commutator_defect']/10
    assert min(x['wrong_sign_defect'] for x in last['relation_rows'])>.1
    assert all(r['derived_generator_min_eigenvalue']<0<r['derived_generator_max_eigenvalue'] for r in rows)
    assert min(last['packet_positive_expectations'])>0
    assert max(x['weyl_commutator_witness'] for x in last['localization_witnesses'] if x['t']<=0)<1e-8
    assert min(x['weyl_commutator_witness'] for x in last['localization_witnesses'] if x['t']>0)>1
    assert last['tensor_translation_commutator']<1e-12
    assert max(r['leakage'] for r in finite if r['state']=='product')<1e-12
    assert min(r['leakage'] for r in finite if r['state']=='correlated')>.2
    assert all(r['N_cyclic_rank']<r['ambient_GNS_dimension'] for r in finite)
    data=ROOT/'data';data.mkdir(parents=True,exist_ok=True)
    payload=dict(model='Supplied chiral U(1) current standard pair, not a chain-derived continuum.',
        checks_passed=14,rows=rows)
    (data/'modular_continuum.json').write_text(json.dumps(payload,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    (data/'modular_finite_obstruction.json').write_text(json.dumps(finite,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print('14 checks passed; wrote only WP13 modular data.',flush=True)


if __name__=='__main__':main()
