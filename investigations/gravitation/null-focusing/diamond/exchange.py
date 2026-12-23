"""Independent many-body real-time validation of the transverse receiver and its recoil."""
from itertools import combinations
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply


def single_hop(origin, destination, basis, labels):
    op = np.zeros((len(basis), len(basis)))
    for col, occupied in enumerate(basis):
        if origin not in occupied or destination in occupied:
            continue
        interior = sum(min(origin,destination) < p < max(origin,destination) for p in occupied)
        out = tuple(sorted(set(occupied)-{origin} | {destination}))
        op[labels[out], col] = (-1)**interior
    return op


def run():
    length = 8
    basis = list(combinations(range(length), length//2))
    labels = {b:i for i,b in enumerate(basis)}
    bonds = []
    h1 = np.zeros((length,length))
    for x in range(length):
        y = (x+1) % length
        sign = 1 if y == 0 else -1
        hop = single_hop(x,y,basis,labels)
        bonds.append(sign*(hop+hop.T))
        h1[x,y] = h1[y,x] = sign
    h0 = sum(bonds)
    local = [(bonds[x-1]+bonds[x])/2 for x in range(length)]
    _, vectors = eigh(h0)
    vacuum = vectors[:,0]
    x = 3
    b = local[x]
    rate = 1j*(h0@b-b@h0)
    gen = b@h0-h0@b
    excited = expm(.4*gen)@vacuum
    clock = 2e-4
    lam = 3
    b0 = vacuum@b@vacuum
    rows = []
    for g in [.1,.2]:
        bare = 1-g*b0
        h = (kron(h0,eye(length))+kron(eye(len(vacuum)),h1+lam*bare*np.eye(length))).tocsr()
        for y, by in enumerate(local):
            occ = np.zeros((length,length))
            occ[y,y] = 1
            h += lam*g*kron(csr_matrix(by),csr_matrix(occ))
        def greater_slope(state):
            initial = np.outer(state,np.eye(length)[x]).ravel()
            def correlator(t):
                whole = expm_multiply(-1j*t*h, initial).reshape(-1,length)
                base = expm_multiply(-1j*t*csr_matrix(h0), state)
                return np.vdot(base, whole[:,x])
            return float((1j*(correlator(clock)-correlator(-clock))/(2*clock)).real)
        initial = np.outer(vacuum,np.eye(length)[x]).ravel()
        def energy_rate(t):
            evolved = expm_multiply(-1j*t*h,initial).reshape(-1,length)
            return np.vdot(evolved,rate@evolved).real
        recoil = (energy_rate(clock)-energy_rate(-clock))/(2*clock)
        expected_recoil = (1j*lam*g*np.vdot(vacuum,(b@rate-rate@b)@vacuum)).real
        rows.append(dict(g=g, bare_transverse_hopping=float(bare), flat_measured_frequency=greater_slope(vacuum),
                         excited_measured_frequency=greater_slope(excited),
                         measured_shift=greater_slope(excited)-greater_slope(vacuum),
                         source_prediction=float(lam*g*(excited@b@excited-b0)),
                         measured_recoil=float(recoil), predicted_recoil=float(expected_recoil)))
    return dict(length=length, longitudinal_particles=length//2, transverse_laplacian_ev=lam,
                base_dim=len(vacuum), one_transverse_particle_dim=len(vacuum)*length,
                source_rotation=.4, central_time_step=clock, rows=rows)


if __name__=='__main__':
    output = run()
    Path(__file__).with_name('exchange.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
