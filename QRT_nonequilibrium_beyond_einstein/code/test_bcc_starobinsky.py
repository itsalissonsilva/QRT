"""Measure the entropy and response sides of the same BCC mass test independently.

Run as a script to regenerate data/bcc_starobinsky_test.json. The committed
protocol and interpretation are in reports/QRT_BCC_Starobinsky_test.md.
"""
from pathlib import Path
import json
import runpy

import numpy as np
from scipy import integrate, linalg, special
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = ROOT / "QRT_coupled_bcc_falsification_experiment/code/run_coupled_bcc_experiment.py"
model = runpy.run_path(str(EXPERIMENT))
lattice = model["ConnectedBCCLattice"](4, r_W=0.5)
directions = model["TETRA_VECS"]
alpha = np.array(lattice.alphas)
identity = np.eye(4)
STIFFNESS = 10.0
INERTIA = 0.2


def momenta(length):
    kx = 2 * np.pi * (np.fft.fftfreq(length) + 0.5 / length)
    transverse = np.pi * np.fft.fftfreq(length // 2)
    return kx, transverse


def bands(k):
    kd = k @ directions.T
    vector = np.sin(kd) @ directions
    mass = lattice.r_W * (1 - np.cos(kd)).sum(axis=-1)
    energy = np.sqrt((vector**2).sum(axis=-1) + mass**2)
    h = np.einsum("...a,aij->...ij", vector, alpha) + mass[..., None, None] * lattice.beta
    return energy, vector, h


def geometry(length):
    kx, kt = momenta(length)
    grid = np.stack(np.meshgrid(kx, kt, kt, indexing="ij"), axis=-1)
    energy = bands(grid)[0]
    # Two occupied spinors per k and four bonds per site. The sea projector
    # is independent of a uniform positive hopping scale.
    force_per_bond = -energy.mean() / 2
    hopping = 1 - force_per_bond / STIFFNESS
    return grid, float(hopping)


def entropy(c):
    nu = np.clip(np.linalg.eigvalsh(c), 0, 1)
    return float((special.entr(nu) + special.entr(1 - nu)).sum())


def block_h(length, ky, kz, profile):
    """Mixed x-position / transverse-momentum Hamiltonian in hopping units."""
    tx = np.zeros((4, 4), dtype=complex)
    for (dx, dy, dz), hop in zip(directions, lattice.T_a):
        phase = np.exp(1j * (ky * dy + kz * dz))
        tx += phase * hop if dx == 1 else (phase * hop).conj().T
    sites = np.arange(length)
    nxt = (sites + 1) % length
    sign = np.ones(length)
    sign[-1] = -1
    h = np.zeros((length, 4, length, 4), dtype=complex)
    right = (sign * profile)[:, None, None] * tx
    h[sites, :, nxt, :] = right
    h[nxt, :, sites, :] = right.conj().transpose(0, 2, 1)
    h[sites, :, sites, :] = 4 * (profile + np.roll(profile, 1))[:, None, None] * lattice.B_W
    return h.reshape(4 * length, 4 * length)


def slab_measurement(length, mode, amplitude, hopping):
    _, kt = momenta(length)
    profile = 1 + amplitude * np.cos(2 * np.pi * mode * (np.arange(length) + 1) / length)
    totals = np.zeros(5)
    half, w = length // 2, length // 8
    regions = [(0, half), (0, 2*w), (w, 3*w), (w, 2*w), (0, 3*w)]
    sea = 0.0
    for ky in kt:
        for kz in kt:
            e, u = np.linalg.eigh(block_h(length, ky, kz, profile))
            occ = e < 0
            if occ.sum() != 2 * length:
                raise RuntimeError("Unexpected filling of a transverse sector")
            sea += e[occ].sum()
            filled = u[:, occ]
            corr = filled @ filled.conj().T
            for i, (start, stop) in enumerate(regions):
                s = slice(4 * start, 4 * stop)
                totals[i] += entropy(corr[s, s])
    return {"S": float(totals[0]), "spatial_CMI": float(totals[1]+totals[2]-totals[3]-totals[4]),
            "sea_energy_per_site": float(hopping * sea / (length**3 / 4))}


def entropy_calibration(length, hopping):
    flat = slab_measurement(length, 0, 0, hopping)
    uniform = slab_measurement(length, 0, 0.01, hopping)
    controls = []
    for mode in (2, 4):
        qhat = 2 * np.sin(np.pi * mode / length)
        for eps in (0.005, 0.01):
            plus = slab_measurement(length, mode, eps, hopping)
            minus = slab_measurement(length, mode, -eps, hopping)
            ds = (plus["S"] - minus["S"]) / (2 * eps)
            # Two fixed-area faces at lapse maxima: delta R / eps = 2 qhat^2.
            beta = ds / (4 * qhat**2 * flat["S"])
            e2 = (plus["sea_energy_per_site"] + minus["sea_energy_per_site"]
                  - 2 * flat["sea_energy_per_site"]) / eps**2
            controls.append({"mode": mode, "eps": eps, "plus": plus, "minus": minus,
                             "dS_deps": ds, "beta": beta, "predicted_mass_squared": 1 / (6 * beta),
                             "static_susceptibility_per_bond": e2 / (2 * hopping**2)})
    return {"flat": flat, "eta": flat["S"] / (2 * length**2),
            "uniform_entropy_error": abs(flat["S"]-uniform["S"]), "calibrations": controls}


def null_defect(grid, hopping, depth, tilt=1.0):
    """Good spinor components on even x layers, with all transverse pencils.

    B covers all pencils through the base cut, A and C extend disjoint halves.
    The common upstream end is finite. Compare two orthogonalizations of the
    same finite collection of sampled operators and report their Gram error.
    """
    length, n, _, _ = grid.shape
    energy, vector, _ = bands(grid)
    xk = grid[..., 0]
    # In the alpha_x=-1 spin subspace each projected band projector is scalar
    # times a two-dimensional identity, since the other Dirac matrices anticommute.
    occupied_weight = (1 + vector[..., 0] / energy) / 2
    sites = np.tile(np.arange(n), depth + 1)
    layers = np.repeat(np.arange(depth + 1), n)
    sep = layers[:, None] - layers[None, :]
    dy = (sites[:, None] - sites[None, :]) % n
    base = np.flatnonzero(layers < depth)
    left = np.flatnonzero((layers == depth) & (sites < n//2))
    right = np.flatnonzero((layers == depth) & (sites >= n//2))
    regions = [np.r_[base, left], np.r_[base, right], base, np.arange(len(sites))]
    cov_kernels, gram_kernels = [], []
    for d in range(-depth, depth+1):
        dx = 2 * d
        t = tilt * dx / (4 * hopping)
        phase = np.exp(1j * xk * dx)
        cminus = phase * np.exp(1j * hopping * energy * t) * occupied_weight
        cplus = phase * np.exp(-1j * hopping * energy * t) * (1 - occupied_weight)
        cov_kernels.append(np.fft.ifft(cminus.mean(axis=0), axis=0))
        gram_kernels.append(np.fft.ifft((cminus+cplus).mean(axis=0), axis=0))
    cov_kernels, gram_kernels = np.array(cov_kernels), np.array(gram_kernels)
    sums = np.zeros(2)
    gram_lo, gram_hi = np.inf, 0
    for iz in range(n):
        c = cov_kernels[sep+depth, dy, iz]
        g = gram_kernels[sep+depth, dy, iz]
        w, v = np.linalg.eigh(g)
        gram_lo, gram_hi = min(gram_lo, w.min()), max(gram_hi, w.max())
        if w.min() < 1e-9:
            raise RuntimeError("Linearly dependent null samples")
        lowdin = (v / np.sqrt(w)) @ v.conj().T
        ordered = linalg.solve_triangular(np.linalg.cholesky(g), np.eye(len(g)), lower=True)
        for idx, transform in enumerate((lowdin, ordered)):
            corr = transform @ c @ transform.conj().T
            ent = [entropy(corr[np.ix_(r, r)]) for r in regions]
            sums[idx] += 2 * (ent[0]+ent[1]-ent[2]-ent[3])
    return {"common_layers": depth, "tilt": tilt, "lowdin_CMI": sums[0],
            "base_first_cholesky_CMI": sums[1], "min_gram": gram_lo, "max_gram": gram_hi}


def curved_null_defect(length, hopping, eps):
    """Direct eigenstate evaluation on the primary optical null sheet."""
    n = length // 2
    _, kt = momenta(length)
    q = 4*np.pi/length
    profile = 1 + eps*np.cos(q*(np.arange(length)+1))
    xs = np.array([0, 2, 4])
    times = np.array([integrate.quad(lambda x: 1/(1+eps*np.cos(q*(x+0.5))), 0, end)[0]
                      for end in xs]) / (4*hopping)
    signs, spinors = np.linalg.eigh(alpha[0])
    incoming = spinors[:, signs<0]
    layer = np.repeat(np.arange(3), 2*n)
    y = np.tile(np.repeat(np.arange(n),2), 3)
    spin = np.tile([0,1], 3*n)
    index = 2*layer + spin
    dy = (y[:,None]-y[None,:]) % n
    b = np.flatnonzero(layer<2)
    a = np.flatnonzero((layer==2) & (y<n//2))
    c = np.flatnonzero((layer==2) & (y>=n//2))
    regions = [np.r_[b,a], np.r_[b,c], b, np.arange(6*n)]
    total = 0.0
    for kz in kt:
        grams, covs = [], []
        for ky in kt:
            energy, states = np.linalg.eigh(block_h(length, ky, kz, profile))
            sampled = incoming.conj().T @ states.reshape(length,4,-1)[xs]
            waves = (sampled * np.exp(-1j*hopping*times[:,None]*energy)[:,None,:]).reshape(6,-1)
            filled = waves[:, energy<0]
            grams.append(waves @ waves.conj().T)
            covs.append(filled @ filled.conj().T)
        g = np.fft.ifft(grams, axis=0)[dy,index[:,None],index[None,:]]
        cov = np.fft.ifft(covs, axis=0)[dy,index[:,None],index[None,:]]
        w,v = np.linalg.eigh(g)
        if w.min() <= 1e-9:
            raise RuntimeError("Optical samples became linearly dependent")
        transform = (v/np.sqrt(w)) @ v.conj().T
        corr = transform @ cov @ transform.conj().T
        ent = [entropy(corr[np.ix_(r,r)]) for r in regions]
        total += ent[0]+ent[1]-ent[2]-ent[3]
    return float(total)


def tangent_calibration(length, mode=2):
    """Independent first derivative of the sea projector, without finite differencing."""
    kx, kt = momenta(length)
    xx = np.arange(length//2)
    sep = xx[:,None] - xx[None,:]
    twist = np.exp(1j*np.pi*sep/length)[:,:,None,None]
    q = 2*np.pi*mode/length
    spatial_phase = np.exp(1j*q*(xx+0.5))[:,None,None,None]
    ds, ds_wilson, s0 = 0., 0., 0.

    def slab(kernel):
        blocks = np.fft.ifft(kernel,axis=0)[sep] * twist
        return blocks

    def matrix(blocks):
        return blocks.transpose(0,2,1,3).reshape(2*length,2*length)

    for ky in kt:
        for kz in kt:
            k = np.column_stack([kx,np.full(length,ky),np.full(length,kz)])
            e, _, h = bands(k)
            p = (identity-h/e[:,None,None])/2
            upper_p = np.roll(p,-mode,axis=0)
            phase = np.exp(1j*((k+np.array([q/2,0,0])) @ directions.T))
            vertex = sum(phase[:,a,None,None]*hop + phase[:,a,None,None].conj()*hop.conj().T
                         + 2*np.cos(q*dv[0]/2)*lattice.B_W
                         for a,(dv,hop) in enumerate(zip(directions,lattice.T_a)))
            def tangent(operator):
                dp = -((identity-upper_p)@operator@p + upper_p@operator@(identity-p))
                dp /= (e+np.roll(e,-mode))[:,None,None]
                half_response = matrix(0.5*spatial_phase*slab(dp))
                return half_response + half_response.conj().T

            dc = tangent(vertex)
            # The original midpoint hopping vertex decomposes exactly into the
            # symmetrically placed lapse vertex and this Wilson mass variation.
            wilson_vertex = -4*lattice.r_W*np.sin(q/2)**2/np.cos(q/2)*lattice.beta
            symmetrized = (h+np.roll(h,-mode,axis=0))/(2*np.cos(q/2))
            if np.max(abs(vertex-symmetrized-wilson_vertex)) > 1e-12:
                raise RuntimeError("Midpoint vertex decomposition failed")
            nu, v = np.linalg.eigh(matrix(slab(p)))
            nu = np.clip(nu,0,1)
            s0 += (special.entr(nu)+special.entr(1-nu)).sum()
            nu = np.clip(nu,1e-14,1-1e-14)
            modular = (v*np.log((1-nu)/nu)) @ v.conj().T
            ds += np.vdot(modular,dc).real
            ds_wilson += np.vdot(modular,tangent(wilson_vertex)).real
    normalization = 4*(2*np.sin(q/2))**2*s0
    beta = ds / normalization
    return {"S": s0, "dS_deps": ds, "beta": beta, "predicted_mass": 1/np.sqrt(6*beta),
            "beta_from_wilson_vertex": ds_wilson/normalization,
            "beta_from_symmetrized_lapse_vertex": (ds-ds_wilson)/normalization}


def particle_hole_weights(grid, hopping, mode):
    """Fermion force susceptibility for unit common displacement of the four links."""
    length = len(grid)
    k = grid.reshape(-1, 3)
    q = np.array([2*np.pi*mode/length, 0, 0])
    e, _, h = bands(k)
    ep, _, hp = bands(k+q)
    occupied = (identity - h / e[:, None, None]) / 2
    empty = (identity + hp / ep[:, None, None]) / 2
    midpoint_phases = np.exp(1j * ((k + q/2) @ directions.T))
    vertices = []
    for a, (direction, hop) in enumerate(zip(directions, lattice.T_a)):
        phase = midpoint_phases[:, a, None, None]
        vertices.append(phase*hop + phase.conj()*hop.conj().T
                        + 2*np.cos(q @ direction / 2) * lattice.B_W)
    common = occupied @ sum(vertices) @ empty
    forces = np.array([np.einsum("kij,kji->k", common, v) for v in vertices])
    transitions = hopping * (e + ep)
    # Combine exactly degenerate transition energies before diagonalization.
    levels, inv = np.unique(np.round(transitions, 11), return_inverse=True)
    by_bond = np.array([np.bincount(inv, weights=f.real) + 1j*np.bincount(inv, weights=f.imag)
                        for f in forces]) / len(k)
    scalar = by_bond.mean(axis=0).real
    cross = np.einsum("kij,ji->k", common, lattice.beta) / 4
    scalar_density = np.bincount(inv, weights=cross.real) / len(k)
    mismatch = np.max(np.abs(by_bond - scalar))
    if mismatch > 1e-9 or scalar.min() < -1e-12:
        raise RuntimeError("Axial scalar sector failed the bond-symmetry check")
    keep = scalar > 1e-15
    return levels[keep], scalar[keep], scalar_density[keep], float(mismatch)


def response(grid, hopping, mode, restoring_stiffness=STIFFNESS):
    gap, coupling, scalar_density, asymmetry = particle_hole_weights(grid, hopping, mode)
    bare = restoring_stiffness / INERTIA
    # The Lehmann denominators give an arrowhead normal-mode matrix. The
    # first coordinate is the common link mode, the rest are particle-hole pairs.
    mat = np.diag(np.r_[bare, gap**2])
    mat[0, 1:] = mat[1:, 0] = np.sqrt(2 * gap * coupling / INERTIA)
    values, vectors = np.linalg.eigh(mat)
    if values.min() <= 0:
        raise RuntimeError("Unstable scalar sector at the proposed equilibrium")
    omega = np.sqrt(values)
    link_weights = vectors[0]**2
    selected = int(link_weights.argmax())
    # Transfer from an impulse in the fermion bond energy to link displacement.
    # -chi/D = (K-M*z^2)/D - 1, D=K-M*z^2+chi.
    amplitudes = link_weights * (bare-values) / omega
    qhat = 2*np.sin(np.pi*mode/len(grid))
    curvature_amplitudes = amplitudes * 2 * qhat**2 / hopping
    # A separate on-site Dirac mass impulse couples to psi-dagger beta_D psi.
    source = np.r_[0., -2*gap*scalar_density/(INERTIA*mat[0,1:])]
    density_amplitudes = vectors[0]*(source @ vectors)/omega
    density_curvature = density_amplitudes * 2*qhat**2/hopping
    peak = int(np.argmax(abs(curvature_amplitudes)))
    speed = 4*hopping
    # Check the source-to-curvature transfer independently at a complex frequency.
    z = 5.0+0.31j
    chi = np.sum(2*gap*coupling/(z*z-gap**2))
    direct = -chi/(restoring_stiffness-INERTIA*z*z+chi)
    pole_sum = np.sum(amplitudes*omega/(values-z*z))
    chi_cross = np.sum(2*gap*scalar_density/(z*z-gap**2))
    direct_density = -chi_cross/(restoring_stiffness-INERTIA*z*z+chi)
    density_pole_sum = np.sum(density_amplitudes*omega/(values-z*z))
    out = {"mode": mode, "qhat": qhat, "omega": omega[selected],
           "omega_squared_in_length_units": values[selected]/speed**2,
           "link_weight": link_weights[selected],
           "matter_impulse_curvature_amplitude": curvature_amplitudes[selected],
           "matter_impulse_abs_fraction": abs(amplitudes[selected])/np.sum(abs(amplitudes)),
           "mass_impulse_curvature_amplitude": density_curvature[selected],
           "strongest_mass_impulse_omega": omega[np.argmax(abs(density_curvature))],
           "strongest_matter_line_omega": omega[peak], "sector_asymmetry": asymmetry,
           "static_susceptibility_per_bond": float(-np.sum(2*coupling/gap)),
           "transfer_identity_error": abs(direct-pole_sum),
           "mass_impulse_transfer_error": abs(direct_density-density_pole_sum),
           "poles": {"omega": omega.tolist(), "link_weights": link_weights.tolist(),
                     "mass_impulse_curvature_amplitudes": density_curvature.tolist()}}
    if mode == 1:
        times = np.arange(0, 200, 0.1)
        trace = np.sin(times[:, None]*omega) @ curvature_amplitudes
        out["curvature_impulse_peak_abs"] = np.max(abs(trace))
        out["curvature_impulse_trace_dt_0p1"] = trace.tolist()
    return out


def dense_control():
    length, eps = 8, 0.015
    test_lat = model["ConnectedBCCLattice"](length, r_W=0.5)
    j = 1 + eps*np.cos((4*np.pi/length)*(test_lat.edge_midpoints[:, :, 0]+0.5))
    h = test_lat.build_dense_H(j, antiperiodic_x=True)
    e, u = np.linalg.eigh(h)
    sites = np.flatnonzero(test_lat.coords[:, 0] < length//2)
    rows = (4*sites[:, None] + np.arange(4)).ravel()
    v = u[rows][:, e<0]
    exact_entropy = entropy(v @ v.conj().T)
    mixed = slab_measurement(length, 2, eps, 1)
    return {"S_dense": exact_entropy, "S_block_error": abs(exact_entropy-mixed["S"]),
            "energy_per_site_error": abs(e[e<0].sum()/test_lat.N-mixed["sea_energy_per_site"])}


def time_domain_control(length=8, restoring_matrix=None, spectral_stiffness=STIFFNESS):
    """Kick the full occupied projector and evolve four independent bond orientations."""
    grid, hopping = geometry(length)
    k = grid.reshape(-1,3)
    q = np.array([2*np.pi/length,0,0])
    e, _, h = bands(k)
    ep, _, hp = bands(k+q)
    occ = (identity-h/e[:,None,None])/2
    occp = (identity-hp/ep[:,None,None])/2
    kick = -1j*(lattice.beta@occ - occp@lattice.beta)
    phase = np.exp(1j*((k+q/2) @ directions.T))
    vertices = np.array([phase[:,i,None,None]*hop + phase[:,i,None,None].conj()*hop.conj().T
                         + 2*np.cos(q@dv/2)*lattice.B_W
                         for i,(dv,hop) in enumerate(zip(directions,lattice.T_a))])
    perturbation = vertices@occ - occp@vertices
    curve_scale = 2*(2*np.sin(np.pi/length))**2/hopping
    if restoring_matrix is None:
        restoring_matrix = STIFFNESS * np.eye(4)
    pole_result = response(grid,hopping,1,spectral_stiffness)["poles"]
    omega = np.array(pole_result["omega"])
    amplitudes = np.array(pole_result["mass_impulse_curvature_amplitudes"])

    def rhs(state):
        density, links, momentum = state
        drive = np.einsum("a,akij->kij",links,perturbation)
        density_rate = -1j*(hopping*(hp@density-density@h)+drive)
        force = -np.einsum("akij,kji->a",vertices,density)/len(k)
        return density_rate, momentum/INERTIA, force-restoring_matrix@links

    def step_from(state, rates, scale):
        return tuple(v+scale*dv for v,dv in zip(state,rates))

    checks = []
    for dt in (0.02,0.01):
        state = (kick.copy(),np.zeros(4,complex),np.zeros(4,complex))
        trace, asymmetry = [0.], 0.
        for _ in range(round(4/dt)):
            k1 = rhs(state)
            k2 = rhs(step_from(state,k1,dt/2))
            k3 = rhs(step_from(state,k2,dt/2))
            k4 = rhs(step_from(state,k3,dt))
            state = tuple(v+dt*(a+2*b+2*c+d)/6 for v,a,b,c,d in zip(state,k1,k2,k3,k4))
            trace.append(curve_scale * state[1].mean().real)
            asymmetry = max(asymmetry,abs(state[1]-state[1].mean()).max())
        exact = np.sin(dt*np.arange(len(trace))[:,None]*omega)@amplitudes
        checks.append({"dt":dt, "max_curvature": np.max(abs(exact)),
                       "max_abs_error":np.max(abs(np.asarray(trace)-exact)),
                       "max_bond_asymmetry":asymmetry})
    return {"length":length, "duration":4., "mass_impulse":checks}


def plot_result(results):
    from matplotlib import pyplot as plt

    sizes = results["sizes"]
    lengths = [int(key) for key in sizes]
    predicted = [np.sqrt(v["entropy"]["calibrations"][0]["predicted_mass_squared"])
                 for v in sizes.values()]
    measured = [np.sqrt(v["dynamical_mass_squared_intercept"]) for v in sizes.values()]
    for length in (48,64):
        predicted.append(results["long_wavelength_entropy_control"][str(length)]["predicted_mass"])
    primary = sizes["24"]
    rows = primary["response"][:3]
    x = np.array([row["qhat"]**2 for row in rows])
    qgrid = np.linspace(0,1.04*x.max(),100)
    intercept = primary["entropy"]["calibrations"][0]["predicted_mass_squared"]
    fig, (left,right) = plt.subplots(1,2,figsize=(9.6,3.8),layout="constrained")
    orange, blue = "#a64c15", "#125e89"
    left.plot(lengths+[48,64],predicted,"o-",color=orange,label="Entropy prediction")
    left.plot(lengths,measured,"s-",color=blue,label="Dynamical gap")
    left.set(xlabel="Box length (lattice units)",ylabel="Mass (inverse lattice length)",
             title="Mass from two independent measurements",xticks=lengths+[48,64])
    right.plot(qgrid,intercept+qgrid, color=orange,label="Starobinsky prediction")
    right.scatter(x,[row["omega_squared_in_length_units"] for row in rows],
                  marker="s",color=blue,label="Curvature response")
    right.set(xlabel=r"Lattice momentum squared $\hat q^2$",ylabel=r"$(\omega/c)^2$",
              title="Finite-momentum response at L = 24")
    for ax in (left,right):
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y",alpha=.22)
        ax.legend(frameon=False,fontsize=9)
    fig.savefig(ROOT/"reports/QRT_BCC_Starobinsky_test.png",dpi=160)
    plt.close(fig)


def run():
    results = {"model": "Half-filled Wilson-Dirac BCC, closed Ehrenfest links",
               "primary_length": 24, "K": STIFFNESS, "M": INERTIA, "dense_control": dense_control(),
               "time_domain_control": time_domain_control(), "sizes": {}}
    for length in (16, 24, 32):
        grid, hopping = geometry(length)
        static = entropy_calibration(length, hopping)
        defects = [null_defect(grid, hopping, depth) for depth in (2, 3)]
        defects.append(null_defect(grid, hopping, 2, tilt=0))
        dynamic = [response(grid, hopping, mode) for mode in (1, 2, 3, 4)]
        beta = static["calibrations"][0]["beta"]
        for row in dynamic:
            target = 4*hopping*np.sqrt(1/(6*beta)+row["qhat"]**2)
            poles = row["poles"]
            offsets = np.abs(np.asarray(poles["omega"])/target - 1)
            row["blind_predicted_omega"] = target
            weights = np.asarray(poles["link_weights"])
            row["link_weight_near_prediction"] = {str(width): weights[offsets<=width].sum()
                                                  for width in (0.005,0.01,0.02)}
        fit = np.polynomial.polynomial.polyfit([r["qhat"]**2 for r in dynamic[:3]],
                                               [r["omega_squared_in_length_units"] for r in dynamic[:3]], 1)
        susceptibility_errors = [abs(row["static_susceptibility_per_bond"]
                                     - dynamic[row["mode"]-1]["static_susceptibility_per_bond"])
                                 for row in static["calibrations"] if row["eps"] == 0.005]
        results["sizes"][str(length)] = {"J_equilibrium": hopping, "c_IR": 4*hopping, "entropy": static,
                                         "null_cuts": defects, "response": dynamic,
                                         "dynamical_mass_squared_intercept": fit[0],
                                         "dynamical_dispersion_slope": fit[1],
                                         "uniform_link_mass_squared": STIFFNESS/INERTIA/(4*hopping)**2,
                                         "static_vs_dynamic_susceptibility_errors": susceptibility_errors}
        print(f"L={length} beta={static['calibrations'][0]['beta']:.7g}, "
              f"dynamical mass squared={fit[0]:.7g}", flush=True)
    primary = results["sizes"]["24"]
    primary["optical_null_CMI"] = {str(eps): curved_null_defect(24,primary["J_equilibrium"],eps)
                                   for eps in (-0.005,0.,0.005)}
    results["long_wavelength_entropy_control"] = {}
    for length in (24,48,64):
        tangent = tangent_calibration(length)
        results["long_wavelength_entropy_control"][str(length)] = tangent
        print(f"L={length} analytic entropy derivative beta={tangent['beta']:.9g}",flush=True)
    return results


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        result = run()
    target = Path(__file__).resolve().parents[1] / "data/bcc_starobinsky_test.json"
    target.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    plot_result(result)
