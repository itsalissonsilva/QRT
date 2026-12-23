"""Ordered common-site rotor on a primitive BCC torus. Units a = hbar = 1."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.fft import ifftn
from threadpoolctl import threadpool_limits


PORT = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
SHIFT = np.vstack((np.eye(3, dtype=int), -np.ones(3, dtype=int)))
SITE_VOLUME = abs(round(np.linalg.det(PORT[:3])))
PAULI = np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
DIRAC = np.array([np.kron(PAULI[0], a) for a in PAULI]+[np.kron(PAULI[2], np.eye(2))])


def hopping_ports(k, q):
    t = PORT @ k
    midpoint_legs = -np.sin(t)[:, None]*PORT/4
    wilson = (np.cos(PORT@q/2)-np.cos(t))/8
    return np.einsum("da,abc->dbc", np.column_stack((midpoint_legs, wilson)), DIRAC)


def incident_fermions(q):
    """Spin-summed, stationary particle and hole standing waves with zero net number."""
    mid = np.array([0., 2*q[0], 0.])
    ha, hb = (hopping_ports(mid+s*q/2, np.zeros(3)).sum(axis=0) for s in (-1, 1))
    ea, eb = [np.linalg.norm(h, "fro")/2 for h in (ha, hb)]
    assert abs(ea-eb) < 1e-13
    ident = np.eye(4)
    # Off-diagonal density blocks of positive mixtures of coherent orbitals.
    # Subtract occupied negative-band weights after adding positive-band particles.
    delta = sum(s*((ident+s*hb/eb)/2)@((ident+s*ha/ea)/2) for s in (1,-1))
    energies = np.array([np.trace(v@delta).real for v in hopping_ports(mid,q)])
    residual = np.linalg.norm(hb@delta-delta@ha)
    number = np.trace(delta)
    assert np.ptp(energies)<1e-13 and min(energies)>0 and abs(number)<1e-13 and residual<1e-13
    return dict(midpoint=mid.tolist(), bare_energy_frequency=ea, bare_bond_load=energies.tolist(),
                number_fourier_real=float(number.real), stationary_residual=float(residual))


def phases(n):
    t = 2 * np.pi * np.fft.fftfreq(n)
    x, y, z = np.meshgrid(t, t, t, indexing="ij", sparse=True)
    return (x, y, z, -x-y-z)


def spectral_data(n):
    p = phases(n)
    bandsq = sum((sum(s * np.sin(t) for s, t in zip(PORT[:, j], p)) / 4)**2
                 for j in range(3))
    bandsq += (.5 * (1 - sum(np.cos(t) for t in p)/4))**2
    v = float(np.sqrt(bandsq).mean()/2)
    D = sum(4*np.sin(t/2)**2 for t in p)
    return p, np.sqrt(D), v


def bubble(p, rootD, q, inertia, spring):
    """Static response per scalar bond to a common spring perturbation at bond midpoints."""
    qp = PORT @ q
    first = [np.sin(t/2) for t in p]
    second = [np.sin((s-t)/2) for s, t in zip(qp, p)]
    cross = sum(-4*a*b for a, b in zip(first, second))
    speed = np.sqrt(spring/inertia)
    omega = speed*rootD
    other = speed*np.sqrt(sum(4*b*b for b in second))
    denom = omega*other*(omega+other)
    term = np.divide(cross**2, denom, out=np.zeros_like(denom),
                     where=(omega > 1e-13*speed) & (other > 1e-13*speed))
    return float(term.mean()/(16*inertia**2))


def edges(n):
    coords = np.indices((n,)*3).reshape(3, -1).T
    count = len(coords)
    incidence = np.zeros((4*count, count))
    midpoints = []
    for i, d in enumerate(SHIFT):
        rows = np.arange(count) + i*count
        dest = np.ravel_multi_index(((coords+d) % n).T, (n,)*3)
        incidence[rows, np.arange(count)] = -1
        incidence[rows, dest] = 1
        midpoints.extend(coords @ PORT[:3] + PORT[i]/2)
    return incidence, np.array(midpoints)


def finite_difference(n, inertia, spring, gamma, q):
    incidence, midpoints = edges(n)
    weights = np.cos(midpoints@q)

    def measure(delta):
        matrix = incidence.T @ ((spring + delta*weights)[:, None]*incidence)
        eigen, modes = eigh(matrix)
        assert eigen[1] > 0 and abs(eigen[0]) < 1e-11
        var = ((incidence @ modes[:, 1:])**2) @ (.5/np.sqrt(inertia*eigen[1:]))
        c = np.exp(-var/2)
        j2 = 1 + 2*gamma*c + gamma**2*(1+np.exp(-2*var))/2
        return np.array([weights @ v / (weights @ weights) for v in (1-var/2, c, .5*np.log(j2))])

    step = spring*1e-4
    return (measure(step)-measure(-step))/(2*step)


def cosine_interval(m, w, chi_q, chi_0):
    """All even-phonon contributions for source cos(X) and receiver cos(mX)."""
    leading_factor = m*m*np.exp(-(m*m+1)*w/2)
    bound = leading_factor*chi_0*((np.sinh(m*w/2)/(m*w/2))**2-1)
    center = leading_factor*chi_q
    return np.array([center-bound, center+bound])


def exact_gaussian_kubo(n, inertia, spring):
    incidence, midpoints = edges(n)
    p, root, _ = spectral_data(n)
    chi0 = bubble(p, root, np.zeros(3), inertia, spring)
    w = root.mean()/(8*np.sqrt(inertia*spring))
    eigen, modes = eigh(spring*(incidence.T@incidence))
    omega = np.sqrt(eigen[1:]/inertia)
    edge_modes = incidence @ modes[:,1:] / np.sqrt(2*inertia*omega)
    momenta = [np.asarray(axis)*2*np.pi/n for axis in ([0,0,0], [1,0,0], [1,1,1])]
    probes = np.array([np.cos(midpoints@q) for q in momenta])
    chi = np.zeros((2, len(momenta)))
    nodes, weights = leggauss(40)
    for node, weight in zip(nodes, weights):
        angle = (node+1)*np.pi/4
        tau = np.tan(angle)/omega.min()
        jac = (np.pi/(4*omega.min()))/np.cos(angle)**2
        cross = (edge_modes*np.exp(-tau*omega)) @ edge_modes.T
        for m in (1, 2):
            connected = 2*np.exp(-(m*m+1)*w/2)*np.sinh(m*cross/2)**2
            chi[m-1] += 2*weight*jac*np.sum((probes@connected)*probes,axis=1)/np.sum(probes**2,axis=1)
    results = []
    for i, q in enumerate(momenta):
        bubble_q = bubble(p, root, q, inertia, spring)
        bounds = [cosine_interval(m, w, bubble_q, chi0) for m in (1,2)]
        assert all(lo <= v <= hi for v,(lo,hi) in zip(chi[:,i], bounds))
        results.append(dict(q=q.tolist(), chi_11=float(chi[0,i]), chi_21=float(chi[1,i]),
                            analytic_enclosures=[b.tolist() for b in bounds]))
    return results


def real_space(n, inertia, spring, radii):
    """Response of the scalar at a site, using all eight incident bonds symmetrically."""
    omega = np.sqrt(spring/inertia)*spectral_data(n)[1]
    inv = np.divide(.5/inertia, omega, out=np.zeros_like(omega), where=omega > 0)
    speed = 2*np.sqrt(spring/inertia)
    coefficient = 43*np.pi/(2*speed)*(SITE_VOLUME/(4*np.pi**2*inertia*speed))**2
    rays = np.array([[r//2, r//2, 0] for r in radii])
    outward = np.vstack((SHIFT, -SHIFT))
    a = outward[:, None, None, :]
    b = outward[None, :, None, :]
    ix = lambda offsets: tuple(np.moveaxis((rays+offsets) % n, -1, 0))
    both, start, end, base = (ix(s) for s in (b-a, -a, b, np.zeros((1,1,1,3), int)))
    rows = []
    for order in (16, 32):
        result = np.zeros(len(radii))
        nodes, weights = leggauss(order)
        for node, weight in zip(nodes, weights):
            angle = (node+1)*np.pi/4
            tau = 8*np.tan(angle)/speed
            jac = (2*np.pi/speed)/np.cos(angle)**2
            prop = ifftn(inv*np.exp(-tau*omega)).real
            difference = prop[both]-prop[start]-prop[end]+prop[base]
            result += weight*jac*np.sum(difference**2, axis=(0,1))/16
        rows.append(result)
    return dict(n=n, predicted_coefficient=coefficient, r=list(radii),
                chi=rows[1].tolist(),
                r7_chi_over_prediction=(np.array(radii)**7 * rows[1]/coefficient).tolist(),
                integration_relative_difference=float(np.max(abs(rows[0]/rows[1]-1))))


def main():
    gamma = .08
    order_parameter = 8.0  # sqrt(I V); selected before the response measurement
    _, _, sea = spectral_data(96)
    spring = gamma*sea
    inertia = order_parameter**2/spring
    rows = []
    for n in (12, 24, 48, 96):
        p, root, _ = spectral_data(n)
        w = root.mean()/(8*order_parameter)
        c = np.exp(-w/2)
        coherent = 1 + gamma*c
        price2 = 1 + 2*gamma*c + gamma**2*(1+np.exp(-2*w))/2
        # Divide derivative of log spectral gain by derivative of 1-w/2.
        price_slope = (gamma*c + gamma**2*np.exp(-2*w))/price2
        row = dict(n=n, C=c, coherent_gain=coherent, rms_gain=np.sqrt(price2))
        chi0 = bubble(p, root, np.zeros(3), inertia, spring)
        assert abs(chi0 - root.mean()/(32*np.sqrt(inertia)*spring**1.5)) < 1e-12
        for name, direction in (("axis", [1,0,0]), ("diagonal", [1,1,1])):
            q = (2*np.pi/n)*np.array(direction)
            chi = bubble(p, root, q, inertia, spring)
            # Source delta e is the expectation of h on *each* of the four edges.
            # Proper rods from RMS gain, energy from the coherent Hamiltonian.
            # delta rho = coherent * J_rms**3 * (4/site volume) delta e.
            residue = (q@q)*gamma*price_slope*chi/(np.sqrt(price2)*coherent)
            b1, b2 = (cosine_interval(m,w,chi,chi0) for m in (1,2))
            exact = (q@q)*gamma*(gamma*b1+gamma**2*b2/4)/(price2**1.5*coherent)
            row[name] = dict(q=float(np.linalg.norm(q)), chi_two=chi, chi0=chi0,
                             minus_qproper_squared_delta_logprice_per_delta_rho=residue,
                             exact_cosine_source_Gaussian_residue_enclosure=exact.tolist())
        row["occupied_matter_test"] = incident_fermions(np.array([2*np.pi/n,0,0]))
        rows.append(row)
    checks = []
    for q in (np.zeros(3), np.array([np.pi/3,0,0]), np.array([np.pi/3]*3)):
        p, root, _ = spectral_data(6)
        w = root.mean()/(8*order_parameter)
        c = np.exp(-w/2)
        price2 = 1+2*gamma*c + gamma**2*(1+np.exp(-2*w))/2
        deriv = (gamma*c+gamma**2*np.exp(-2*w))/price2
        predicted = bubble(p, root, q, inertia, spring)*np.array([1., c, deriv])
        actual = finite_difference(6, inertia, spring, gamma, q)
        discrepancy = float(np.max(abs(actual/predicted-1)))
        assert discrepancy < 2e-6
        checks.append(dict(q=q.tolist(), quadratic_cosine_logrms_fd=actual.tolist(),
                           predicted=predicted.tolist(), relative_error=discrepancy))
    cr = 2*np.sqrt(spring/inertia)
    cm = rows[-1]["coherent_gain"]
    twist = np.pi/8
    twisted = []
    for unit in ([1,0,0], [0,1,0], [1,1,0]):
        q = np.array(unit)*2*np.pi/96
        b = 2*np.sin(PORT@q/2)
        tq = PORT[:, 0]*twist
        chi = (np.sin(tq)@b)**2/(4*spring*(np.cos(tq)@(b*b)))
        twisted.append(dict(axis=unit, chi_one=chi))
    tails = [real_space(n, inertia, spring, [4, 8, 12, 16, 20, 24]) for n in (48, 72)]
    assert max(d["integration_relative_difference"] for d in tails) < 4e-5
    assert abs(tails[-1]["r7_chi_over_prediction"][3]-1) < .15
    rates = [rows[i]["axis"]["minus_qproper_squared_delta_logprice_per_delta_rho"]/
             rows[i+1]["axis"]["minus_qproper_squared_delta_logprice_per_delta_rho"]
             for i in range(len(rows)-1)]
    assert 3.95 < rates[-1] < 4.05
    observer = cr/2  # One common velocity, below both propagation speeds.
    speeds = dict(frame=cr, fermion=cm, equal_energy_modular_ratio=cm/cr,
                  matter_clock_observer=dict(laboratory_velocity=observer,
                      right_frame_speed=(cr-observer)/(1-observer*cr/cm**2),
                      left_frame_speed_magnitude=(cr+observer)/(1+observer*cr/cm**2),
                      matter_speed_both_directions=cm),
                  material_axis_rapidity_point_five=dict(
                      frame_image_speed=cr*np.tanh(.5), fermion_image_speed=cm*np.tanh(.5)))
    data = dict(gamma=gamma, mean_negative_bond_energy=-sea, I=inertia, V=spring,
                sqrt_IV=order_parameter, primitive_volume=SITE_VOLUME, momentum=rows,
                doubled_length_residue_ratios=rates, validation=checks,
                full_cosine_kubo=exact_gaussian_kubo(4, inertia, spring), real_space=tails,
                homogeneous_twist=twist, twist_source=twisted, cone=speeds)
    Path(__file__).with_name("frame_response.json").write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps(dict(cone=speeds, ratios=rates, tails=tails[-1],
                          max_FD_error=max(d["relative_error"] for d in checks)), indent=2))


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
