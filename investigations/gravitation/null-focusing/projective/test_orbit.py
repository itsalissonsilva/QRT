"""Local current pulse, interval entropy, correlation length and bond-energy tomography."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, eigvalsh
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


def velocity(x):
    return .63 * np.sin(4 * np.pi * x + .3) + .28 * np.cos(6 * np.pi * x - .2)


def gradient(x):
    return 2.52 * np.pi * np.cos(4 * np.pi * x + .3) - 1.68 * np.pi * np.sin(6 * np.pi * x - .2)


def continuum(x, pulse):
    def flow(_, y):
        f, jac = np.split(y, 2)
        return np.r_[-velocity(f), -gradient(f) * jac]
    out = solve_ivp(flow, (0, pulse), np.r_[x, np.ones_like(x)], rtol=2e-11, atol=1e-13)
    return np.split(out.y[:, -1], 2)


def ent(p):
    p = p[(p > 0) & (p < 1)]
    return float(np.sum(-p * np.log(p) - (1 - p) * np.log1p(-p)))


def chord(a, b, f, jac):
    return np.sin(np.pi * (f[b] - f[a])) / (np.pi * np.sqrt(jac[a] * jac[b]))


def run(size):
    sites = np.arange(size)
    x = sites / size
    # Antiperiodic real-space shift with eigenvalue exp(+ik).
    shift = csr_matrix((np.where(sites + 1 == size, -1., 1.), (sites, (sites + 1) % size)), shape=(size, size))
    square = shift @ shift
    momentum = .25j * (square - square.T)
    v = diags(velocity(x))
    operation = (-.5j * size * (v @ momentum + momentum @ v)).tocsr()
    ks = (2 * np.pi / size) * (np.arange(-size // 4, size // 4) + .5)
    psi0 = np.exp(1j * np.outer(sites, ks)) / np.sqrt(size)
    c0 = (psi0 @ psi0.conj().T).real
    def state(t):
        psi = expm_multiply(t * operation, psi0, traceA=0.)
        corr = psi @ psi.conj().T
        assert np.max(np.abs(corr.imag)) < 2e-12
        return corr.real
    t = .032
    c = state(t)
    f, jac = continuum(x, t)
    # Bond energy on the positive link plus the negative link, with endpoint shares.
    def density(corr):
        bonds = -np.diag(corr, 1)
        bonds = np.r_[bonds, corr[-1, 0]]
        return (bonds + np.roll(bonds, 1)) / 2
    energy = density(c) - density(c0)
    left = size // 8
    right = np.arange(left + size // 8 + 1, left + size // 2 - 1, 2)
    assert np.all((right - left) % 2 == 1)
    def observed(indices):
        return 1 / (size * np.pi * np.abs(c[left, indices]))
    dist = observed(right)
    hill = (observed(right + 2) - 2 * dist + observed(right - 2)) / ((2 / size)**2 * dist) + np.pi**2
    stress = 6 * np.pi * size**2 * energy[right]
    flat_sizes = [size // 8, size // 4]
    flat_entropies = [ent(eigvalsh(c0[:m, :m])) for m in flat_sizes]
    measured_slope = np.diff(flat_entropies).item() / np.log(np.sin(np.pi / 4) / np.sin(np.pi / 8))
    eps = .0004
    tangent = (state(eps) - state(-eps)) / (2 * eps)
    samples = []
    for frac, width in [(1/8, 1/4), (1/4, 1/4), (3/8, 1/4), (1/8, 3/8)]:
        a, b = int(size * frac), int(size * (frac + width))
        sub = np.s_[a:b, a:b]
        p0, vec = eigh(c0[sub])
        reference_S = ent(p0)
        delta_s = ent(eigvalsh(c[sub])) - reference_S
        # The lattice cut lies halfway between sites. Read continuum chord there.
        fc, jc = continuum((np.array([a, b]) - .5) / size, t)
        logratio = float(np.log(chord(0, 1, fc, jc) / (np.sin(np.pi * width) / np.pi)))
        # Odd site separations nearest to the two cuts. Average logarithms symmetrically.
        op_log = float(np.mean([np.log(abs(c0[i, j] / c[i, j]))
                                for i, j in [(a-1,b),(a,b-1)]]))
        diag_tangent = np.diag(vec.T @ tangent[sub] @ vec)
        slopes = []
        for cut in (1e-10, 1e-12, 1e-14):
            pc = np.clip(p0, cut, 1-cut)
            slopes.append(float(np.log((1-pc)/pc) @ diag_tangent))
        mid = (np.arange(a, b) + .5 - a) / size
        lapse = size * np.sin(np.pi * mid) * np.sin(np.pi * (width - mid)) / (np.pi * np.sin(np.pi * width))
        charge = float(2 * np.pi * lapse @ density(tangent)[a:b])
        samples.append(dict(cuts=[a,b], entropy_change=delta_s, flat_slope_times_measured_log_chord=measured_slope*op_log,
                            continuum_entropy=logratio/3, modular_slopes_by_clip=slopes, native_stress_integral_slope=charge))
    # A positive one-sided mixture. Its interval state is generally non-Gaussian.
    # The reference K is quadratic, so its expectation still uses only the covariance.
    a, b = size // 8, size // 2
    inside = (sites > a) & (sites < b)
    phase = np.zeros(size)
    phase[inside] = .7 * np.sin(np.pi*(sites[inside]-a)/(b-a))**4
    unitary = np.exp(1j*phase)
    kicked = unitary[:, None] * c0 * unitary.conj()[None, :]
    p, vec = eigh(c0[a:b,a:b])
    diag = np.diag(vec.T @ (kicked-c0)[a:b,a:b] @ vec).real
    mixture_slopes=[]
    for cut in (1e-10, 1e-12, 1e-14):
        pc=np.clip(p,cut,1-cut)
        mixture_slopes.append(float(np.log((1-pc)/pc) @ diag))
    control=dict(interval=[a,b], total_energy=float(density(kicked.real-c0).sum()),
                 mixed_entropy_derivative=mixture_slopes,
                 endpoint_log_chord_derivative=float(-((kicked[a-1,b]/c0[a-1,b]).real-1)))
    # Smooth pure particle-hole rotations with a fixed number of Fourier spacings
    # from the Fermi points. The reflected partner makes a real equal-time state.
    rotations=[]
    for hole, particle in [(0,1),(0,2),(0,4),(1,3)]:
        occupied=np.exp(1j*(np.pi/2-2*np.pi*(hole+.5)/size)*sites)/np.sqrt(size)
        empty=np.exp(1j*(np.pi/2+2*np.pi*(particle+.5)/size)*sites)/np.sqrt(size)
        change=np.exp(.36j)*empty[:,None]*occupied.conj()[None,:]
        change=2*(change+change.conj().T).real
        slope=np.diag(vec.T@change[a:b,a:b]@vec)
        coeff=np.clip(p,1e-12,1-1e-12)
        modular=float(np.log((1-coeff)/coeff)@slope)
        chord_slope=float(-np.mean([change[i,j]/c0[i,j] for i,j in [(a-1,b),(a,b-1)]]))
        rotations.append(dict(hole_offset=hole,particle_offset=particle,modular_slope=modular,
                              entropy_slope_from_chord=measured_slope*chord_slope,
                              energy_slope=float(density(change).sum())))
    return dict(size=size, pulse=t, flat_entropies=flat_entropies, flat_entropy_per_log_chord=measured_slope,
                finite_energy_pure_rotation_controls=rotations, phase_mixture_control=control,
                chord_max_relative_error=float(np.max(np.abs(dist / chord(left, right, f, jac) - 1))),
                hill_stress_rms_relative=float(np.linalg.norm(hill - stress) / np.linalg.norm(stress)),
                energy_excess=float(energy.sum()), intervals=samples, tomography=dict(
                    left=left, right=right.tolist(), chord_over_period=dist.tolist(),
                    hill_vacuum_subtracted=hill.tolist(), independent_scaled_bond_energy=stress.tolist()))


if __name__ == "__main__":
    with threadpool_limits(1):
        data = [run(size) for size in [96, 192, 384, 768]]
    Path(__file__).with_name("orbit.json").write_text(json.dumps(data, indent=2) + "\n")
    for row in data:
        print(row["size"], row["flat_entropy_per_log_chord"], row["hill_stress_rms_relative"],
              row["chord_max_relative_error"], row["intervals"][0])

