"""Composition of a free transmission channel and the six responsivities of its filled sea."""
from pathlib import Path
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.linalg import expm


ROOT = Path(__file__).resolve().parent
I = np.eye(3)
AXES = np.array([*I, (I[0]+I[1])/np.sqrt(2), (I[0]+I[2])/np.sqrt(2), (I[1]+I[2])/np.sqrt(2)])
RAYS = np.array([*AXES, (I[0]-I[2])/np.sqrt(2)])
SIGMA = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
ALPHA = np.array([np.kron(SIGMA[0], s) for s in SIGMA])
BETA = np.kron(SIGMA[2], np.eye(2))
TETRA = np.array([[1,1,1], [1,-1,-1], [-1,1,-1], [-1,-1,1.]])


def shell_response(mass, omega):
    """Local kinetic drive, per unit pair-shell measure and Fourier amplitude (hbar=c=1)."""
    energy = omega/2
    radius = np.sqrt(energy**2-mass**2)
    z, weights = leggauss(8)
    stresses = np.zeros((6,3,3))
    for cosine, weight in zip(z, weights):
        for phi in np.arange(16)*2*np.pi/16:
            direction = np.array([np.sqrt(1-cosine*cosine)*np.cos(phi),
                                  np.sqrt(1-cosine*cosine)*np.sin(phi),cosine])
            momentum = radius*direction
            h = np.tensordot(momentum,ALPHA,axes=1)+mass*BETA
            p_minus = (np.eye(4)-h/energy)/2
            p_plus = np.eye(4)-p_minus
            for i, axis in enumerate(AXES):
                pump = (momentum@axis)*np.tensordot(axis,ALPHA,axes=1)
                current = np.array([np.trace(p_minus@operator@p_plus@pump).real for operator in ALPHA])
                stresses[i] += weight*(np.outer(momentum,current)+np.outer(current,momentum))/64
    normal = 4*energy**2
    a = 8*radius**2*(5*energy**2-2*radius**2)/(15*normal)
    b = -8*radius**4/(15*normal)
    closed = np.array([a*np.outer(axis,axis)+b*I for axis in AXES])
    np.testing.assert_allclose(stresses,closed,rtol=2e-13,atol=2e-14)
    response = np.array([np.r_[np.diag(t),np.sqrt(2)*t[0,1],np.sqrt(2)*t[0,2],np.sqrt(2)*t[1,2]] for t in stresses])
    pure = stresses[4]-(stresses[0]+stresses[2])/2
    angular = [float(2*np.pi*(n@pure@n)/omega**2) for n in RAYS]
    return dict(mass=mass,omega=omega,stress=stresses.tolist(),
                angular_modular=[(2*np.pi*np.einsum("ai,ij,aj->a",RAYS,t,RAYS)/omega**2).tolist() for t in stresses],
                scalar_anisotropic_coefficients=dict(A=float(a),B=float(b)),
                singular_values=np.linalg.svd(response,compute_uv=False).tolist(),
                pure_shear=pure.tolist(),pure_shear_modular=angular,
                minimum_worst_tilted_error_for_any_common_conformal_area=abs(angular[4]-angular[6])/2)


def four_annihilators():
    ann=[]
    for j in range(4):
        c=np.zeros((16,16),complex)
        for mask in range(16):
            if mask & (1<<j):
                c[mask^(1<<j),mask]=(-1)**((mask%2**j).bit_count())
        ann.append(c)
    return ann


