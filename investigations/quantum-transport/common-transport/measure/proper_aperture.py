"""State and receiver responses on the same continuum Dirac vacuum at fixed proper resolution."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from scipy.special import roots_legendre, xlogy
from threadpoolctl import threadpool_limits

from aperture import disk_stress
from determinant import ALPHA,BETA


HERE=Path(__file__).resolve().parent
SX=np.array([[0.,1.],[1.,0.]])
SZ=np.diag([1.,-1.])


def entropy_density(mass, aperture_length, cutoff, cells, radial_nodes=14, axial_grid=8192):
    """Physical spectral gate and n orthonormal sinc modes on the original infinite line."""
    spacing=aperture_length/cells
    q=2*np.pi*np.fft.fftfreq(axial_grid)
    q+=np.pi/axial_grid
    k=q/spacing
    indices=np.arange(cells)
    delta=indices[:,None]-indices[None,:]
    phase=np.exp(1j*np.pi*delta/axial_grid)
    nodes,weights=roots_legendre(radial_nodes)
    result=0.
    for u,w in zip(nodes,weights):
        transverse=cutoff*(u+1)/2
        gap=np.hypot(mass,transverse)
        energy=np.hypot(k,gap)
        alpha=np.fft.ifft(k/energy)[delta]*phase
        beta=np.fft.ifft(gap/energy)[delta]*phase
        density=(np.eye(2*cells)-np.kron(alpha,SX)-np.kron(beta,SZ))/2
        occupation=np.clip(eigvalsh(density),0.,1.)
        entropy=-np.sum(xlogy(occupation,occupation)+xlogy(1-occupation,1-occupation))
        # Two spin copies; the finite bank has two edges. Report per reference face.
        result+=w*cutoff/2*transverse/(2*np.pi)*entropy
    return float(result)


def bulk_pressure_residue(mass,cutoff,axial_cutoff):
    """Static-subtracted small-frequency pressure vertex on exactly the admitted bands."""
    def inner(p):
        m2=mass*mass+p*p
        return quad(lambda z:z*z/(4*(z*z+m2)**2.5),0.,axial_cutoff,epsabs=1e-13)[0]
    return -mass/np.pi**2*quad(lambda p:p*inner(p),0,cutoff,epsabs=1e-13)[0]


def orientation_check(direction,mass,cutoff,axial_cutoff):
    direction=np.asarray(direction)
    transverse=np.cross(direction,[1.,0.,0.])
    transverse/=np.linalg.norm(transverse)
    axial_matrix=np.tensordot(direction,ALPHA,axes=1)
    nodes,weights=roots_legendre(20)
    result=0.
    # Azimuthal invariance of the spin trace is also checked using reversed transverse axes.
    for u,wu in zip(nodes,weights):
        r=(u+1)*cutoff/2
        transverse_energy=np.hypot(mass,r)
        cap=np.arctan(axial_cutoff/transverse_energy)
        for v,wv in zip(nodes,weights):
            angle=(v+1)*cap/2
            k=transverse_energy*np.tan(angle)
            for sign in (-1,1):
                p=direction*k+sign*transverse*r
                h=np.tensordot(p,ALPHA,axes=1)+mass*BETA
                e,vec=np.linalg.eigh(h)
                neg,pos=vec[:,:2],vec[:,2:]
                stress=(neg.conj().T@(k*axial_matrix)@pos)@(pos.conj().T@BETA@neg)
                jac=transverse_energy/np.cos(angle)**2
                result+=wu*wv*r*(cutoff/2)*(cap/2)*jac*np.trace(stress).real/(4*e[-1]**3)
    return -np.pi*mass*result/(4*np.pi**2)


def run(cells):
    m,cutoff,length,h=1.,4.,10.,1e-4
    def read(mass_ratio,setting):
        return entropy_density(m*mass_ratio,length/setting,cutoff*setting,cells)
    base=read(1,1)
    state=(read(1+h,1)-read(1-h,1))/(2*h)
    motion=(read(1,1+h)-read(1,1-h))/(2*h)
    total=(read(1+h,1+h)-read(1-h,1-h))/(2*h)
    assert abs(total-2*base)<2e-8
    assert abs(total-state-motion)<5e-7
    axial_cutoff=np.pi*cells/length
    tau=bulk_pressure_residue(m,cutoff,axial_cutoff)
    return dict(cells=cells,axial_cutoff=axial_cutoff,vacuum_entropy_density=base,
                state_entropy_derivative=state,receiver_entropy_derivative=motion,
                total_entropy_derivative=total,raw_eta=-total/2,matched_state_eta=-state/2,
                motion_eta=-motion/2,accepted_bulk_pressure_eta=-np.pi*m*tau,
                full_axial_pressure_eta=-np.pi*m*disk_stress(m,0.,cutoff),
                finite_bank_prediction_with_measured_motion=-np.pi*m*tau-motion/2,
                change_rule_error=abs(total-state-motion))


def main():
    directions=[[0.,0.,1.],[.36,.48,.8],[0.,.8,-.6]]
    tilted=[orientation_check(n,1.,4.,np.pi*192/10) for n in directions]
    assert max(tilted)-min(tilted)<2e-13
    result=dict(mass=1.,transverse_cutoff=4.,proper_axial_length=10.,strain_step=1e-4,
                orientations=directions,co_rotated_accepted_pressure=tilted,
                rows=[run(n) for n in (24,48,96,192)])
    print(json.dumps(result,indent=2))
    (HERE/"proper_aperture.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(1):
        main()
