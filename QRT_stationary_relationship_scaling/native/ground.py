"""Stationary, one-fermion BCC Wilson model with 13 quantum relative rotors."""
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]/"QRT_common_state_sector"/"code"))
from controller import PORTS, one_edge

SITES = np.asarray(list(product(range(2),repeat=3))) @ PORTS[:3]
EDGES = [(i,j) for i,j in combinations(range(8),2) if np.all(abs(SITES[i]-SITES[j])==1)]
SPIN = 32
INERTIA = 4.
MASS = .95
G = .25


def rotor_basis(cutoff):
    sets = [links for length in range(cutoff+1) for links in
            combinations_with_replacement(range(len(EDGES)),length)]
    arr = np.array([np.bincount(s,minlength=len(EDGES)) for s in sets], dtype=np.int8)
    lookup = {tuple(row):i for i,row in enumerate(arr)}
    return arr,lookup


def construct(cutoff, amplitude):
    numbers, lookup = rotor_basis(cutoff)
    totals = numbers.sum(axis=1)
    inside = np.flatnonzero(totals<cutoff)
    kinetic = numbers.astype(float)**2 @ np.ones(len(EDGES))/(2*INERTIA)
    spin_matrices = []
    cosine = []
    h = sparse.kron(sparse.diags(kinetic),sparse.eye(SPIN),format="csr")
    flat = MASS*np.kron(np.eye(len(SITES)),np.diag([1.,1.,-1.,-1.])).astype(complex)
    for e,(i,j) in enumerate(EDGES):
        ids = np.r_[4*i:4*i+4,4*j:4*j+4]
        full = np.zeros((SPIN,SPIN),complex)
        full[np.ix_(ids,ids)] = one_edge(SITES[j]-SITES[i])
        spin_matrices.append(full)
        flat += full
        bigger = numbers[inside].copy()
        bigger[:,e] += 1
        to = [lookup[tuple(n)] for n in bigger]
        vals = np.where(numbers[inside,e]==0,1/np.sqrt(2),.5)
        step = sparse.coo_matrix((vals,(to,inside)),shape=(len(numbers),len(numbers))).tocsr()
        shift = step+step.T
        cosine.append(shift)
        if amplitude:
            h += G*amplitude*sparse.kron(shift,sparse.csr_matrix(full),format="csr")
    h += sparse.kron(sparse.eye(len(numbers)),sparse.csr_matrix(flat),format="csr")
    return h, numbers, spin_matrices, cosine


def time_reverse(state):
    spinor = state.conj().reshape(-1,8,2,2)
    return (spinor[...,::-1]*np.array([1.,-1.])).reshape(-1,SPIN)


def ground(cutoff, amplitude, warm):
    h, numbers, hops, cosines = construct(cutoff, amplitude)
    dim = h.shape[0]
    rng = np.random.default_rng(137101)
    initial = rng.normal(size=dim)+1j*rng.normal(size=dim)
    if warm is not None:
        initial *= 1e-10
        initial[:warm.size] += warm.ravel()
    # Multiple vectors at two cutoffs check the dimension of the low eigenspace.
    roots = 4 if cutoff in (1,3) else 1
    ener, vectors = eigsh(h,k=roots,which="SA",v0=initial,tol=8e-12,ncv=18)
    order = np.argsort(ener)
    energy = ener[order[0]]
    psi = vectors[:,order[0]].reshape(-1,SPIN)
    partner = time_reverse(psi)
    residual = max(np.linalg.norm(h@w.ravel()-energy*w.ravel()) for w in (psi,partner))
    assert residual<5e-10 and abs(np.vdot(psi,partner))<2e-13
    if roots>1:
        assert abs(ener[order[1]]-energy)<1e-9
        assert ener[order[2]]-energy>.04
    prob = np.sum(abs(psi)**2,axis=1)
    assert np.isclose(prob.sum(),1.)
    shell = numbers.sum(axis=1)==cutoff
    coupling = G*amplitude
    gains = []
    omitted_bound = 0.
    for e,shift in enumerate(cosines):
        projected = shift@psi
        w_raise = np.where(numbers[shell,e]==0,1/np.sqrt(2),.5)
        mean = np.vdot(psi,projected).real
        mean2 = np.vdot(projected,projected).real+np.dot(w_raise**2,prob[shell])
        rms = np.sqrt(1+2*coupling*mean+coupling**2*mean2)
        gains.append(float(rms))
        edge_on_shell = ((psi[shell]*w_raise[:,None])@hops[e].T)
        omitted_bound += abs(coupling)*np.linalg.norm(edge_on_shell)
    info = dict(cutoff=cutoff,amplitude=amplitude,dimension=dim,energy=float(energy),
                lowest_energies=sorted(map(float,ener)),stationary_residual=float(residual),
                outside_residual_upper_bound=float(omitted_bound),
                shell_probability=float(prob[shell].sum()),link_rms_gains=gains)
    return psi, partner, numbers, info


def entropy(vals):
    assert np.min(vals) > -3e-12
    vals = np.maximum(vals,0.)
    return float(-xlogy(vals,vals).sum())