def fock_test():
    """State and unequal-time CAR measured separately on four spinor orbitals."""
    ann=four_annihilators()
    def lift(mat):
        return sum(mat[i,j]*ann[i].T.conj()@ann[j] for i in range(4) for j in range(4))
    def correlations(vector, evolved):
        greater=np.array([[vector.conj()@(op@cj.T.conj())@vector for cj in ann] for op in evolved])
        lesser=np.array([[vector.conj()@(cj.T.conj()@op)@vector for cj in ann] for op in evolved])
        return greater,lesser
    k=np.array([.53,.31,-.26])
    spacing=.12
    phases=spacing*TETRA@k
    momentum=TETRA.T@np.sin(phases)/(4*spacing)
    wilson_mass=1+np.sum(1-np.cos(phases))/(8*spacing)
    h=np.tensordot(momentum,ALPHA,axes=1)+wilson_mass*BETA
    hf=lift(h)
    _,vecs=np.linalg.eigh(hf)
    vacuum=vecs[:,0]
    source=(momentum@AXES[4])*np.tensordot(AXES[4],ALPHA,axes=1)
    loaded=expm(-.42j*lift(source))@vacuum
    t1=.47
    t2=.71
    evol=expm(-1j*(t1+t2)*hf)
    evolved=[evol.T.conj()@c@evol for c in ann]
    g0,l0=correlations(vacuum,evolved)
    g1,l1=correlations(loaded,evolved)
    serial=expm(-1j*t2*h)@expm(-1j*t1*h)
    assert np.linalg.norm(l1-l0)>0.01
    np.testing.assert_allclose(g1+l1,serial,atol=5e-14)
    return dict(max_serial_car_error=float(np.max(abs(g1+l1-serial))),
                max_retarded_difference=float(np.max(abs((g1+l1)-(g0+l0)))),
                max_lesser_difference=float(np.max(abs(l1-l0))))


def interaction_test(interaction):
    """Measure the first retarded spectral moment and the bond density independently."""
    ann=four_annihilators()
    occ=[c.conj().T@c for c in ann]
    bonds=[ann[i].conj().T@ann[i+1] for i in range(3)]
    bond_ops=[b+b.conj().T for b in bonds]
    h=-sum(bond_ops)
    for i in range(3):
        h+=interaction*(occ[i]-.5*np.eye(16))@(occ[i+1]-.5*np.eye(16))
    half=[i for i in range(16) if i.bit_count()==2]
    energies,eigvec=np.linalg.eigh(h[np.ix_(half,half)])
    assert energies[1]-energies[0]>0.1
    vacuum=np.zeros(16,complex)
    vacuum[half]=eigvec[:,0]
    source=bond_ops[1]
    tangent=source@vacuum-vacuum*np.vdot(vacuum,source@vacuum)
    def response(operator):
        return np.vdot(tangent,operator@vacuum)+np.vdot(vacuum,operator@tangent)
    occupation=[response(n).real for n in occ]
    coherence=[response(b).real for b in bonds]
    retarded=[]
    for i in range(3):
        comm=ann[i]@h-h@ann[i]
        cdag=ann[i+1].T.conj()
        retarded.append(response(comm@cdag+cdag@comm).real)
    np.testing.assert_allclose(occupation,np.zeros(4),atol=5e-15)
    np.testing.assert_allclose(retarded,-interaction*np.array(coherence),atol=5e-15)
    assert abs(coherence[1])>.25
    return dict(interaction=interaction,occupation_slopes=occupation,bond_coherence_slopes=coherence,
                independently_measured_retarded_moment_slopes=retarded)


def main():
    massive=[shell_response(1.,w) for w in (2.5,3.,4.)]
    for case in massive:
        assert case["singular_values"][-1]>0.02
        assert case["minimum_worst_tilted_error_for_any_common_conformal_area"]>0.01
    massless=shell_response(0.,3.)
    assert massless["singular_values"][-2]>0.1 and massless["singular_values"][-1]<1e-13
    v=.6
    gamma=1/np.sqrt(1-v*v)
    radius=.35
    wavenumber=gamma*v*massless["omega"]
    weight=quad(lambda r: 4*np.pi*r*r*(radius**2-r*r)/(2*radius)*np.sinc(wavenumber*r/np.pi),0,radius)[0]
    delta_k=2*np.pi*weight*gamma**2*v**2*massless["pure_shear"][0][2]
    archive=dict(units="normalized pair shell, hbar=c=1",axes=AXES.tolist(),rays=RAYS.tolist(),
                 massive=massive,massless=massless,finite_fock=fock_test(),
                 bond_interaction=[interaction_test(v) for v in (0.,.8)],
                 massless_boosted_ball=dict(speed=v,radius=radius,omega=massless["omega"],
                                            modular_plus=delta_k,modular_minus=-delta_k,
                                            fixed_price_curvature_response=0.))
    (ROOT/"dirac.json").write_text(json.dumps(archive,indent=2)+"\n",encoding="utf-8")
    for case in massive:
        print(case["omega"],case["singular_values"][-1],case["pure_shear_modular"][4])
    print(archive["finite_fock"],archive["massless_boosted_ball"])


if __name__=="__main__":
    main()
