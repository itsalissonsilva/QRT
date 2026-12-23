"""Finite standardness audit, two-sided invariance and a controlled domain benchmark."""
import numpy as np
from scipy.linalg import expm
from common import *

def finite_tests():
    basis=[kron(b,I2/np.sqrt(2)) for b in hermitian_basis(2)]
    proj=projector(basis)
    rp=kron(np.diag([.7,.3]),np.diag([.6,.4]))
    h=.4*kron(Z,I2)+.3*kron(I2,Z)+.6*kron(X,X)
    rc=expm(-h);rc/=np.trace(rc)
    rows=[]
    for name,rho in [('product',rp),('correlated',rc)]:
        logr=logm_pos(rho);root=matrix_function(rho,np.sqrt)
        cyclic_rank=np.linalg.matrix_rank(np.column_stack([vec(a@root) for a in basis]),tol=1e-10)
        for t in (-1.,-.2,.2,1.):
            u=expm(1j*t*logr)
            images=np.column_stack([vec(u@a@u.conj().T) for a in basis])
            rows.append(dict(state=name,t=t,subspace_leakage=float(np.linalg.norm((np.eye(16)-proj)@images,2)),
                             common_GNS_cyclic_rank=int(cyclic_rank),ambient_GNS_dimension=16))
    return rows

def packet_test(n,box,width,shift=.35):
    # HSMI kinematics control only: prescribed rapidity, measure and translation.
    theta=np.linspace(-box,box,n,endpoint=False);step=2*box/n
    k=2*np.pi*np.fft.fftfreq(n,d=step)
    deriv=lambda v:np.fft.ifft(1j*k*np.fft.fft(v))
    boost=lambda v:1j*deriv(v)
    translate=lambda v,a:np.fft.ifft(np.exp(1j*k*a)*np.fft.fft(v))
    psi=np.exp(-theta**2/(2*width**2));psi=psi/np.linalg.norm(psi)
    q=np.exp(theta)/2
    lie=boost(q*psi)-q*boost(psi)-1j*q*psi
    # exp(-i shift B) translates theta by +shift.
    cov=translate(q*translate(psi,-shift),shift)-np.exp(shift)*q*psi
    # A bounded periodic regulator cannot meet the relation in global operator norm.
    eye=np.eye(n);b=np.column_stack([boost(eye[:,i]) for i in range(n)])
    qm=np.diag(q);global_res=np.linalg.norm(b@qm-qm@b-1j*qm,2)/np.linalg.norm(qm,2)
    return dict(n=n,box=box,width=width,packet_lie_relative=float(np.linalg.norm(lie)/np.linalg.norm(q*psi)),
       packet_covariance_relative=float(np.linalg.norm(cov)/np.linalg.norm(q*psi)),
       global_lie_relative=float(global_res),minimum_translation_eigenvalue=float(q.min()),
       maximum_translation_eigenvalue=float(q.max()))

def run():
    # New regulator/domain audit; inherited WP4 cross-relation data are not rerun.
    packets=[packet_test(n,8.,w) for w in (.6,1.2) for n in (48,96,192)]
    boundary=[packet_test(128,b,1.2) for b in (3.,5.,8.)]
    return dict(finite_modular=finite_tests(),prescribed_continuum_control=packets,
      boundary_regulator_control=boundary,
      selection_to_HSMI='Not obtained. These packets belong to a supplied affine representation, not to the selected finite algebras.')

if __name__=='__main__':save('modular_selection',run())