def entropies(psi, partner, numbers, sites):
    touched = [e for e,pair in enumerate(EDGES) if set(pair)&set(sites)]
    assert all(not set(pair)<=set(sites) for pair in EDGES)
    # Tracing the physical partners makes every observed |k| label a classical block.
    keys,inverse = np.unique(numbers[:,touched],axis=0,return_inverse=True)
    ids = [4*s+f for s in sites for f in range(4)]
    n = len(ids)
    blocks = np.zeros((len(keys),n+1,n+1),complex)
    for state in (psi,partner):
        occupied = state[:,ids]
        v = np.sum(abs(state)**2,axis=1)-np.sum(abs(occupied)**2,axis=1)
        np.add.at(blocks[:,0,0],inverse,.5*v)
        for i in range(n):
            products = .5*occupied[:,i,None]*occupied.conj()
            np.add.at(blocks[:,1+i,1:],inverse,products)
    prob = np.trace(blocks,axis1=1,axis2=2).real
    assert abs(prob.sum()-1)<5e-12
    # For |k|>0 physical endpoint momenta have independent equiprobable signs.
    sign_entropy = np.log(2.)*np.dot(prob,np.count_nonzero(keys,axis=1))
    return np.array([entropy(np.linalg.eigvalsh(blocks))+sign_entropy,
                     entropy(np.linalg.eigvalsh(blocks.sum(axis=0))),
                     entropy(prob)+sign_entropy])


def run(cutoff, amplitude, warm=None, crosscheck=False):
    psi, partner, nums, info = ground(cutoff,amplitude,warm)
    store = {}
    def get(sites):
        key = tuple(sorted(sites))
        if key not in store:
            store[key] = entropies(psi,partner,nums,key)
        return store[key]
    def compare(a,b):
        i,j,ic = get(a)+get(b)-get(a+b)
        assert i+3e-12>=max(j,ic) and ic>-3e-12
        return dict(left=a,right=b,full_MI=i,matter_MI=j,controller_MI=ic,excess=(i-j)/2)
    info["pairs"]=[]
    for i,j in combinations(range(len(SITES)),2):
        if (i,j) in EDGES:
            continue
        cell = compare([i],[j])
        cell["distance"] = float(np.linalg.norm(SITES[i]-SITES[j]))
        info["pairs"].append(cell)
    info["planes"]=[]
    for x,y in ((-1,1),(0,2),(-1,2)):
        sample = compare(np.flatnonzero(SITES[:,0]==x).tolist(),np.flatnonzero(SITES[:,0]==y).tolist())
        info["planes"].append(dict(x_planes=[x,y],**sample))
    if crosscheck:
        # Explicit Schmidt matrix indexed by true physical endpoint momenta.
        for a in ((0,),(3,),(0,3)):
            native = explicit_trace(psi,partner,nums,a)
            error = np.amax(abs(native-get(a)))
            assert error<3e-12
            info["direct_trace_max_error"] = max(info.get("direct_trace_max_error",0.),float(error))
    return info,psi


def explicit_trace(psi,partner,numbers,sites):
    def trace(keep_c,keep_m):
        rows,cols,entries={},{},[]
        for branch,state in enumerate((psi,partner)):
            for ix,magnitudes in enumerate(numbers):
                active = np.flatnonzero(magnitudes)
                for signs in product((-1,1),repeat=len(active)):
                    k=magnitudes.copy()
                    k[active]*=np.array(signs,dtype=k.dtype)
                    left,right=[],[]
                    for e,(i,j) in enumerate(EDGES):
                        (left if keep_c and i in sites else right).append(-k[e])
                        (left if keep_c and j in sites else right).append(k[e])
                    for m,amp in enumerate(state[ix]):
                        loc = keep_m and m//4 in sites
                        row=tuple(left)+(m if loc else -1,)
                        col=tuple(right)+(branch,-1 if loc else m)
                        entries.append((rows.setdefault(row,len(rows)),cols.setdefault(col,len(cols)),
                                        amp*(2.**(-(len(active)+1)/2))))
        matrix=np.zeros((len(rows),len(cols)),complex)
        for r,c,v in entries:
            matrix[r,c]+=v
        return entropy(np.linalg.eigvalsh(matrix@matrix.conj().T))
    return np.array([trace(True,True),trace(False,True),trace(True,False)])


def main():
    tests=[]
    assert len(EDGES)==13 and np.linalg.matrix_rank(SITES-SITES[0])==3
    with threadpool_limits(limits=1):
        for amp in (0.,.5,1.):
            state=None
            cutoffs={0.:[1],.5:[1,2,3,4],1.:[1,2,3,4,5]}
            for cut in cutoffs[amp]:
                result,state=run(cut,amp,state,crosscheck=cut==1 and amp==1)
                tests.append(result)
                print(amp,cut,result["energy"],result["shell_probability"],
                      [r["excess"] for r in result["planes"]],flush=True)
                output=dict(inertia=INERTIA,mass=MASS,coupling=G,sites=SITES.tolist(),edges=EDGES,
                            runs=tests)
                (ROOT/"results.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
