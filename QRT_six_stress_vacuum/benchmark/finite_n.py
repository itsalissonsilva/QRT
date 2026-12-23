"""Round-sphere ABJM Airy free energy and stress-tensor normalization.

Use the real mass m=m_+, with m_-=0. The calculation retains perturbative
terms to all orders at fixed k. See finite_n.md for references and scope.
"""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import airye, zeta


def thermal_weight(t):
    return t * np.exp(-t) / (-np.expm1(-t))


def constant_real(k):
    """Real part of the constant map A(k) near the positive real k axis."""
    def integrand(y):
        log_factor = np.log(-np.expm1(-2 * y / k))
        return thermal_weight(y) * log_factor.real

    integral, _ = quad(integrand, 0, np.inf, epsabs=2e-13, epsrel=2e-13)
    analytic = 2 * zeta(3) / k - zeta(3) * k**2 / 8
    return (analytic.real + integral) / np.pi**2


def constant_second(k):
    """Second real k derivative of A at fixed positive k."""
    def integrand(y):
        t = 2 * y / k
        slope = t / (-np.expm1(-t))
        return thermal_weight(y) * np.exp(-t) * (2 * slope - slope**2)

    integral, _ = quad(integrand, 0, np.inf, epsabs=2e-13, epsrel=2e-13)
    return (4 * zeta(3) / k**3 - zeta(3) / 4 + integral / k**2) / np.pi**2


def free_energy(n, k, mass=0.0):
    denom = 1 + mass**2
    c = 2 / (k * np.pi**2 * denom)
    b = k / 24 + (2 - mass**2) / (6 * k * denom)
    a = (constant_real(k * (1 + 1j * mass)) + constant_real(k)) / 2
    x = (n - b) / c**(1 / 3)
    return np.log(c) / 3 - a - np.log(airye(x)[0]) + 2 * x**1.5 / 3


def mass_hessian(n, k):
    c = 2 / (k * np.pi**2)
    b = k / 24 + 1 / (3 * k)
    x = (n - b) / c**(1 / 3)
    ai, dai, _, _ = airye(x)
    # B''(0)=-1/k and (C**(-1/3))''(0)=2*C(0)**(-1/3)/3.
    x_second = (1 / k + 2 * (n - b) / 3) / c**(1 / 3)
    return -2 / 3 + k**2 * constant_second(k) / 2 - dai / ai * x_second


def observables(n, k):
    f = free_energy(n, k)
    hessian = mass_hessian(n, k)
    ct = 64 * hessian / np.pi**2
    # Cross-check by differentiating the full mass-deformed Airy function,
    # including its complex-argument constant map. Evenness permits 3 calls.
    step = 0.003
    derivative = lambda h: 2 * (free_energy(n, k, h) - f) / h**2
    richardson = (4 * derivative(step / 2) - derivative(step)) / 3
    relative_check = abs(richardson / hessian - 1)
    if relative_check > 5e-8:
        raise ValueError(f"Mass-derivative cross-check failed at N={n}, k={k}")
    ratio = f / hessian
    return {"N": n, "k": k, "F": f, "c_T": ct, "ratio": ratio,
            "N_times_one_minus_ratio": n * (1 - ratio),
            "derivative_relative_check": relative_check}


if __name__ == "__main__":
    rows = [observables(n, k) for k in (1, 2) for n in (16, 32, 64, 128, 256, 1024, 4096)]
    output = {"scheme": "full U(N) x U(N) perturbative Airy sector", "rows": rows}
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    for row in rows:
        print(f"{row['k']:2d} {row['N']:5d} {row['F']:16.8f} {row['c_T']:16.8f} "
              f"{row['ratio']:.10f} {row['N_times_one_minus_ratio']:.8f} {row['derivative_relative_check']:.1e}")
