"""Optimized completion and its transport in an exactly routed pair source."""
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
LN2 = np.log(2.)
PHI = np.array([1., 0., 0., 1.]) / np.sqrt(2.)
P = np.outer(PHI, PHI)
I4 = np.eye(4)


def source(f):
    return f*P + ((1-f)/3)*(I4-P)


def entropy(rho):
    w = np.linalg.eigvalsh(rho)
    assert w.min() > -1e-12
    w = w[w > 1e-14]
    return float(-w @ np.log(w))


def pair_info(f):
    return float(2*LN2 + f*np.log(f) + (1-f)*np.log((1-f)/3))


def partial(rho, keep, n):
    rest = [i for i in range(n) if i not in keep]
    order = list(keep) + rest
    r = rho.reshape((2,)*(2*n)).transpose(order + [j+n for j in order])
    size = 2**len(keep)
    r = r.reshape(size, -1, size, 2**len(rest))
    return np.trace(r, axis1=1, axis2=3)


def swap_layer(rho, swaps, n):
    order = list(range(n))
    for i, j in swaps:
        order[i], order[j] = order[j], order[i]
    return rho.reshape((2,)*(2*n)).transpose(order + [j+n for j in order]).reshape(rho.shape)


def tick(rho, cells):
    n = 2*cells
    local = [(2*x, 2*x+1) for x in range(cells)]
    adjacent = [(2*x+1, 2*((x+1) % cells)) for x in range(cells)]
    return swap_layer(swap_layer(rho, local, n), adjacent, n)


def completion(frequencies, t, region):
    inside = set(region)
    count = len(frequencies)
    complete = [j for j in range(count) if (j+t) % count in inside and (j-t) % count in inside]
    return len(inside)*LN2 - sum(pair_info(frequencies[j]) for j in complete)


def released_test():
    f = [.62, .91, .69, .85, .77]
    cells = len(f)
    rho = source(f[0])
    for fidelity in f[1:]:
        rho = np.kron(rho, source(fidelity))
    initial = rho.copy()
    regions = [[1], [2], [1, 2], [1, 2, 3], [0, 1, 2, 3], [0, 2, 4]]
    maxerr = maxrec = locerr = 0.
    samples = []
    for t in range(cells+1):
        measured = {}
        for reg in regions:
            p = partial(rho, [2*x+y for x in reg for y in (0, 1)], 2*cells)
            m = partial(rho, [2*x for x in reg], 2*cells)
            value = entropy(p) - entropy(m)
            measured[tuple(reg)] = value
            predicted = completion(f, t, reg)
            maxerr = max(maxerr, abs(predicted - value))
            if not any((j+t) % cells in reg and (j-t) % cells in reg for j in range(cells)):
                locerr = max(locerr, float(np.max(abs(p - np.eye(len(p))/len(p)))))
        seam = measured[(1,)] + measured[(2,)] - measured[(1, 2)]
        m1, e1, m2, e2 = [2, 3, 4, 5]
        def s(inds):
            return entropy(partial(rho, inds, 2*cells))
        # I(E1:M2 | M1) + I(E2:M1 E1 | M2), two actual redistribution challenges.
        cmi1 = s([m1,e1]) + s([m1,m2]) - s([m1]) - s([m1,e1,m2])
        cmi2 = s([m2,e2]) + s([m2,m1,e1]) - s([m2]) - s([m2,e2,m1,e1])
        maxrec = max(maxrec, abs(cmi1+cmi2-seam))
        samples.append(dict(t=t, local_1=measured[(1,)], local_2=measured[(2,)],
                            regional_123=measured[(1,2,3)], joining_12=seam,
                            redistribution_qubits=(cmi1+cmi2)/(2*LN2)))
        if t < cells:
            rho = tick(rho, cells)
    echo = float(np.linalg.norm(rho-initial))
    assert max(maxerr, maxrec, locerr, echo) < 2e-12
    return dict(period=cells, fidelities=f, dense_completion_error=maxerr, cmi_error=maxrec,
                local_equilibrium_error=locerr, full_recurrence_error=echo, samples=samples)


