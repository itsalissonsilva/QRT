"""Noncommuting spin-fusion constraints and their finite-ring completion weights."""
import json
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
from threadpoolctl import threadpool_limits


def words(length):
    paulis=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])/np.sqrt(3.)
    blocks=np.eye(2,dtype=complex)[None]
    for _ in range(length):
        blocks=(blocks[:,None]@paulis[None]).reshape(-1,2,2)
    return blocks


def ring(n=6):
    swap=np.eye(9).reshape(3,3,3,3).swapaxes(0,1).reshape(9,9)
    singlet=np.eye(3).ravel()/np.sqrt(3.)
    bond=(np.eye(9)+swap)/2-np.outer(singlet,singlet)
    def act(vector):
        state=vector.reshape([3]*n)
        acc=np.zeros_like(state)
        for i in range(n):
            axes=(i,(i+1)%n)
            block=np.moveaxis(state,axes,(0,1))
            changed=(bond@block.reshape(9,-1)).reshape(block.shape)
            acc+=np.moveaxis(changed,(0,1),axes)
        return acc.ravel()
    h=LinearOperator((3**n,3**n),matvec=act,dtype=float)
    levels,vec=eigsh(h,k=2,which="SA",v0=np.random.default_rng(14).normal(size=3**n),tol=2e-13)
    assert abs(levels[0])<1e-11 and levels[1]>0
    rows=[]
    for length in [1,2,3,4]:
        core=words(length)
        environment=words(n-length)
        amplitude=np.einsum("iab,jba->ij",core,environment)
        w=amplitude@amplitude.conj().T
        w/=np.trace(w)
        actual=vec[:,0].reshape(3**length,-1)
        rho=actual@actual.T
        error=float(np.linalg.norm(w-rho))
        assert error<2e-11
        a,b=(-1/3)**length,(-1/3)**(n-length)
        ps=(1+3*a)*(1+3*b)/(4*(1+3*a*b))
        pt=(1-a)*(1-b)/(4*(1+3*a*b))
        vals=np.linalg.eigvalsh(rho)
        observed=vals[vals>1e-10]
        predicted=np.array([ps,pt,pt,pt])
        np.testing.assert_allclose(observed,np.sort(predicted[predicted>1e-12]),atol=5e-12)
        rows.append(dict(length=length,composition_vs_physical_projector=error,
                         singlet_weight=ps,triplet_weight_per_state=pt,
                         modulus_eigenvalues=observed.tolist(),
                         modular_splitting=float(np.log(ps/pt)) if ps>0 else None))
    left=np.kron(bond,np.eye(3))
    right=np.kron(np.eye(3),bond)
    return dict(ring_length=n,gap=float(levels[1]),ground_energy=float(levels[0]),
                overlapping_constraint_commutator=float(np.linalg.norm(left@right-right@left,ord=2)),
                intervals=rows)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        data=ring()
    Path(__file__).with_name("fusion.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(data)
