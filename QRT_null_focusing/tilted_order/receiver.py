"""Unequal-time Gaussian receiver for the polar spinor model in ../order."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag, schur, solve_triangular
from threadpoolctl import threadpool_limits

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "order"))
from collective import GAMMA, matrices, spectral


def microscopic_modes(n, pin):
    axis = 2*np.pi*np.fft.fftfreq(n)
    k = np.stack(np.meshgrid(axis,axis,axis,indexing="ij"),axis=-1).reshape(-1,3)
    a,b = matrices(k,0.,True,pin)
    root,invroot = spectral(b,.5),spectral(b,-.5)
    eig,vectors = np.linalg.eigh(root@a@root)
    freq = np.sqrt(eig)
    positions = root@vectors / np.sqrt(freq[:,None,:])
    momenta = -1j*(invroot@vectors)*np.sqrt(freq[:,None,:])
    # A smooth phase tied to the density quadrature makes a localized phonon
    # preparation reproducible through eigensolver sign changes.
    signs = np.where(positions[:,2,0] < 0,-1,1)
    positions[:,:,0] *= signs[:,None]
    momenta[:,:,0] *= signs[:,None]
    return k,freq,np.concatenate((positions,momenta),axis=1)/np.sqrt(2*n**3)


def canonical_metric(V,omega):
    # Real Darboux normalization. Signed pairs are fixed before whitening V.
    pairs,O = schur(omega,output="real")
    s = pairs[np.arange(0,len(V),2),np.arange(1,len(V),2)]
    normalize = np.repeat(abs(s)**-.5,2)
    normalize[1::2] *= np.sign(s)
    T = normalize[:,None]*O.T
    J = block_diag(*([np.array([[0.,1.],[-1.,0.]])]*(len(s))))
    err = np.max(np.abs(T@omega@T.T-J))
    C = T@V@T.T
    L = np.linalg.cholesky(C)
    U = solve_triangular(L,T,lower=True)
    left = solve_triangular(L,J,lower=True)
    form = solve_triangular(L,left.T,lower=True).T
    d,vec = np.linalg.eigh(1j*form)
    vals = np.abs(d)
    if np.max(vals) >= 2:
        raise ArithmeticError("Encountered a pure or unphysical receiver mode")
    weights = 2*np.arctanh(vals/2)/vals
    G = (U.T @ ((vec*weights)@vec.conj().T).real @ U)
    thermal = 1/vals
    return G,T,J,dict(darboux_error=err,commutator_min_pair=min(abs(s)),
                  commutator_max_pair=max(abs(s)),min_symplectic_eigenvalue=min(thermal),
                  max_symplectic_eigenvalue=max(thermal),largest_modular_frequency=max(2*np.arctanh(vals/2)),
                  pure_eigenvalue_clips=0)


def gauss_entropy(V,T,J):
    L = np.linalg.cholesky(T@V@T.T)
    nus = np.linalg.eigvalsh(1j*L.T@J@L)[len(V)//2:]
    occ = nus-.5
    return np.sum((1+occ)*np.log1p(occ)-occ*np.log(occ))


def receiver(n, modes, rad, v, tilt_z, momentum_index=1):
    k,om,B = modes
    eye = np.eye(3)
    e = np.array([1.,0.,tilt_z])/np.sqrt(2)
    sites = np.array(np.meshgrid(*([np.arange(-4,5)]*3),indexing="ij")).reshape(3,-1).T
    proper = sites @ np.diag([1.,1.,1/np.sqrt(1+GAMMA)])
    along = proper@e
    mask = np.sum(proper**2,axis=1)-(v*along)**2 < rad**2
    selected, time = sites[mask],v*along[mask]
    phase = np.exp(1j*(selected@k.T)[:,:,None]-1j*time[:,None,None]*om[None,:,:])
    M = np.einsum("aks,kjs->ajks",phase,B,optimize=True).reshape(len(selected)*6,-1)
    W = M@M.conj().T
    V,omega = W.real,2*W.imag
    G,T,J,diag = canonical_metric(V,omega)
    S0 = gauss_entropy(V,T,J)
    rest_site = np.block([[np.zeros((3,3)),eye],[-eye,np.zeros((3,3))]])
    rest_J = np.kron(np.eye(len(selected)),rest_site)
    diag["raw_unequal_time_commutator_change"] = np.max(abs(omega-rest_J))
    def charge(f):
        return float(np.vdot(f,G@f).real)
    plane = []
    for sign in (1,-1):
        idx = np.argmin(np.sum((k-2*np.pi*momentum_index/n*np.array([1.,0.,sign]))**2,axis=1))
        opp = np.argmin(np.sum((k+k[idx])**2,axis=1))
        energy = om[idx,0]
        incoming = charge(M[:,3*idx])/energy
        reversed_charge = charge(M[:,3*opp])/energy
        cov = np.outer(M[:,3*idx],M[:,3*idx].conj())
        check = .5*np.sum(G*(2*cov.real))
        paired = cov.real + np.outer(M[:,3*opp],M[:,3*opp].conj()).real
        # Exact thermal covariance with a positive occupation eps/2 in each direction.
        derivatives = [(gauss_entropy(V+eps*paired,T,J)-S0)/eps for eps in (1e-3,5e-4)]
        entropy_slope = 2*derivatives[1]-derivatives[0]
        plane.append(dict(sign=sign,energy=energy,k=k[idx].tolist(),
                K_per_incident_energy=incoming,reversed_per_energy=reversed_charge,
                standing_per_unit_material_energy_density=n**3*(incoming+reversed_charge)/2,
                thermal_entropy_derivative_per_energy=entropy_slope/energy,
                first_law_error_per_energy=abs(entropy_slope/energy-(incoming+reversed_charge)/2),
                covariance_contraction_error=abs(check-charge(M[:,3*idx]))))
    # One positive-frequency wavepacket. A translation is only a phase at fixed occupations.
    center_k = 2*np.pi/n*np.array([1.,0.,1.])
    band = np.exp(-np.sum((k-center_k)**2,axis=1)/(4*.34**2))
    band[0] = 0 # exclude the regulator's uniform mode explicitly
    band /= np.linalg.norm(band)
    energy = np.sum(band**2*om[:,0])
    localized = []
    for offset in (0,1,3):
        alpha = band*np.exp(-1j*k[:,1]*offset)
        f = M[:,::3]@alpha
        # Phase averaging the two quadrature-displaced Gaussian reads recovers
        # the exact one-particle modular energy.
        m0,mp = 2*f.real,2*f.imag
        two = (.5*m0@G@m0+.5*mp@G@mp)/2
        localized.append(dict(y_offset=offset,energy=energy,K_per_incident_energy=charge(f)/energy,
              displaced_phase_average_error=abs(two-charge(f))))
    ratio = plane[0]["standing_per_unit_material_energy_density"]/plane[1]["standing_per_unit_material_energy_density"]
    direction = np.array([1.,0.,np.sqrt(1+GAMMA)])/np.sqrt(2+GAMMA)
    mirror = direction*np.array([1.,1.,-1.])
    ideal_ratio = (1+v*v*(e@direction)**2)/(1+v*v*(e@mirror)**2)
    return dict(n=n,radius=rad,v=v,tilt_z=tilt_z,sites=selected.tolist(),n_sites=len(selected),
           max_site_time=max(abs(time)),diagnostics=diag,plane_occupations=plane,
           standing_shear_ratio=ratio,continuum_single_cone_ideal_ratio=ideal_ratio,
           localized_occupations=localized)


def main():
    results = []
    for n, rad, pin, index, cases in [
        (12,1.45,.001,1,[(0,1),(.12,1),(.24,1),(-.24,1),(.24,-1)]),
        (16,1.45,.001,1,[(0,1),(.12,1),(.24,1),(-.24,1),(.24,-1)]),
        (16,1.75,.001,1,[(0,1),(.24,1)]),
        (16,1.45,.0001,1,[(0,1),(.24,1)]),
        (24,1.45,.001,2,[(0,1),(.24,1)]),
    ]:
        modes = microscopic_modes(n,pin)
        for v,ax in cases:
            row=receiver(n,modes,rad,v,ax,index)
            row["pin"]=pin
            results.append(row)
    for row in results:
        diag=row["diagnostics"]
        assert diag["darboux_error"] < 2e-12 and diag["min_symplectic_eigenvalue"]>.5
        assert all(r["covariance_contraction_error"]<1e-11 for r in row["plane_occupations"])
        assert all(r["first_law_error_per_energy"]<1e-6 for r in row["plane_occupations"])
        assert all(r["displaced_phase_average_error"]<1e-11 for r in row["localized_occupations"])
        if not row["v"]:
            assert abs(row["standing_shear_ratio"]-1)<1e-10
    for group in (results[:5],results[5:10]):
        plus,negative,mirror=group[2:]
        assert abs(plus["standing_shear_ratio"]-negative["standing_shear_ratio"])<1e-9
        assert abs(plus["standing_shear_ratio"]*mirror["standing_shear_ratio"]-1)<1e-9
    Path(__file__).with_name("results.json").write_text(json.dumps(results,indent=2)+"\n")
    for row in results:
        print(row["n"],row["radius"],row["pin"],row["v"],row["tilt_z"],row["n_sites"],
              round(row["standing_shear_ratio"],8),[round(r["K_per_incident_energy"],5) for r in row["localized_occupations"]])


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
