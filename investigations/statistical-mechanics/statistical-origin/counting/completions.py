"""Equilibrium of a charge-exchanging strip, from its counted physical words."""
import json
from pathlib import Path

import numpy as np
from scipy.special import gammaln, logsumexp


HERE = Path(__file__).resolve().parent
TILE_AREA = np.sqrt(3.)


def flat_strip(length, activity):
    """Transfer recursion for log partition and mean count of occupied color 1."""
    log_z = [0., np.log1p(activity)]
    colors = [0., activity/(1+activity)]
    for _ in range(2, length+1):
        a, b = log_z[-1], np.log(activity)+log_z[-2]
        total = np.logaddexp(a, b)
        colors.append(np.exp(a-total)*colors[-1]+np.exp(b-total)*(1+colors[-2]))
        log_z.append(total)
    return np.array(log_z)-np.log(activity)*np.array(colors)


def binomial_logs(m, q):
    return gammaln(m+1)-gammaln(q+1)-gammaln(m-q+1)


def calculate(ports, min_length, z, source):
    capacity = ports+min_length
    q = np.arange(ports+1)
    n = capacity-q
    root = np.sqrt(1+4*z)
    plus, minus = (1+root)/2, (1-root)/2
    lam = np.log(plus)
    rest = np.log1p(-np.power(minus/plus,n+2))
    log_weights = binomial_logs(ports,q)-lam*q+rest
    log_prob = log_weights-logsumexp(log_weights)
    prob = np.exp(log_prob)
    f = {"site":q/ports,"adjacent_pair":q*(q-1)/(ports*(ports-1)),"uniform":q}[source]
    fp = f-np.dot(prob,f)
    def slope(observable):
        return float(prob@((observable-np.dot(prob,observable))*fp))
    dq = slope(q)
    # Calibration is from a separate fixed-length entangled strip.
    flat = flat_strip(max(65,capacity),z)
    eta = (flat[65]-flat[64])/TILE_AREA
    eta_limit = (lam-z*np.log(z)/(plus*root))/TILE_AREA
    np.testing.assert_allclose(eta,eta_limit,rtol=2e-12)
    s_m = lam*dq-slope(rest)
    charge_entropy = slope(-log_prob)
    boundary = charge_entropy+slope(flat[n])
    geo_defect = (lam-eta*TILE_AREA)*dq-slope(rest)
    np.testing.assert_allclose(s_m+boundary,geo_defect+(boundary+eta*TILE_AREA*dq),atol=2e-12)
    return dict(ports=ports,min_length=min_length,activity=z,source=source,
                eta=eta,mean_charge=float(prob@q),charge_rate=dq,area_rate=-TILE_AREA*dq,
                matter_entropy_rate=s_m,flat_area_rate=-eta*TILE_AREA*dq,
                boundary_information_rate=boundary,charge_entropy_rate=charge_entropy,
                original_defect=geo_defect,original_defect_with_limiting_calibration=(lam-eta_limit*TILE_AREA)*dq-slope(rest),
                full_entropy_rate=s_m+boundary)


def all_cases():
    cases = [calculate(m,m,z,source) for z in (1.,2.) for m in (4,8,16,32,128,512,2048)
             for source in ("site","adjacent_pair","uniform")]
    return dict(tile_area=TILE_AREA, calibration_lengths=[64,65],cases=cases)


if __name__ == "__main__":
    (HERE/"results.json").write_text(json.dumps(all_cases(),indent=2,allow_nan=False)+"\n",encoding="utf-8")
