"""Small exact counterexamples and analytic identities; no large sweep."""
import json
from itertools import permutations
from pathlib import Path
import numpy as np
from scipy.linalg import logm


def entropy(rho):
    w=np.linalg.eigvalsh(rho)
    return float(-np.sum(w[w>0]*np.log(w[w>0])))


def run():
    p=np.array([.5,.3,.2]); E=np.array([0.,1.,3.])
    min1=min(float(p[list(q)]@E) for q in permutations(range(3)))
    pp=np.kron(p,p); EE=(E[:,None]+E[None,:]).ravel()
    after=pp.copy();after[4],after[2]=after[2],after[4] # |11> and |02>
    out={'passivity':{'one_copy_ergotropy':float(p@E-min1),
                     'two_copy_work_by_explicit_swap':float((pp-after)@EE),
                     'probabilities':p.tolist(),'energies':E.tolist()},
         'thermal_GNS_generator':{'beta':1.,'eigenvalues':(E[:,None]-E[None,:]).ravel().tolist()},
         'reparametrization_counterexample':{'matter_energy':2.,'kappas':[.05,.1],
                                             'relational_rates':[1.1,1.2]}}
    I=np.eye(2);X=np.array([[0.,1.],[1.,0.]]);Z=np.diag([1.,-1.])
    Y=np.array([[0.,-1j],[1j,0.]])
    U=np.array([[1.,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
    marginal=0.
    for P in (X,Y,Z):
        evolved=U@np.kron(P,I)@U.T
        red=np.trace(evolved.reshape(2,2,2,2),axis1=0,axis2=2)
        marginal+=float(np.linalg.norm(red)**2)
    back=U.T@np.kron(I,Z)@U
    witness=back@np.kron(X,I)-np.kron(X,I)@back
    out['CNOT_signalling_counterexample']={'control_to_target_mixed_background_score':marginal,
                                         'full_Heisenberg_commutator_norm':float(np.linalg.norm(witness))}
    rho=np.diag([.6,.3,.1]); delta=np.array([[.1,.02,.01],[.02,-.04,.03],[.01,.03,-.06]])
    K=-logm(rho).real
    # Hessian of relative entropy = Bogoliubov-Kubo-Mori information.
    lam=np.diag(rho)
    bkm=0.
    for i in range(3):
        for j in range(3):
            c=1/lam[i] if i==j else (np.log(lam[i])-np.log(lam[j]))/(lam[i]-lam[j])
            bkm+=delta[i,j]**2*c
    rows=[]
    for e in (.01,.005,.0025):
        pert=rho+e*delta
        dS=entropy(pert)-entropy(rho); dK=float(np.trace((pert-rho)@K))
        relative=float(np.trace(pert@(logm(pert).real-logm(rho).real)))
        rows.append({'epsilon':e,'delta_S':dS,'delta_K':dK,'relative_entropy':relative,
                     'identity_error':abs(dK-dS-relative),'2D_over_epsilon2':2*relative/e**2})
    out['relative_entropy']={'BKM_hessian':bkm,'rows':rows}
    return out

if __name__=='__main__':
    out=run(); (Path(__file__).parent/'results'/'foundational_checks.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out,indent=2))
