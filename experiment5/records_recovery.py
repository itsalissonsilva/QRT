"""Classical records, discord control, multipartite independence and Petz recovery."""
import numpy as np
from scipy.optimize import brentq
from common import *

def h(p):
    return -sum(x*np.log(x) for x in (p,1-p) if x>0)

def cmi(rho,dims):
    return (entropy(partial_trace(rho,dims,[0,1]))+entropy(partial_trace(rho,dims,[1,2]))
            -entropy(partial_trace(rho,dims,[1]))-entropy(rho))

def petz_from_ab(rho,dims):
    da,db,dc=dims
    rab=partial_trace(rho,dims,[0,1]);rbc=partial_trace(rho,dims,[1,2]);rb=partial_trace(rho,dims,[1])
    p,u=np.linalg.eigh(rb)
    if p.min()<=0:raise ValueError('Faithful B marginal required in this experiment')
    inv=(u*(1/np.sqrt(p)))@u.conj().T
    q,w=np.linalg.eigh(rbc)
    if q.min() < -1e-12:raise ValueError('Nonpositive BC')
    # Exact support square root, with roundoff-negative zero modes only removed.
    root=(w*np.sqrt(np.maximum(q,0)))@w.conj().T
    sandwich=kron(np.eye(da),inv)@rab@kron(np.eye(da),inv)
    left=kron(np.eye(da),root)
    return left@kron(sandwich,np.eye(dc))@left.conj().T

def run():
    records=[]
    for overlap in (0.,.6,.95):
        for fragments in (1,2,3):
            r=overlap**fragments;pe=(1-np.sqrt(1-r*r))/2
            records.append(dict(overlap=overlap,fragments=fragments,
              cq_mutual_information=h((1+r)/2),holevo=h((1+r)/2),
              helstrom_mutual_information=h(.5)-h(pe),helstrom_error=pe))
    bell=np.array([1,0,0,1])/np.sqrt(2);br=np.outer(bell,bell)
    werner=lambda p:p*br+(1-p)*np.eye(4)/4
    p=brentq(lambda p:entropy(werner(p))-np.log(2),0,1)
    wc=np.log(2)-h((1+p)/2)
    # Conditional record labels are identical; three extra bits have even parity.
    # Pairwise conditional independence holds, joint conditional independence fails.
    parity=np.zeros((2,4,4,4))
    for s in range(2):
        for x in range(2):
            for y in range(2):parity[s,2*s+x,2*s+y,2*s+(x^y)]=1/8
    H=lambda a:-sum(v*np.log(v) for v in a.flatten() if v>0)
    hs=H(parity.sum(axis=(1,2,3)))
    he=[H(parity.sum(axis=tuple(j for j in (1,2,3) if j!=i)))-hs for i in (1,2,3)]
    pair=[]
    for i,j in ((1,2),(1,3),(2,3)):
        hij=H(parity.sum(axis=tuple(k for k in (1,2,3) if k not in (i,j))))-hs
        pair.append(he[i-1]+he[j-1]-hij)
    total=sum(he)-(H(parity)-hs)
    prob=np.empty((2,2,2))
    for a in range(2):
        for b in range(2):
            for c in range(2):prob[a,b,c]=.5*(.9 if a==b else .1)*(.8 if c==b else .2)
    markov=np.diag(prob.flatten())
    pert=prob.copy()
    for a in range(2):
        for b in range(2):
            for c in range(2):pert[a,b,c]+=.003*(-1)**(a+b+c)
    quantum=kron(br,br) # A, B_left, B_right, C; B is the middle two qubits.
    examples={}
    for name,rho,dims in [('classical',markov,[2,2,2]),('perturbed_classical',np.diag(pert.flatten()),[2,2,2]),('quantum_split_B',quantum,[2,4,2])]:
        rec=petz_from_ab(rho,dims)
        examples[name]=dict(cmi=cmi(rho,dims),petz_trace_distance=trace_distance(rho,rec),
                            minimum_eigenvalue=float(np.linalg.eigvalsh(rho).min()))
    return dict(records=records,werner_control=dict(p=p,mutual_information=np.log(2),
      system_entropy=np.log(2),accessible_classical_correlation=wc,discord=np.log(2)-wc),
      parity_control=dict(pairwise_conditional_information=pair,conditional_total_correlation=total),
      markov_recovery=examples,logs='natural',assumptions='Output channels, fragments, preparation/control classes explicitly supplied; no inferred metric.')

if __name__=='__main__':save('records_recovery',run())
