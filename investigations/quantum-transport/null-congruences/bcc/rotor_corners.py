"""Evaluate all Born–Oppenheimer corners for a conserved four-active-bond rotor sector."""
import itertools
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, eigvalsh
from scipy.special import ive
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"../gravitation/null-focusing"/"optical"))
from native_kick import PORT, BETA, ALPHA, WILSON

GAIN = .25


def crystal(period):
    # This parity component is one connected 3D BCC lattice. The antiperiodic
    # x boundary removes the zero mode. No spatial directions are projected out.
    points = [p for p in itertools.product(range(period), repeat=3) if p[0]%2==p[1]%2==p[2]%2]
    idx = {p:slice(4*i,4*i+4) for i,p in enumerate(points)}
    native = np.zeros((4*len(points),4*len(points)),complex)
    active = []
    for p in points:
        for direction in PORT.astype(int):
            endpoint = np.array(p)+direction
            q = tuple(endpoint%period)
            twist = -1 if not 0 <= endpoint[0] < period else 1
            hop = (1j*np.einsum('j,jmn->mn',direction,ALPHA)-WILSON*BETA)*twist/8
            for mat in ([native,np.zeros_like(native)] if p==(0,0,0) else [native]):
                mat[idx[p],idx[q]] += hop
                mat[idx[q],idx[p]] += hop.conj().T
                mat[idx[p],idx[p]] += WILSON*BETA/8
                mat[idx[q],idx[q]] += WILSON*BETA/8
                if mat is not native:
                    active.append(mat)
    mass = np.zeros_like(native)
    mass[idx[(0,0,0)],idx[(0,0,0)]] = BETA
    return native, np.stack(active), mass


def case(period):
    native, bonds, bias = crystal(period)
    half = len(native)//2
    signs = np.array(list(itertools.product((-1,1),repeat=4)))
    def corners(strength):
        values=[]
        for sign in signs:
            h = native + GAIN*np.einsum('e,eij->ij',sign,bonds)-strength*bias
            spectrum = eigvalsh(h)
            values.append([spectrum[:half].sum(),spectrum[half]-spectrum[half-1]])
        return np.array(values)
    original = corners(0.)
    order = original[:,0].argsort()
    best, next_best = order[:2]
    advantage = original[next_best,0]-original[best,0]
    assert advantage>1e-3 and np.all(signs[best]==1) and min(original[:,1])>0
    # The Fock-space norm of the local four-component Dirac mass is 2.
    protected_strength = advantage/4
    fixed_strength = .02
    varied = corners(fixed_strength)
    assert fixed_strength < protected_strength and np.argmin(varied[:,0])==best
    hstar = native + GAIN*np.einsum('e,eij->ij',signs[best],bonds)
    _, eigvecs = eigh(hstar)
    occ = eigvecs[:,:half]
    slopes = np.array([np.trace(occ.conj().T @ bond @ occ).real for bond in bonds])
    penalty = -GAIN * (signs[best] @ slopes)
    assert penalty > 0
    # Relative-angle von Mises packets have <cos>=r and <k²>=κr/2.
    upper = []
    for inertia in (64,10000,1000000):
        kappa = np.sqrt(inertia)
        r = ive(1,2*kappa)/ive(0,2*kappa)
        energy_slack = 4*kappa*r/(4*inertia) + (1-r)*penalty
        upper.append(dict(inertia=inertia,trial_energy_slack=energy_slack,
                          max_mean_gain_offset=GAIN*min(2.,2*energy_slack/advantage)))
    return dict(period=period,sites=len(native)//4,winning_sign=signs[best].tolist(),
                native_corner_margin=advantage,protected_abs_mass_bias_below=protected_strength,
                local_mass_bias_tested=fixed_strength,biased_margin=np.diff(np.sort(varied[:,0])[:2])[0],
                bond_energy_at_winning_corner=slopes.tolist(),finite_inertia_bounds=upper,
                all_corners=[dict(sign=s.tolist(),sea_energy=a[0],half_filling_gap=a[1],
                             biased_sea_energy=b[0],biased_half_filling_gap=b[1]) for s,a,b in
                             zip(signs,original,varied)])


if __name__=="__main__":
    with threadpool_limits(1):
        rows=[case(p) for p in (4,6,8)]
    (HERE/"rotor_corners.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    for r in rows:
        print(r["period"],r["native_corner_margin"],r["protected_abs_mass_bias_below"],
              r["finite_inertia_bounds"])
