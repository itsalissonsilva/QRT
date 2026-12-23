"""WP6 helpers; read-only reuse of the audited WP5 linear algebra."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.linalg import expm,eigh
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'05-algebra-selection'))
from common import *
def save6(name,data):
    p=Path(__file__).parent/'results'/f'{name}.json'
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(p)
def local(op,site,n):
    return kron(*[op if i==site else I2 for i in range(n)])
def algebra_generated(generators,tol=1e-9):
    d=len(generators[0]); gs=generators+[g.conj().T for g in generators]
    basis=[]
    def add(a):
        v=vec(a).copy()
        if basis:
            q=np.column_stack(basis)
            for _ in range(2):v-=q@(q.conj().T@v)
        norm=np.linalg.norm(v)
        if norm>tol:basis.append(v/norm);return True
        return False
    add(np.eye(d,dtype=complex))
    i=0
    while i<len(basis) and len(basis)<d*d:
        a=unvec(basis[i],d)
        for g in gs:add(a@g)
        i+=1
    return basis_from_columns(np.column_stack(basis),d)
def root_fidelity(r,s):
    q=matrix_function(r,np.sqrt)
    w=eigh((q@s@q+(q@s@q).conj().T)/2,eigvals_only=True)
    if w.min() < -1e-12:raise ValueError('Nonpositive fidelity argument')
    return float(np.sqrt(np.maximum(w,0)).sum())
