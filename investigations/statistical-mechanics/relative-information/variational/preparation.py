"""Select the balanced qutrit reference by charge, exchange symmetry and total spin."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.special import entr


HERE = Path(__file__).resolve().parent


def calculate():
    # Space is M (singlet vacuum + spin doublet), inside ancilla, outside qutrit.
    eye2, eye3, eye = np.eye(2), np.eye(3), np.eye(18)
    def product(a,b,c):
        return np.kron(np.kron(a,b),c)
    def label(m,a,y):
        return 6*m+3*a+y
    n = np.diag([0.,1.,1.])
    hm, hy = product(n,eye2,eye3), product(eye3,eye2,n)
    charge = hm+hy
    swap = np.zeros_like(eye)
    for m,a,y in np.ndindex(3,2,3):
        swap[label(y,a,m),label(m,a,y)] = 1
    total_spin_sq = np.zeros((18,18),complex)
    pauli = (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]))
    for axis in pauli:
        spin = axis/2
        doublet = np.zeros((3,3),complex)
        doublet[1:,1:] = spin
        total = product(doublet,eye2,eye3)+product(eye3,spin,eye3)+product(eye3,eye2,doublet)
        total_spin_sq += total @ total
    parent = 3*(charge-eye)@(charge-eye)+(eye-swap)/2+total_spin_sq
    energy, states = np.linalg.eigh(parent)
    state = states[:,0]
    residuals = [np.linalg.norm((charge-eye)@state),np.linalg.norm((swap-eye)@state),
                 np.linalg.norm(total_spin_sq@state)]
    np.testing.assert_allclose(residuals,0,atol=1e-12)
    assert energy[1]-energy[0]>.99
    # Real orthogonal rotation between the two locations, conserving H0=Q.
    rotation = np.zeros_like(eye)
    for spin in [1,2]:
        for a in [0,1]:
            left, right = label(spin,a,0),label(0,a,spin)
            rotation[left,right],rotation[right,left] = -1,1
    assert np.max(abs(charge@rotation-rotation@charge))<1e-14
    def marginal(x):
        v=x.reshape(3,2,3)
        return np.linalg.eigvalsh(np.einsum("iay,jay->ij",v,v.conj())),np.linalg.eigvalsh(
            np.einsum("mai,maj->ij",v,v.conj()))
    m0,y0=marginal(state)
    np.testing.assert_allclose([m0,y0],[[.25,.25,.5]]*2,atol=1e-13)
    step=.00001
    def entropies(t):
        return np.array([entr(p).sum() for p in marginal(expm(t*rotation)@state)])
    slopes=(entropies(step)-entropies(-step))/(2*step)
    np.testing.assert_allclose(slopes,[-np.log(2),np.log(2)],atol=5e-9)
    return dict(reference_energy=float(energy[0]),preparation_gap=float(energy[1]-energy[0]),
                simultaneous_constraint_errors=residuals,matter_eigenvalues=m0.tolist(),
                outside_eigenvalues=y0.tolist(),exchange_entropy_slopes=slopes.tolist())


if __name__=="__main__":
    data = calculate()
    (HERE/"preparation.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(data)
