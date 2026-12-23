"""Nested, finitely sampled null-cut receivers on a fully 3D Wilson BCC vacuum."""
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"stress"))
from wilson_stress import band

pauli = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
GAMMA = np.array([np.kron(pauli[0],a) for a in pauli]+[np.kron(pauli[2],np.eye(2))])
# H = -alpha.p near k=0. The flux through z=t projects onto velocity -z.
_, SPIN = eigh(GAMMA[2])
SPIN = SPIN[:,-2:]
IMPACTS = [(0,0),(2,0),(0,2)]


def sqrt_inverse(a):
    values, vectors = eigh(a)
    if values[0] < 1e-9:
        raise ArithmeticError("receiver Gram has a numerically dependent direction")
    return (vectors/np.sqrt(values)) @ vectors.conj().T, float(values[0])


def regional(gram, occupied, derivatives, take):
    idx = np.ix_(take,take)
    whitening, smallest = sqrt_inverse(gram[idx])
    probs, modes = eigh(whitening @ occupied[idx] @ whitening)
    assert probs[0]>0 and probs[-1]<1
    log_odds = np.log1p(-probs)-np.log(probs)
    frame = whitening @ modes
    slopes = [float(-np.dot(log_odds, np.diag(frame.conj().T@der[idx]@frame).real)) for der in derivatives]
    entropy = -np.sum(xlogy(probs,probs)+xlogy(1-probs,1-probs))
    return dict(completion_slopes=slopes,matter_entropy=float(entropy),minimum_gram=smallest,
                covariance_range=[float(probs[0]),float(probs[-1])])


def experiment(length, steps=5, dense_check=False):
    k, energies, normals = band(length)
    restrict = k[np.abs(k)<np.pi/2]
    z,y,x = np.meshgrid(k,restrict,restrict,indexing="ij")
    momenta = np.stack([x.ravel(),y.ravel(),z.ravel()],axis=1)
    en = energies.ravel()
    count = len(en)
    unit_h = np.tensordot(normals.reshape(count,4),GAMMA,axes=1)
    ident = np.eye(4)
    plus_spin = ((ident+unit_h)/2)@SPIN
    minus_spin = ((ident-unit_h)/2)@SPIN
    source = np.array([0,2,-2])
    # Set the Fourier origin at the matter source.
    labels = [(i,2*j) for i in range(len(IMPACTS)) for j in range(steps)]
    wplus, wminus = [], []
    for i,t in labels:
        center = np.array([*IMPACTS[i],t])
        phase = -(momenta @ (center-source))
        wplus.append(plus_spin*np.exp(1j*(phase+en*t))[:,None,None]/np.sqrt(count))
        wminus.append(minus_spin*np.exp(1j*(phase-en*t))[:,None,None]/np.sqrt(count))
    pos = np.concatenate(wplus,axis=2)
    neg = np.concatenate(wminus,axis=2)
    modes = pos.shape[-1]
    flatp, flatm = pos.reshape(-1,modes), neg.reshape(-1,modes)
    occupied = flatm.conj().T @ flatm
    gram = occupied + flatp.conj().T @ flatp

    # Each source is a preassigned native bilinear and has finite support.
    # Low-rank local matrices at the origin keep the Kubo integral tractable.
    pos = pos.reshape(count,-1)/np.sqrt(count)
    neg = neg.reshape(count,-1)/np.sqrt(count)
    nodes, weights = leggauss(9)
    total_energy = np.zeros((modes,modes),complex)
    total_mass = np.zeros_like(total_energy)
    edges = [0,1]
    while edges[-1]*en.min() < 21:
        edges.append(2*edges[-1])
    for a,b in zip(edges,edges[1:]):
        for node,w in zip(nodes,weights):
            tau = (a+b+node*(b-a))/2
            decay = np.exp(-tau*en)
            rows = np.array([decay,en*decay])
            p0,p1 = (rows@pos).reshape(2,4,modes)
            m0,m1 = (rows@neg).reshape(2,4,modes)
            total_energy += w*(b-a)/4*(p1.conj().T@m0-p0.conj().T@m1)
            total_mass += w*(b-a)/2*(p0.conj().T@GAMMA[3]@m0)
    derivs = [a+a.conj().T for a in (total_energy,total_mass)]
    regions = []
    for cut in range(steps-1):
        for pencils in ((0,), (1,), (2,), (0,1), (0,1,2)):
            take = [2*j+s for j,(i,t) in enumerate(labels) if i in pencils and t>=2*cut for s in range(2)]
            regions.append(dict(start=2*cut,transverse_labels=pencils,
                                **regional(gram,occupied,derivs,take)))
    # Check completion slopes by an independent pair of biased ground states.
    centered = []
    if dense_check:
        size = 4*count
        h = np.zeros((size,size),complex)
        for i in range(count):
            h[4*i:4*i+4,4*i:4*i+4] = en[i]*unit_h[i]
        site = np.tile(np.eye(4),(count,1))/np.sqrt(count)
        hsite = h@site
        local_energy = (hsite@site.T+site@hsite.conj().T)/2
        local_mass = site@GAMMA[3]@site.T
        all_w = flatp+flatm
        keep = list(range(modes))
        targets = regions[4]["completion_slopes"]
        for source_i,src in enumerate((local_energy,local_mass)):
            results = []
            for bias in (-.001,.001):
                ev,vec = eigh(h-bias*src, subset_by_index=[0,size//2-1])
                assert ev[-1]<0
                overlaps = vec.conj().T@all_w
                c = overlaps.conj().T@overlaps
                results.append(-regional(gram,c,[],keep)["matter_entropy"])
            measured = (results[1]-results[0])/.002
            assert abs(measured-targets[source_i])<1e-6
            centered.append(dict(finite_difference=measured,kubo=targets[source_i]))
    return dict(cubic_side=length,bcc_sites=count,source_position=source.tolist(),last_cut=2*(steps-1),
                detector_impacts=IMPACTS,regions=regions,dense_centered_difference=centered)


def main():
    rows = [experiment(8,steps=3,dense_check=True)]
    for n in (16,24,32):
        rows.append(experiment(n))
        print(n, rows[-1]["regions"][4]["completion_slopes"],flush=True)
    record = dict(sources=["point native energy","point Wilson mass"],results=rows)
    (HERE/"null_tails.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
