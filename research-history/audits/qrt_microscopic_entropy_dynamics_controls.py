"""Independent checks of the QRT microscopic entropy/dynamics package. Run from any directory."""
import math
import argparse
from itertools import product
from pathlib import Path
import json
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "investigations/microscopic-models/entropy-dynamics/data/verification_results_microscopic_entropy_dynamics.json"
PREVIOUS = ROOT / "investigations/numerical-experiments/dirac-subtraction/data/bcc_dirac_subtraction_test.json"


def qubit_and_s3(suite):
    beta = 1.3
    print("Conserved thermal qubit, omega=1: isothermal, retarded",
          beta / math.cosh(beta / 2)**2, 0)
    rng = np.random.default_rng(2026)

    def hermitian():
        a = rng.standard_normal((4, 4)) + 1j*rng.standard_normal((4, 4))
        return (a + a.conj().T) / 2

    energies, u = np.linalg.eigh(hermitian())
    p = np.exp(-beta*energies)
    p /= p.sum()
    obs = []
    for _ in range(2):
        o = u.conj().T @ hermitian() @ u
        obs.append(o - np.eye(4)*np.dot(p, o.diagonal()))
    delta = energies[:, None] - energies[None, :]
    weights = np.divide(p[None, :]-p[:, None], delta, where=delta != 0, out=np.zeros_like(delta))
    chi_r = np.array([[np.sum(weights*a*b.T).real for b in obs] for a in obs])
    chi_pop = beta*np.array([[np.dot(p, a.diagonal()*b.diagonal()).real for b in obs] for a in obs])
    assert np.allclose(chi_r+chi_pop, suite["kms_bridge"]["chi_kubo_0"], atol=1e-10)
    print("S3 isolated retarded matrix\n", chi_r, "\nS3 missing population contribution\n", chi_pop)
    print("S3 cutoff statistical metric", suite["sharp_cutoff_dressed_kubo"]["F_lift_cutoff_hessian"])


def bloch(x, y, z, mass=0):
    """Four Clifford coefficients of the Wilson-Dirac Bloch matrix at unit hopping."""
    cx, cy, cz = np.cos(x), np.cos(y), np.cos(z)
    return np.stack(np.broadcast_arrays(4*np.sin(x)*cy*cz, 4*cx*np.sin(y)*cz,
                                        4*cx*cy*np.sin(z), 2*(1-cx*cy*cz)+mass), axis=-1)


