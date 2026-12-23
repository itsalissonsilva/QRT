"""Import-safe physical model fixed by MODEL_SPEC_v1/v2.md; no file writes."""
from dataclasses import dataclass
from itertools import product
from math import gcd
import numpy as np
from scipy import sparse
from connected_geometry import strip_geometry

L=5
LAMBDA=1.0
GROWTH=0.23
HOPPING=0.17
REGIONS=((0,1,2,3),(1,2,3,4))
ENDPOINTS=(0,1,3,4)


def legal_words(cap=L):
    words=[()]
    for length in range(1,cap+1):
        words.extend(w for w in product((0,1),repeat=length)
                     if all(not(w[i]==w[i+1]==1) for i in range(length-1)))
    return words


def local_map(slots,region):
    region=tuple(region)
    exterior=tuple(i for i in range(slots.shape[1]) if i not in region)
    local=[tuple(map(int,row[list(region)])) for row in slots]
    outside=[tuple(map(int,row[list(exterior)])) for row in slots]
    labels=sorted(set(local))
    lookup={w:i for i,w in enumerate(labels)}
    mapping=np.array([lookup[w] for w in local])
    groups={}
    for i,w in enumerate(outside):
        groups.setdefault(w,[]).append(i)
    return labels,mapping,list(groups.values())


def reduce_diagonal(probabilities,slots,region):
    labels,mapping,_=local_map(slots,region)
    return np.bincount(mapping,weights=probabilities,minlength=len(labels)),labels,mapping


def reduce_matrix(matrix,slots,region):
    labels,mapping,groups=local_map(slots,region)
    out=np.zeros((len(labels),len(labels)),dtype=complex)
    for inds in groups:
        local=mapping[inds]
        out[np.ix_(local,local)]+=matrix[np.ix_(inds,inds)]
    return out


def entropy(matrix):
    if matrix.ndim==1:
        vals=matrix
    else:
        vals=np.linalg.eigvalsh((matrix+matrix.conj().T)/2)
    if vals.min() < -1e-10:
        raise ValueError("Nonpositive density")
    vals=vals[vals>1e-15]
    return float(-np.dot(vals,np.log(vals)))


def log_matrix(matrix):
    vals,vecs=np.linalg.eigh((matrix+matrix.conj().T)/2)
    if vals.min()<=0:
        raise ValueError("Reference must be faithful on declared support")
    return (vecs*np.log(vals))@vecs.conj().T


def hs_inner(a,b):
    return float(a.conjugate().multiply(b).sum().real)


def hs_norm(a):
    return float(np.sqrt(hs_inner(a,a)))


def quotient(operator,constraints):
    gram=np.array([[hs_inner(a,b) for b in constraints] for a in constraints])
    rhs=np.array([hs_inner(a,operator) for a in constraints])
    coefficients=np.linalg.pinv(gram,rcond=1e-12)@rhs
    residual=operator.copy()
    for coeff,c in zip(coefficients,constraints):
        residual=residual-coeff*c
    return residual,int(np.linalg.matrix_rank(gram,tol=1e-8))


