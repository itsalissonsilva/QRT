"""BCC signal and Ramsey probes in synchronised, spatially homogeneous bond-clock states."""
from pathlib import Path
import json

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.integrate import quad
from scipy.linalg import expm


ROOT = Path(__file__).resolve().parents[1]
PORTS = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
WILSON = .5
MASS = 18.
P0 = 13.5 * np.array([2., -1., 2.]) / 3
SPLIT = .012
TIME = np.pi / 2


def rod_scale(j):
    # Dimensionless spin-averaged squared edge onset in units of 1/a^2.
    # Calibrate at J=1 by the same inverse-amplitude rod protocol.
    reference = (3 + WILSON**2) / 64
    onset = reference * j*j
    return np.sqrt(reference/onset)


def momenta(p0, width, order):
    if width == 0:
        return p0[None, :], np.ones(1)
    z, w = hermgauss(order)
    offsets = np.stack(np.meshgrid(z, z, z, indexing="ij"), axis=-1).reshape(-1, 3)
    weights = np.einsum("i,j,k->ijk", w, w, w).ravel() / np.pi**1.5
    return p0 + np.sqrt(2)*width*offsets, weights


def symbols(p, spacing):
    if spacing == 0:
        kin = np.linalg.norm(p, axis=1)
        slope = np.divide(p, kin[:, None], out=np.zeros_like(p), where=kin[:, None] > 0)
        return kin, np.zeros(len(p)), slope, np.zeros_like(slope)
    angles = spacing * p @ PORTS.T
    d = -np.sin(angles) @ PORTS / (4*spacing)
    kin = np.linalg.norm(d, axis=1)
    unit = np.divide(d, kin[:, None], out=np.zeros_like(d), where=kin[:, None] > 0)
    dk = -(np.cos(angles) * (unit @ PORTS.T)) @ PORTS / 4
    wilson = WILSON * np.sum(2*np.sin(angles/2)**2, axis=1) / (4*spacing)
    dw = WILSON * np.sin(angles) @ PORTS / 4
    return kin, wilson, dk, dw


def positive(k, w, j, m):
    theta = np.arctan2(j*k, m+j*w)
    return np.array([np.cos(theta/2), np.sin(theta/2)], dtype=complex)


def apply(psi, sx, sz, c, s):
    u, v = psi
    return np.array([c*u-1j*s*(sz*u+sx*v), c*v-1j*s*(sx*u-sz*v)])


def moments(psi):
    u, v = psi
    return 2*(u.conj()*v).real, (abs(u)**2-abs(v)**2)


def ray(p, m, phase, amplitude):
    norm = np.linalg.norm(p)
    def integrals(t):
        j = 1 + amplitude*np.cos(t + phase)
        energy = np.hypot(m, j*norm)
        return j*j*norm/energy, m/energy
    length = quad(lambda t: integrals(t)[0], 0, TIME, epsabs=2e-13)[0]
    tau = quad(lambda t: integrals(t)[1], 0, TIME, epsabs=2e-13)[0]
    return p*(length/norm) if norm else np.zeros(3), tau/TIME


