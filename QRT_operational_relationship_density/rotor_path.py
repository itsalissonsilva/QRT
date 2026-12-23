"""Separated endpoint mutual information on short, connected native [111] paths."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/"QRT_common_state_sector"/"code"))
from controller import PORTS, one_edge
from autonomous_rotor import COUPLING


def kron_all(parts):
    total = sparse.eye(1, format="csr")
    for op in parts:
        total = sparse.kron(total, op, format="csr")
    return total


def build_path(length, cutoff, coupling):
    ks = np.arange(-cutoff, cutoff+1)
    size = len(ks)
    ids = [sparse.eye(size, format="csr") for _ in range(length)]
    spin_dim = 4*(length+1)
    beta = np.diag([1., 1., -1., -1.])
    rest = .95*np.kron(np.eye(length+1),beta)
    h = kron_all([*ids, rest])
    cosine = sparse.diags([.5,.5], [-1,1], shape=(size,size), format="csr")
    single = one_edge(PORTS[0])
    for e in range(length):
        hop = np.zeros((spin_dim,spin_dim),dtype=complex)
        hop[4*e:4*e+8,4*e:4*e+8] = single
        before, after = ids[:e], ids[e+1:]
        h += kron_all([*ids,hop])
        h += kron_all([*before, sparse.diags(ks**2/8.), *after, np.eye(spin_dim)])
        if coupling:
            h += coupling*kron_all([*before,cosine,*after,hop])
    # All end-pair packets start in P_e=0 with a compact rest distribution.
    packet = np.zeros(size, dtype=complex)
    labels = np.arange(-1,2)
    packet[cutoff+labels] = np.array([1.,2.,1.])*np.exp(-1j*labels*np.pi/3)/np.sqrt(6)
    state = np.zeros(spin_dim, dtype=complex)
    state[0] = 1.
    for _ in range(length):
        state = np.kron(packet, state)
    return h.tocsr(), state


def entropy(blocks):
    eigenvalues=np.linalg.eigvalsh(blocks)
    assert eigenvalues.min() > -3e-12
    values=np.maximum(eigenvalues,0.)
    return float(-xlogy(values,values).sum())


def marginal_blocks(both, offset):
    keep = [0,*range(offset,offset+4)]
    other = list(range(5,9)) if offset==1 else list(range(1,5))
    reduced = np.take(np.take(both,keep,axis=-2),keep,axis=-1).copy()
    reduced[...,0,0] += sum(both[...,i,i] for i in other)
    return reduced


def measure(vector,length,cutoff):
    k = 2*cutoff+1
    psi = vector.reshape(k,-1,k,length+1,4)
    # The interior partners enforce equality of all rotor momenta in bra and ket.
    endpoints = psi[:,:,:,[0,-1],:].reshape(k,-1,k,8)
    blocks = np.zeros((k,k,9,9),dtype=complex)
    blocks[:,:,1:,1:] = np.einsum("ihja,ihjb->ijab",endpoints,endpoints.conj(),optimize=True)
    blocks[:,:,0,0] = np.sum(abs(psi[:,:,:,1:-1])**2,axis=(1,3,4))
    prob = np.trace(blocks,axis1=-2,axis2=-1).real
    assert abs(prob.sum()-1)<2e-11
    left = marginal_blocks(blocks.sum(axis=1),1)
    right = marginal_blocks(blocks.sum(axis=0),5)
    full = entropy(left)+entropy(right)-entropy(blocks)
    matter = entropy(left.sum(axis=0))+entropy(right.sum(axis=0))-entropy(blocks.sum(axis=(0,1)))
    hprob = lambda p: float(-xlogy(p,p).sum())
    ctr = hprob(prob.sum(axis=0))+hprob(prob.sum(axis=1))-hprob(prob)
    pks = abs(vector.reshape(*([k]*length),-1))**2
    outer = max(float(np.take(pks,[0,k-1],axis=i).sum()) for i in range(length))
    assert full+2e-11 >= max(matter,ctr) and ctr > -2e-11
    return dict(total_MI=full, matter_MI=matter, controller_MI=ctr,
                excess_half_MI=(full-matter)/2, maximum_cutoff_population=outer)


def run(length,cutoff,coupling):
    h, state = build_path(length,cutoff,coupling)
    trace = -1j*h.diagonal().sum()
    times = [0.,2.,4.]
    states = expm_multiply(-1j*h,state,start=0,stop=4,num=3,traceA=trace)
    rows = []
    start_energy = float(np.vdot(state,h@state).real)
    for t,v in zip(times,states):
        assert abs(np.vdot(v,h@v).real-start_energy)<2e-10
        rows.append(dict(time=t,**measure(v,length,cutoff)))
    assert abs(rows[0]["excess_half_MI"]) < 2e-12
    if coupling == 0.:
        assert max(abs(row["excess_half_MI"]) for row in rows)<2e-12
    return dict(edges=length, momentum_cutoff=cutoff, coupling=coupling, samples=rows)


def main():
    with threadpool_limits(limits=1):
        tests = [run(n,cut,g) for n in (2,3) for cut,g in ((4,COUPLING),(6,COUPLING),(4,0.))]
    for base, enlarged in ((tests[0],tests[1]),(tests[3],tests[4])):
        for x,y in zip(base["samples"],enlarged["samples"]):
            assert abs(x["excess_half_MI"]-y["excess_half_MI"]) < 1e-6
    out = dict(inertia=4, rest_mass=.95, initial_phase=float(np.pi/3),
               units="nats; material station step is one [111] link", runs=tests)
    (ROOT/"rotor_path.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for item in tests:
        print(item["edges"],item["momentum_cutoff"],item["coupling"],item["samples"][-1])


if __name__ == "__main__":
    main()
