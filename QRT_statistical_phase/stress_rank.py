"""Vacuum stress spectral multiplicity at fixed timelike momentum, per Dirac pair shell."""
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import leggauss


ROOT=Path(__file__).resolve().parent
UNIT=np.eye(3)
PAULI=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ALPHA=np.array([np.kron(PAULI[0],p) for p in PAULI])
BETA=np.kron(PAULI[2],np.eye(2))
BASIS=[UNIT/np.sqrt(3),np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    BASIS.append((np.outer(UNIT[i],UNIT[j])+np.outer(UNIT[j],UNIT[i]))/np.sqrt(2))
BASIS=np.array(BASIS)


def shell(mass,omega):
    E=omega/2
    radius=np.sqrt(E*E-mass*mass)
    z,w=leggauss(10)
    gram=np.zeros((6,6))
    for cosine,weight in zip(z,w):
        for phi in 2*np.pi*np.arange(20)/20:
            p=radius*np.array([np.sqrt(1-cosine*cosine)*np.cos(phi),
                               np.sqrt(1-cosine*cosine)*np.sin(phi),cosine])
            h=np.einsum("i,ijk->jk",p,ALPHA)+mass*BETA
            u=np.linalg.eigh(h)[1]
            vertices=np.einsum("sij,j,ikl->skl",BASIS,p,ALPHA)
            transfer=(u[:,2:].conj().T@vertices@u[:,:2]).reshape(6,4)
            gram+=weight/40*(transfer@transfer.conj().T).real
    ratio=(radius/E)**2
    s=2*radius**2*(1-ratio)/3
    t=2*radius**2*(1-2*ratio/5)/3
    np.testing.assert_allclose(gram,np.diag([s]+[t]*5),atol=1e-13)
    vals=np.linalg.eigvalsh(gram)[::-1]
    return dict(mass=mass,omega=omega,gram=gram.tolist(),
                scalar_weight=s,traceless_weight_each=t,
                miss_best_one=float(sum(vals[1:])/sum(vals)),
                miss_singlet_only=float(5*t/(s+5*t)),
                rank=int(np.linalg.matrix_rank(gram,tol=1.e-11)))


if __name__=="__main__":
    directions=np.array([*UNIT,(UNIT[0]+UNIT[1])/np.sqrt(2),(UNIT[0]+UNIT[2])/np.sqrt(2),
                         (UNIT[1]+UNIT[2])/np.sqrt(2)])
    angular=np.einsum("ai,sij,aj->as",directions,BASIS,directions)
    scales=np.linalg.svd(angular,compute_uv=False)
    assert scales[-1]>.4
    data=dict(angular_singular_values=scales.tolist(),
              shells=[shell(m,w) for m in (0.,.2) for w in (.5,.6,.8)])
    (ROOT/"stress_rank.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print([(r["mass"],r["omega"],r["rank"],r["miss_best_one"]) for r in data["shells"]])
