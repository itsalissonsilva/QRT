"""Check the regional composition and memory example by evolving full density matrices."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm


X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
I = np.eye(2)
PAIR = (np.kron(X, X), np.kron(Y, X))
OMEGA = 1.1
GAMMA = 1.4
INITIAL = (.55, .25)


def generator(gamma):
    ham = OMEGA*np.kron(Z, I)/2
    jump = np.kron(X, I)
    identity = np.eye(4)
    # Column-major vectorization of the Hamiltonian and random-unitary generator.
    return (-1j*(np.kron(identity, ham)-np.kron(ham.T, identity)) +
            (gamma/2)*(np.kron(jump.conj(), jump)-np.eye(16)))


def entropy(rho):
    vals = np.linalg.eigvalsh(rho)
    positive = vals[vals > 0]
    return float(-positive@np.log(positive))


def check(gamma):
    x0, y0 = INITIAL
    rho0 = (np.eye(4)+x0*PAIR[0]+y0*PAIR[1])/4
    gen = generator(gamma)
    frequency = np.sqrt(OMEGA**2-gamma**2/4)

    def prediction(t):
        x = np.exp(-gamma*t/2)*(x0*np.cos(frequency*t) +
              (gamma*x0/2-OMEGA*y0)*np.sin(frequency*t)/frequency)
        y = np.exp(-gamma*t/2)*(y0*np.cos(frequency*t) +
              (OMEGA*x0-gamma*y0/2)*np.sin(frequency*t)/frequency)
        return x, y

    errors = dict(marginals=0., pair_records=0., joining_cost=0., cost_rate=0., memory=0.)
    samples = []
    for t in (0., .25, .8, 1.7, 3., 5.):
        vec = expm(gen*t)@rho0.reshape(16, order="F")
        rho = vec.reshape((4,4), order="F")
        derivative = (gen@vec).reshape((4,4), order="F")
        rho_a = np.trace(rho.reshape((2,2,2,2)), axis1=1, axis2=3)
        rho_b = np.trace(rho.reshape((2,2,2,2)), axis1=0, axis2=2)
        x,y = prediction(t)
        records = [np.trace(rho@ob).real for ob in PAIR]
        r = np.hypot(x,y)
        join = entropy(rho_a)+entropy(rho_b)-entropy(rho)
        formula = ((1+r)*np.log1p(r)+(1-r)*np.log1p(-r))/2
        # Compute dI/dt independently from the full spectral logarithm.
        ev, basis = np.linalg.eigh(rho)
        log_rho = (basis*np.log(ev))@basis.conj().T
        cost_rate = np.trace(derivative@log_rho).real
        rate_formula = -gamma*y*y*np.arctanh(r)/r
        slope = np.trace(derivative@PAIR[0]).real
        past = quad(lambda s: np.exp(-gamma*(t-s))*prediction(s)[0], 0, t)[0]
        slope_from_memory = -OMEGA*np.exp(-gamma*t)*y0-OMEGA**2*past
        errors["marginals"] = max(errors["marginals"], np.linalg.norm(rho_a-I/2),
                                 np.linalg.norm(rho_b-I/2))
        errors["pair_records"] = max(errors["pair_records"],np.max(abs(np.array(records)-[x,y])))
        errors["joining_cost"] = max(errors["joining_cost"],abs(join-formula))
        errors["cost_rate"] = max(errors["cost_rate"],abs(cost_rate-rate_formula))
        errors["memory"] = max(errors["memory"],abs(slope-slope_from_memory))
        samples.append(dict(t=t,x=float(x),y=float(y),joining_nats=join,
                            joining_rate=float(cost_rate)))
    assert max(errors.values()) < 2e-12, errors
    return dict(gamma=gamma,samples=samples,max_absolute_errors={k:float(v) for k,v in errors.items()})


if __name__ == "__main__":
    result = dict(omega=OMEGA,initial_xy=INITIAL,closed=check(0.),reduced_open=check(GAMMA))
    Path(__file__).with_name("dynamics.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    for mode in ("closed","reduced_open"):
        run = result[mode]
        print(mode,max(run["max_absolute_errors"].values()),run["samples"][-1])