def scaling_test():
    f = .91
    expected_slope = 2*pair_info(f)
    samples = []
    for length in (8, 16, 32, 64):
        cells = 6*length
        c = np.array([completion([f]*cells, t, range(length)) for t in range(length+1)])
        two = np.array([completion([f]*cells, t, range(2*length)) for t in range(length+1)])
        joining = 2*c-two
        integer_time = np.arange(length+1)
        expected_joining = 2*pair_info(f)*np.minimum(integer_time, length-integer_time)
        early = np.diff(c[:length//2+1])
        assert np.max(abs(early-expected_slope)) < 2e-12
        assert np.max(abs(c[length//2:]-length*LN2)) < 2e-12
        assert np.max(abs(joining-expected_joining)) < 2e-12
        samples.append(dict(length=length, initial=float(c[0]), half_front=float(c[length//4]),
                            saturated=float(c[length//2]), measured_slope=float(early.mean()),
                            first_saturated_tick=length//2, adjacent_joining_at_t0=float(joining[0]),
                            adjacent_peak=float(max(joining)), adjacent_75pct=float(joining[3*length//4])))
    # Linear source derivative of completion for a localized change in Bell preparation energy.
    centered=np.full(43,f)
    reg=range(2,13)
    delta=1e-5
    pulse=[]
    for emitter in (0,6,12):
        plus, minus = centered.copy(), centered.copy()
        plus[emitter]+=delta
        minus[emitter]-=delta
        for t in range(7):
            actual=(completion(plus,t,reg)-completion(minus,t,reg))/(2*delta)
            predicted=-np.log(3*f/(1-f))*int((emitter+t)%43 in reg and (emitter-t)%43 in reg)
            assert abs(actual-predicted)<5e-9
            pulse.append(dict(t=t, emitter=emitter, response=actual))
    return dict(fidelity=f, pair_information=pair_info(f), predicted_slope=expected_slope,
                records=samples, localized_pulse=pulse)


def dense_log(rho):
    val, vec = np.linalg.eigh(rho)
    return (vec*np.log(val)) @ vec.conj().T


def relative(rho, ref):
    return float(np.trace(rho @ (dense_log(rho)-dense_log(ref))).real)


def steady_test():
    fp, fm, delta = .91, .65, 1.
    plus, minus = source(fp), source(fm)
    bc = lambda f: np.log(3*f/(1-f))/delta
    entropy_production = relative(plus, minus) + relative(minus, plus)
    reservoir_heat_entropy = (bc(fp)-bc(fm))*delta*(fp-fm)
    arriving = [entropy(plus)-LN2, entropy(minus)-LN2]
    current = pair_info(fp)-pair_info(fm)
    assert abs(entropy_production-reservoir_heat_entropy) < 1e-12
    assert abs(arriving[0]-arriving[1]+current) < 1e-12
    # Partial trace of actual emitter outputs for an interval on the two
    # co-moving tracks with constant separation ±delay, for each velocity.
    def marginal_entropy(length, delay, sign, f):
        total = 0.
        for j in range(-delay, length+delay):
            coordinates = (j, j+sign*delay)
            endpoints = [a for a in (0,1) if 0 <= coordinates[a] < length]
            if endpoints:
                total += entropy(partial(source(f), endpoints, 2))
        return total
    delay = 4
    windows = []
    for length in range(1,9):
        global_s = marginal_entropy(length,delay,1,fp)+marginal_entropy(length,delay,-1,fm)
        deficit = 4*length*LN2-global_s
        prediction = max(0,length-delay)*(pair_info(fp)+pair_info(fm))
        assert abs(deficit-prediction) < 1e-12
        windows.append(dict(length=length, entropy_deficit=deficit))
    return dict(right_fidelity=fp, left_fidelity=fm, right_bath_beta=bc(fp), left_bath_beta=bc(fm),
                storage_delay=delay, mutual_information_current_nats=current, incoming_merging_costs_nats=arriving,
                bath_reset_entropy_production=entropy_production, thermal_check=reservoir_heat_entropy,
                local_windows=windows)


def quadratic_test():
    f = .73
    state = source(f)
    delta = .0002
    hessian = (pair_info(f+delta)-2*pair_info(f)+pair_info(f-delta))/delta**2
    expected = 1/(f*(1-f))
    assert abs(hessian-expected)<1.e-6
    eta = np.log(3*f/(1-f))
    w = f-(1-f)/3
    rotations=[]
    for angle in [.003,.10,.37]:
        unitary = np.kron(np.diag(np.exp(1j*np.array([angle,-angle]))),np.eye(2))
        moved = unitary @ state @ unitary.conj().T
        difference = entropy(moved)-entropy(state)
        cost = relative(moved,state)
        assert abs(cost-w*eta*np.sin(angle)**2)<1.e-13 and abs(difference)<1.e-13
        rotations.append(dict(angle=angle, relative_entropy=cost, entropy_change=difference,
                              reference_fidelity=float(np.trace(P@moved).real)))
    return dict(fidelity=f, information_hessian=hessian, analytic_bkm=expected, twists=rotations)


def clock_test():
    sigma_x=np.array([[0,1],[1,0]],complex)
    def phase(k, mu):
        u=np.diag(np.exp(1j*np.array([-k,k]))) @ (np.eye(2)*np.cos(mu)-1j*np.sin(mu)*sigma_x)
        return float(np.max(np.angle(np.linalg.eigvals(u))))
    results=[]
    for ratio in [.7,1.6]:
        old=1
        for mu in [.20,.10,.05,.025]:
            k=ratio*mu
            step=1e-5*mu
            v=(phase(k+step,mu)-phase(k-step,mu))/(2*step)
            rest=phase(0,mu)
            clock=(phase(k,mu)-k*v)/rest
            error=abs(clock-np.sqrt(1-v*v))
            assert error<old
            old=error
            results.append(dict(gap=rest, wave_number=k, group_velocity=v, moving_clock_rate=clock,
                                proper_time_error=error))
    return results


if __name__ == "__main__":
    record=dict(release=released_test(), size_scaling=scaling_test(), steady=steady_test(),
                hessian=quadratic_test(), flat_clocks=clock_test())
    (HERE/"stream.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print(record["release"]["dense_completion_error"], record["size_scaling"]["predicted_slope"],
          record["steady"]["mutual_information_current_nats"], record["steady"]["bath_reset_entropy_production"])
