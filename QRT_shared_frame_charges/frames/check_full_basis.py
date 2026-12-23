"""Check the d=3 one-spin calculation in the unreduced angular basis."""
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh, expm_multiply
from threadpoolctl import threadpool_limits
from station import CONFIGS, TAU, bundles


def entropy(matrix):
    p = np.linalg.svd(matrix, compute_uv=False)**2
    p = p[p > 1e-28]
    return float(-p@np.log(p))


def measurements(v, phases, c):
    # The measured site is first in the orbital order, so no sign change occurs.
    coeff = np.zeros((3,4,27,64),complex)
    bits = np.array(CONFIGS)
    for p, a in zip(phases,v.reshape(81,70)):
        coeff[p[0],bits%4,np.ravel_multi_index(tuple(p[1:]),(3,)*3),bits//4] = a
    p = (np.abs(v.reshape(81,70))**2).sum(axis=1)
    return np.array([np.sqrt(p@((1+.25*c[:,0])**2)), entropy(coeff.reshape(12,-1)),
                     entropy(coeff.transpose(1,0,2,3).reshape(4,-1)),
                     entropy(coeff.reshape(3,-1))])


def run():
    d = 3
    phases = np.array(list(product(range(3),repeat=4)))
    c = np.cos(2*np.pi*(np.roll(phases,-1,axis=1)-phases)/3)
    h = bundles()
    b = [sp.kron(sp.diags(1+.25*c[:,j]),op,format="csr") for j,op in enumerate(h)]
    tm = TAU*(sp.eye(3)-np.ones((3,3))/3)
    kin = [sp.kron(sp.eye(d**j),sp.kron(tm,sp.eye(d**(3-j)*70)),format="csr") for j in range(4)]
    ham = sum(b) + sum(kin)
    hsite = [k+(b[j]+b[(j-1)%4])/2 for j,k in enumerate(kin)]
    e,u = eigsh(ham,k=2,which="SA",tol=1e-12,
                v0=np.random.default_rng(381).normal(size=ham.shape[0]))
    idx = np.argsort(e)
    psi = u[:,idx[0]]
    cached = json.loads(Path(__file__).with_name("station_d3_g0.25.json").read_text())
    result = {}
    for src, hf in (("lapse0",hsite[0]),("lapse_alt",hsite[0]-hsite[1]+hsite[2]-hsite[3])):
        y = ham@hf - hf@ham
        p = cached["probes"][src]
        exact = np.array([p["gain_rms"][0], *[p["modular"]["0"][k] for k in ("full","matter","frames")]])
        rows = []
        for step in (1e-3,1e-4):
            a = measurements(expm_multiply(step*y,psi),phases,c)
            z = measurements(expm_multiply(-step*y,psi),phases,c)
            slope = (a-z)/(2*step)
            rows.append(dict(step=step,slopes=slope.tolist(),
                             max_error=float(np.max(np.abs(slope-exact)))))
        result[src]=rows
    return dict(angle_points=3,dimension=ham.shape[0],unrestricted_global_frame_energy=float(e[idx[0]]),
                unrestricted_gap=float(e[idx[1]]-e[idx[0]]),
                energy_error_vs_zero_sector=float(e[idx[0]]-cached["energy"]),
                slope_order=["gain01","full","matter","frames"],derivatives=result)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        data = run()
    Path(__file__).with_name("full_basis_check.json").write_text(
        json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(data)