def lines(length, mode, hopping, mass=0):
    """Enumerate all momenta without orbit grouping. Trace the two spin degeneracies together."""
    axis = 2*np.pi*(np.fft.fftfreq(length)+0.5/length)[:, None]
    transverse = np.pi*np.fft.fftfreq(length//2)
    q = 2*np.pi*mode/length
    gaps, weights = [], []
    for ky in transverse:
        h0 = bloch(axis, ky, transverse, mass)
        h1 = bloch(axis+q, ky, transverse, mass)
        vertex = bloch(axis+q/2, ky, transverse)
        vertex[..., 3] += 2*(math.cos(q/2)-1)
        e0 = np.linalg.norm(h0, axis=-1)
        e1 = np.linalg.norm(h1, axis=-1)
        u, v = h0/e0[..., None], h1/e1[..., None]
        def dot(a, b):
            return (a*b).sum(axis=-1)
        strength = dot(vertex,vertex)*(1+dot(u,v))-2*dot(u,vertex)*dot(v,vertex)
        gaps.extend((hopping*(e0+e1)).ravel())
        weights.extend((np.maximum(strength, 0)/length**3).ravel())
    return np.asarray(gaps), np.asarray(weights)


def certified_pair_floor(q, hopping, mass, target):
    """Certify a lower bound throughout the BCC fundamental box by interval subdivision.

    At unit hopping each coordinate derivative of the four-vector h has norm at most
    four, hence a pair energy varies by at most 8*J times the sum of coordinate errors.
    """
    centers = np.zeros((1, 3))
    half = np.array([np.pi, np.pi/2, np.pi/2])
    corners = np.array(list(product([-1, 1], repeat=3)))
    smallest = math.inf
    for depth in range(14):
        x,y,z = centers.T
        energies = hopping*(np.linalg.norm(bloch(x,y,z,mass),axis=-1) +
                            np.linalg.norm(bloch(x+q,y,z,mass),axis=-1))
        bounds = energies-8*hopping*half.sum()
        done = bounds > target
        if np.any(done):
            smallest = min(smallest, bounds[done].min())
        if np.all(done):
            return smallest
        half /= 2
        centers = (centers[~done,None,:]+corners[None,:,:]*half).reshape(-1,3)
    raise AssertionError("Pair floor unresolved at chosen depth")


def gamma(omega, gaps, weights, width, inertia):
    density = np.dot(weights, np.exp(-0.5*((gaps-omega)/width)**2))/(math.sqrt(2*math.pi)*width)
    return math.pi*density/(2*inertia*omega)


def spectral_checks(suites):
    row = suites[1]["L32_mode2_unitary_gamma0_response"]
    hopping = row["c_flat_times_q"]/(4*row["q"])
    omega = row["omega_bare_pole"]
    for length in (32,64,128):
        gaps, weights = lines(length, length//16, hopping)
        widths = (0.15,0.075,0.03,0.01)
        estimates = [gamma(omega,gaps,weights,w,.2) for w in widths]
        print("S2 fixed q: L, widths, rates", length,widths,estimates)
        if length==32:
            check=estimates[0]*omega/row["omega_dressed_pole"]
            assert math.isclose(check,row["emergent_unitary_decay_rate_Gamma_SK"],rel_tol=1e-9)
    s6 = suites[5]["stability_threshold_sweep"]
    q=2*np.pi*2/24
    hopping=s6[-1]["pair_threshold_2_Jbar_mf"]/6
    omega=s6[0]["omega_link_pole"]
    for row in s6:
        mass=row["fermion_mass_mf"]
        gaps,weights=lines(24,2,hopping,mass)
        print("S6 mass, pair-energy range, probe, Gaussian rate",mass,(gaps.min(),gaps.max()),
              omega,gamma(omega,gaps,weights,.15,1))
    print("S6 continuum lower bound for m_f=1.5",
          certified_pair_floor(q,hopping,1.5,4.05),"probe",omega)
    gaps,weights=lines(24,0,hopping,1.5)
    print("Massive model with onsite mass excluded from link vertex: Pi(0,0)",
          -2*np.sum(weights/gaps))


def fractions(suites):
    old=json.loads(PREVIOUS.read_bytes())
    print("L,n, beta_R, finite Weyl share at matching L,n")
    for row in suites[0]["sizes"]:
        length=str(row["L"])
        if length not in old["sizes"]:
            continue
        remainder=old["sizes"][length]["modes"]["2"]["beta"]
        print(length,2,row["beta_R_pure_Ricci"],1-row["beta_R_pure_Ricci"]/remainder)
    rows=suites[4]["coupling_sweep"]
    for row in rows:
        assert math.isclose(row["m_link_a"], math.sqrt(row["K"]/row["M"])/(4*row["J_bar"]))
    print("S5 max absolute finite-q fractional frequency shift",
          max(abs(r["fermion_dressed_freq_shift_frac"]) for r in rows))


def entropy_vertex_control(suites, more_modes):
    """Use a local anticommutator lapse insertion with the same flat Hamiltonian."""
    sys.path.insert(0, str(ROOT / "investigations/microscopic-models/entropy-dynamics/code"))
    import verify_microscopic_entropy_dynamics as wp
    from scipy.special import entr
    from threadpoolctl import threadpool_limits
    with threadpool_limits(limits=1):
        length = 16
        q = 4*np.pi/length
        profile = np.repeat(np.cos(q*(np.arange(length)+0.5)), 4)
        eps = 1e-4
        entropies = np.zeros(3)
        _, transverse = wp.bcc.momenta(length)
        for ky, kz in product(transverse, repeat=2):
            flat = wp.bcc.block_h(length, ky, kz, np.ones(length))
            vertex = (profile[:,None]+profile[None,:])*flat/2
            for i, source in enumerate((-eps, 0., eps)):
                energies, states = np.linalg.eigh(flat+source*vertex)
                cut = states[:2*length, energies < 0]
                nu = np.clip(np.linalg.eigvalsh(cut @ cut.conj().T),0,1)
                entropies[i] += (entr(nu)+entr(1-nu)).sum()
        dense = (entropies[2]-entropies[0])/(8*eps*(2*math.sin(q/2))**2*entropies[1])
        row16 = wp._fft_two_probe(16)
        assert abs(dense-math.cos(q/2)*row16["c_N_symmetrized"]) < 2e-7
        print("Dense anticommutator lapse cN (L=16)", dense)
        for r in suites[0]["sizes"]:
            cN = math.cos(2*np.pi/r["L"])*r["c_N_symmetrized"]
            print("Alternative lapse: L, beta_R",r["L"],(cN+r["c_Omega_transverse"])/3)
        if more_modes:
            old = json.loads(PREVIOUS.read_bytes())
            for length,mode in ((128,8),(256,8)):
                r = wp._fft_two_probe(length,mode)
                mu = old["flat_matter_scale"]["mu_times_a"]
                qhat = 2*math.sin(math.pi*mode/length)
                rem = r["c_N_lapse"]-old["dirac_amplitude"]*math.log(mu/qhat)
                print("Matched additional probe: L, mode, beta_R, subtracted beta, finite Weyl share",
                      length,mode,r["beta_R_pure_Ricci"],rem,1-r["beta_R_pure_Ricci"]/rem,flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--more-modes", action="store_true", help="also evaluate the eight-period entropy probes")
    args = parser.parse_args()
    data=json.loads(ARCHIVE.read_bytes())["suites"]
    qubit_and_s3(data[2])
    fractions(data)
    spectral_checks(data)
    entropy_vertex_control(data, args.more_modes)