def exact_constraint_rank(model,kind):
    """Integer elimination of diagonal budgets; H adds its nonzero off-diagonal part."""
    rows=[np.ones(model.dim,dtype=int),model.q.astype(int)]
    if kind in ("charges","common"):
        rows.extend(model.regional_q(list(r)).astype(int) for r in REGIONS)
    if kind=="common":
        rows.extend(model.pull_g(model.gslots[:,i]==value).astype(int)
                    for i in ENDPOINTS for value in (0,1,2))
    basis=[]
    for candidate in rows:
        row=[int(x) for x in candidate]
        for pivot,other in basis:
            if row[pivot]:
                a,b=other[pivot],row[pivot]
                row=[a*x-b*y for x,y in zip(row,other)]
                divisor=0
                for x in row: divisor=gcd(divisor,abs(x))
                if divisor>1: row=[x//divisor for x in row]
        if any(row):
            pivot=next(i for i,x in enumerate(row) if x)
            basis.append((pivot,row))
    assert hs_norm(model.exchange+model.hopping)>0
    return len(basis)+1


@dataclass
class Model:
    version: int
    words: list
    gslots: np.ndarray
    mslots: np.ndarray
    ng: np.ndarray
    nm: np.ndarray
    area: np.ndarray
    tile_area: float
    append: dict
    lower: list
    h: object
    h0: object
    exchange: object
    hopping: object
    q: np.ndarray
    pg: np.ndarray
    pm: np.ndarray
    prob: np.ndarray

    @property
    def dg(self): return len(self.words)
    @property
    def dm(self): return len(self.mslots)
    @property
    def dim(self): return self.dg*self.dm
    def diagonal(self,v): return sparse.diags(np.asarray(v,dtype=float),format="csr")
    def pull_g(self,v): return np.repeat(v,self.dm)
    def pull_m(self,v): return np.tile(v,self.dg)
    def regional_q(self,region):
        return self.pull_g((self.gslots[:,region]!=0).sum(axis=1))+self.pull_m(self.mslots[:,region].sum(axis=1))
    def constraints(self,kind="global"):
        result=[sparse.eye(self.dim,format="csr"),self.diagonal(self.q),self.h]
        if kind in ("charges","common"):
            result.extend(self.diagonal(self.regional_q(list(r))) for r in REGIONS)
        if kind=="common":
            result.extend(self.diagonal(self.pull_g(self.gslots[:,i]==value))
                          for i in ENDPOINTS for value in (0,1,2))
        return result
    def marginals(self,rho):
        t=rho.reshape(self.dg,self.dm,self.dg,self.dm)
        return np.trace(t,axis1=1,axis2=3),np.trace(t,axis1=0,axis2=2)
    def index(self,word,matter):
        gi=self.words.index(tuple(word))
        matches=np.flatnonzero(np.all(self.mslots==np.asarray(matter),axis=1))
        if len(matches)!=1: raise ValueError("Invalid matter basis state")
        return gi*self.dm+int(matches[0])


def build_model(version=2):
    if version not in (1,2): raise ValueError(version)
    words=legal_words()
    dg=len(words)
    lookup={w:i for i,w in enumerate(words)}
    gslots=np.array([tuple(c+1 for c in w)+(0,)*(L-len(w)) for w in words],dtype=int)
    ng=np.array([len(w) for w in words],dtype=float)
    branch=[strip_geometry(n) for n in range(L+1)]
    area=np.array([branch[len(w)]["area"] for w in words])
    tile_area=branch[1]["area"]
    # Independent Gram check on the frozen calibrated single triangle.
    vertices=np.array(branch[1]["vertices"],dtype=float)
    edges=vertices[1:]-vertices[0]
    gram=edges@edges.T
    assert abs(np.sqrt(np.linalg.det(gram))/2-tile_area)<1e-12
    append={}
    for i in range(L):
        for color in (0,1):
            rows=[];cols=[]
            for w,k in lookup.items():
                if len(w)==i and w+(color,) in lookup:
                    rows.append(lookup[w+(color,)]);cols.append(k)
            append[i,color]=sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(dg,dg))
    if version==2:
        mslots=np.array(list(product((0,1),repeat=L)),dtype=int)
    else:
        mslots=np.vstack([np.zeros((1,L),dtype=int),np.eye(L,dtype=int)])
    dm=len(mslots)
    mlookup={tuple(w):i for i,w in enumerate(mslots)}
    lower=[]
    for i in range(L):
        rows=[];cols=[]
        for w,k in mlookup.items():
            if w[i]:
                dest=list(w);dest[i]=0
                rows.append(mlookup[tuple(dest)]);cols.append(k)
        lower.append(sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(dm,dm)))
    exchange=sparse.csr_matrix((dg*dm,dg*dm))
    for (i,_),a in append.items():
        term=sparse.kron(a,lower[i],format="csr")
        exchange+=GROWTH*(term+term.T)
    hm=sparse.csr_matrix((dm,dm))
    for i in range(L-1):
        term=lower[i].T@lower[i+1]
        hm+=HOPPING*(term+term.T)
    hopping=sparse.kron(sparse.eye(dg),hm,format="csr")
    nm=mslots.sum(axis=1).astype(float)
    q=np.repeat(ng,dm)+np.tile(nm,dg)
    h0=sparse.diags(q,format="csr")
    h=h0+exchange+hopping
    pg=np.exp(-LAMBDA*ng);pg/=pg.sum()
    pm=np.exp(-LAMBDA*nm);pm/=pm.sum()
    return Model(version,words,gslots,mslots,ng,nm,area,tile_area,append,lower,
                 h,h0,exchange,hopping,q,pg,pm,np.kron(pg,pm))