def null_run(spacing, phase, width, order, amplitude, ticks=1024):
    p, weight = momenta(P0, width, order)
    dt = 2*np.pi/ticks
    j = 1 + amplitude*np.cos(phase + (np.arange(ticks//4)+.5)*dt)
    def final_phase(mom):
        k, w, _, _ = symbols(mom, spacing)
        energies = np.hypot(k, w)
        return np.exp(-1j*dt*j[:,None]*energies).prod(axis=0)
    # At every momentum the initial positive-band spinor is preserved up to
    # phase. The displacement is the mean negative gradient of that phase;
    # its initial spinor Berry connection cancels from the displacement.
    dp = .0001
    components = []
    for direction in np.eye(3):
        cross = final_phase(p + dp*direction)*final_phase(p - dp*direction).conj()
        components.append(-weight @ np.angle(cross)/(2*dp))
    x = np.array(components)
    optical_time = TIME + amplitude*(np.sin(phase+TIME)-np.sin(phase))
    prediction = optical_time*P0/np.linalg.norm(P0)
    return dict(spacing=spacing, phase=phase, width=width, optical_time=optical_time,
                ticks_per_period=ticks, momentum_difference_step=dp,
                displacement=x.tolist(), predicted=prediction.tolist(),
                fractional_endpoint_error=np.linalg.norm(x-prediction)/np.linalg.norm(prediction),
                homogeneous_unit_rod_endpoint_error=np.linalg.norm(x - TIME*P0/np.linalg.norm(P0)))


def massive_run(spacing, ticks, phase, width=.30, order=5, split=SPLIT, amplitude=.25,
               p0=P0, mass=MASS):
    p, weight = momenta(p0, width, order)
    k, w, dk, dw = symbols(p, spacing)
    dt = 2*np.pi/ticks
    steps = ticks//4
    assert np.isclose(steps*dt, TIME)
    masses = mass + np.array([-split/2, split/2])[:, None]
    j0 = 1 + amplitude*np.cos(phase)
    psi = np.stack([positive(k, w, j0, m) for m in masses])
    initial = np.sum(weight * np.sum(psi[0].conj()*psi[1], axis=0))
    displacement = np.zeros(3)
    tau, flat_tau = 0., 0.
    defect = 0.
    norm_error = 0.
    with np.errstate(invalid="raise"):
        for step in range(steps):
            j = 1 + amplitude*np.cos(phase + (step+.5)*dt)
            scale = rod_scale(j)
            z = masses + j*w
            x = j*k
            energy = np.hypot(x, z)
            sx, sz = x/energy, z/energy
            c, s = np.cos(energy*dt/2), np.sin(energy*dt/2)
            samples = []
            for node in range(3):
                spin_x, spin_z = moments(np.swapaxes(psi, 0, 1))
                velocity = j*((weight*spin_x.mean(axis=0)) @ dk +
                              (weight*spin_z.mean(axis=0)) @ dw)
                speed2 = velocity @ velocity
                assert scale**2*speed2 < 1 and speed2 < 1
                samples.append(np.r_[velocity, np.sqrt(1-scale**2*speed2), np.sqrt(1-speed2)])
                defect = max(defect, float(np.max(((1-spin_x*sx-spin_z*sz)/2) @ weight)))
                if node < 2:
                    psi = np.swapaxes(apply(np.swapaxes(psi, 0, 1), sx, sz, c, s), 0, 1)
            d = (samples[0]+4*samples[1]+samples[2])*(dt/6)
            displacement += d[:3]
            tau += d[3]
            flat_tau += d[4]
            norm_error = max(norm_error, float(np.max(abs(np.sum(abs(psi)**2, axis=1)-1))))
    assert norm_error < 1e-10
    fringe = np.sum(weight * np.sum(psi[0].conj()*psi[1], axis=0))
    # Each branch is normalised. The preparation and measured phase difference
    # stay far below pi over this interrogation.
    measured = -np.angle(fringe*initial.conjugate()) / (split*TIME)
    expected_x, expected_tau = ray(p0, mass, phase, amplitude)
    return dict(spacing=spacing,ticks_per_period=ticks, phase=phase, amplitude=amplitude,
                mass=mass, split=split,momentum=p0.tolist(),sigma_p=width,quadrature_order=order,
                rate_measured=measured,rate_rod_prediction=tau/TIME,rate_fixed_unit_rods=flat_tau/TIME,
                rate_continuum_ray=expected_tau, displacement=displacement.tolist(),
                displacement_geodesic=expected_x.tolist(),
                endpoint_error_norm=np.linalg.norm(displacement-expected_x),
                relative_clock_error=measured/(tau/TIME)-1,fringe_visibility=abs(fringe),
                max_negative_band_fraction=defect,max_norm_error=norm_error)


def four_spinor_check():
    """Independent 4-component, unpolarised current from finite differences of h(p)."""
    pauli = np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
    alpha = np.array([np.kron(pauli[0], op) for op in pauli])
    beta = np.kron(pauli[2], np.eye(2))
    m, spacing, phase = MASS, .002, np.pi/2
    def h(p, j):
        angles = spacing*PORTS@p
        d = -np.sin(angles)@PORTS/(4*spacing)
        wilson = WILSON*np.sum(2*np.sin(angles/2)**2)/(4*spacing)
        return j*np.einsum("i,ixy->xy", d, alpha)+(m+j*wilson)*beta
    k, w, dk, dw = symbols(P0[None, :], spacing)
    k, w, dk, dw = k[0],w[0],dk[0],dw[0]
    j0 = 1+.25*np.cos(phase)
    _, basis = np.linalg.eigh(h(P0, j0))
    full = basis[:,2:]
    reduced = positive(k,w,j0,m)
    errors = []
    dt = 2*np.pi/512
    dp = 1e-4
    for step in range(128):
        j = 1+.25*np.cos((step+.5)*dt+phase)
        full = expm(-1j*dt*h(P0,j)) @ full
        e = np.hypot(j*k,m+j*w)
        reduced = apply(reduced,j*k/e,(m+j*w)/e,np.cos(e*dt),np.sin(e*dt))
        vx,vz = moments(reduced)
        direct = []
        for axis in np.eye(3):
            vop = (h(P0+dp*axis,j)-h(P0-dp*axis,j))/(2*dp)
            direct.append(np.trace(full.conj().T@vop@full).real/2)
        errors.append(np.max(abs(direct - j*(vx*dk+vz*dw))))
    max_error = max(errors)
    assert max_error < 1e-8
    return max_error


def main():
    phases = (0., np.pi/2)
    grids = (.008, .002, .0005, .000125, 0.)
    output = {
        "four_component_current_max_error": four_spinor_check(),
        "clock": [massive_run(a, 1024, phase) for phase in phases for a in grids],
        "null": [null_run(a, phase, .30, 5, .25) for phase in phases for a in grids],
        "time_controls": [massive_run(.000125, n, phase) for phase in phases for n in (256, 512, 2048)],
        "width_controls": [massive_run(0., 2048, 0., width=width) for width in (0., .15, .9)],
        "quadrature_control": massive_run(.000125, 1024, 0., order=7),
        "split_control": massive_run(.000125, 1024, 0., split=SPLIT/2),
        "static": massive_run(.000125, 1024, 0., amplitude=0.),
        "rest": massive_run(.000125, 1024, 0., p0=np.zeros(3), width=0.),
        "adiabatic_controls": [massive_run(0., 2048, np.pi/2, width=0., mass=f*MASS, p0=f*P0)
                               for f in (.125, .25, .5, 1., 2.)],
    }
    assert abs(output["rest"]["rate_measured"]-1)<1e-9
    for i in (3, 8):
        run = output["clock"][i]
        assert abs(run["rate_measured"]-run["rate_rod_prediction"]) < abs(run["rate_measured"]-run["rate_fixed_unit_rods"])
    path = ROOT/"results"/"propagation.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(output, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    for run in (output["clock"][3], output["clock"][8], *output["adiabatic_controls"]):
        print(run["phase"],run["mass"],run["rate_measured"],run["rate_rod_prediction"],
              run["rate_fixed_unit_rods"],run["relative_clock_error"],run["max_negative_band_fraction"])


if __name__ == "__main__":
    main()
