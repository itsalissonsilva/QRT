"""Native BCC longitudinal wavepackets in the correlation-selected affine patch."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy import sparse
from scipy.integrate import simpson, solve_ivp
from scipy.interpolate import CubicSpline
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "QRT_curved_lorentzian_test" / "code"))
from local_tomography import E, HOP, RW, rod_gram
from compare_measured_metric import scalar_curvature

GRAD = 0.12
BOX = 8.0
T = np.pi / 3
X0, WIDTH, P0 = 0.2, 0.2, 28.0
MASS, SPLIT = 32.0, 0.02
SIGMA_X = np.array([[0., 1.], [1., 0.]])
SIGMA_Z = np.diag([1., -1.])


def amplitude(x, gradient):
    return np.clip(gradient * x, -0.25, 0.25)


def rod(x, a, t, gradient):
    """Trace of the four native short-pulse probabilities, then the frozen price rule."""
    edge = 1 + np.sin(t) * amplitude(x + a * E[:, 0] / 2, gradient)
    onset = np.sum(abs(edge[:, None, None] * HOP)**2, axis=(1, 2)) / 4
    return rod_gram(8 * np.sqrt(onset / (3 + RW**2)))


def spatial_operators(weights, a, wilson):
    n = len(weights)
    sites = np.arange(n)
    shift = sparse.coo_matrix((weights, (sites, (sites + 1) % n)), shape=(n, n))
    block = (-1j * SIGMA_X - wilson * SIGMA_Z) / (2 * a)
    upper = sparse.kron(shift, block, format="csr")
    onsite = wilson * (weights + np.roll(weights, 1)) / (2 * a)
    ham = (upper + upper.getH() + sparse.kron(sparse.diags(onsite), SIGMA_Z)).tocsr()
    current = 1j * a * (upper - upper.getH())
    return ham, current


def initial(x, a, mass, wilson):
    k = 2 * np.pi * np.fft.fftfreq(len(x), a)
    d = np.sin(a * k) / a
    z = mass + wilson * (1 - np.cos(a * k)) / a
    theta = np.arctan2(d, z) / 2
    spin = np.column_stack((np.cos(theta), np.sin(theta)))
    wave = np.exp(-WIDTH**2 * (k-P0)**2 - 1j*k*(X0-x[0]))
    psi = np.fft.ifft(wave[:, None]*spin, axis=0).ravel()
    return psi / np.linalg.norm(psi)


def ray(a, mass, gradient, times):
    def inverse_length(x, t):
        return 1 / np.sqrt(rod(x, a, t, gradient)[0, 0])

    def rates(t, state):
        x, p = state
        j = inverse_length(x, t)
        step = 1e-4
        dj = (inverse_length(x+step, t) - inverse_length(x-step, t))/(2*step)
        energy = np.hypot(mass, j*p)
        return [j*j*p/energy, -j*dj*p*p/energy]

    solution = solve_ivp(rates, (0, T), (X0, P0), t_eval=times, rtol=1e-10, atol=1e-12)
    assert solution.success
    return solution.y[0]


def run(n, period_ticks, gradient=GRAD, wilson=RW):
    a = BOX / n
    dt = 2 * np.pi / period_ticks
    ticks = period_ticks // 6
    samples_per_flight = 128
    assert ticks % samples_per_flight == 0 and dt/a < 0.7
    x = a * (np.arange(n)-n//2)
    h0, v0 = spatial_operators(np.ones(n), a, wilson)
    h1, v1 = spatial_operators(amplitude(x+a/2, gradient), a, wilson)
    masses = np.array([0., MASS-SPLIT/2, MASS+SPLIT/2])
    mass_term = np.tile([1., -1.], n)[:, None]*masses
    state = np.column_stack([initial(x, a, m, wilson) for m in masses])
    records = []
    worst_norm, outside = 0., 0.
    for tick in range(ticks+1):
        t = tick * dt
        if tick % (ticks // samples_per_flight) == 0:
            density = (abs(state)**2).reshape(n, 2, 3).sum(axis=1)
            norm = density.sum(axis=0)
            worst_norm = max(worst_norm, np.max(abs(norm-1)))
            outside = max(outside, np.max(density[abs(x) > 0.25/GRAD].sum(axis=0)))
            positions = x@density/norm
            velocities = np.sum(state.conj()*(v0@state+np.sin(t)*(v1@state)), axis=0).real/norm
            overlap = np.vdot(state[:,1], state[:,2])
            records.append((t, positions[0], positions[1:].mean(), velocities[0],
                            velocities[1:].mean(), np.angle(overlap), abs(overlap)/np.sqrt(norm[1]*norm[2])))
        if tick == ticks:
            break
        drive = np.sin((tick+.5)*dt)
        def derivative(field):
            return -1j*(h0@field + drive*(h1@field) + mass_term*field)
        # The physical tick uses a frozen midpoint Hamiltonian. RK4 approximates
        # that same exponential; halving the tick separately controls this error.
        k1 = derivative(state)
        k2 = derivative(state + dt*k1/2)
        k3 = derivative(state + dt*k2/2)
        k4 = derivative(state + dt*k3)
        state += (dt/6)*(k1 + 2*k2 + 2*k3 + k4)
    time, null_x, clock_x, null_v, clock_v, phase, visibility = np.array(records).T
    rate = -(np.unwrap(phase)[-1]-phase[0])/(SPLIT*T)
    hxx = np.array([rod(s, a, t, gradient)[0,0] for s,t in zip(clock_x, time)])
    pred_rate = simpson(np.sqrt(1-hxx*clock_v**2), x=time)/T
    flat_rate = simpson(np.sqrt(1-clock_v**2), x=time)/T
    rows = {}
    for name, mass, pos, vel in (("null", 0., null_x, null_v), ("massive", MASS, clock_x, clock_v)):
        traj = ray(a, mass, gradient, time)
        measured = pos[-1]-pos[0]
        predicted = traj[-1]-traj[0]
        flat = T*P0/np.hypot(P0,mass)
        rows[name] = dict(measured=measured, rod_ray=predicted, unit_rods_ray=flat,
                          relative_error=(measured-predicted)/predicted,
                          position=pos.tolist(), velocity=vel.tolist(), ray_position=traj.tolist())
    assert worst_norm < 1e-3
    return dict(n=n, spacing=a, period_ticks=period_ticks, gradient=gradient, wilson=wilson,
                max_norm_error=worst_norm, max_probability_beyond_affine_slab=outside,
                time=time.tolist(), flights=rows, ramsey_rate=rate, rod_rate=pred_rate,
                unit_rod_rate_on_measured_trajectory=flat_rate, minimum_visibility=float(min(visibility)))


def main():
    with threadpool_limits(limits=1):
        settings = [(800, 1536), (1600, 3072), (3200, 6144), (6400, 12288)]
        runs = [run(n,d) for n,d in settings]
        controls = [run(1600,6144), run(3200,6144,0)]
        # Second-order spatial difference for the continuum Dirac PDE on
        # the same smooth, low-momentum packets. The physical Wilson runs
        # above retain their original regulator and the native rod service.
        continuum = [run(n, ticks, wilson=0.) for n,ticks in settings[-2:]]
        centers = np.linspace(-1.5, 1.5, 121)
        geometry = []
        for t in (0., np.pi/6, np.pi/3, np.pi/2):
            metric = CubicSpline(centers, np.array([rod(x, BOX/6400,t,GRAD) for x in centers]))
            scalar = [scalar_curvature(metric,x) for x in (-.5,0.,.5)]
            geometry.append(dict(time=t, curvature_from_rods=scalar, expected=-6*(GRAD*np.sin(t))**2))
    out = dict(box=BOX, gradient=GRAD, packet_momentum=P0, mass=MASS, mass_split=SPLIT,
               initial_center=X0, sigma_x=WIDTH, timespan=T, runs=runs, controls=controls,
               continuum_dirac_grid_checks=continuum, geometry=geometry)
    (ROOT/"results"/"affine_packet.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for r in runs+controls:
        print(r["n"], r["period_ticks"], r["gradient"], r["flights"]["null"]["relative_error"],
              r["flights"]["massive"]["relative_error"], r["ramsey_rate"], r["rod_rate"],
              r["unit_rod_rate_on_measured_trajectory"], r["max_norm_error"], flush=True)


if __name__ == "__main__":
    main()
