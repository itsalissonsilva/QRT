"""Native shared-label instruments, their modular response, and a correlated patch check."""
from math import comb, log
from pathlib import Path
import json

import numpy as np
from scipy.stats import binom


HERE = Path(__file__).resolve().parent


def concentration():
    reference = np.array([.55, .30, .15])
    following = np.r_[reference[1:], 0.]
    delta = reference - following
    effects = np.tri(len(delta)) * delta[:, None] / reference
    xlogx = reference * np.log(reference)
    score = (xlogx - np.r_[xlogx[1:], 0.]) / delta
    levels = np.arange(1, len(reference) + 1)
    # Two independent, product-basis occupation transfers give a complete diagonal tangent set.
    transfers = np.array([[1., -1., 0.], [0., 1., -1.]])
    readout = effects @ reference
    recovered = score @ effects
    cost_obs = np.log(levels) @ effects
    probes = []
    for x in transfers:
        probes.append(dict(tangent=x.tolist(), completion=float(np.log(reference) @ x),
                           score_slope=float(recovered @ x), yield_slope=float(cost_obs @ x)))
    area_null = np.cross(np.ones(3), cost_obs)
    area_null /= np.linalg.norm(area_null)
    occupation = np.array([0., 0., 1.])
    dx = reference * (occupation - reference @ occupation)
    results = dict(reference=reference.tolist(), reference_outcomes=readout.tolist(),
                   score=score.tolist(), nonflat_filter_completion=float(np.log(reference) @ dx),
                   filter_resource_price_change=0.,
                   modular_operator_error=float(max(abs(recovered-np.log(reference)))),
                   transfers=probes, fixed_instrument_yield_null=area_null.tolist(),
                   yield_null_slope=float(cost_obs @ area_null),
                   yield_null_completion=float(recovered @ area_null))
    assert results["modular_operator_error"] < 1e-14
    assert abs(results["yield_null_completion"]) > .01
    return results


def patch(n, total, theta):
    """Marginal count law on n cells of a uniformly rotated, one-excitation total-cell Dicke state."""
    p = np.sin(theta)**2
    v = p*(1-p)
    rate = np.sin(2*theta)
    m = np.arange(n+1)
    centered = m-n*p
    mix = n/total
    tilt = 1-mix + mix*centered**2/(n*v)
    dt_dp = mix*(-2*centered/v-centered**2*(1-2*p)/(n*v**2))
    log_base = binom.logpmf(m,n,p)
    base = np.exp(log_base)
    weights = base*tilt
    dw = rate*base*(centered*tilt/v+dt_dp)
    log_mult = np.array([log(comb(n, int(i))) for i in m])
    log_eigenvalue = log_base + np.log(tilt) - log_mult
    completion = float(dw @ log_eigenvalue)
    # Spin j=n/2-r has one weight for each r<=m<=n-r and f_r permutation copies per weight.
    r = np.arange(n//2+1)
    f = [comb(n,int(i))-(comb(n,int(i-1)) if i else 0) for i in r]
    log_f = np.array([log(count) for count in f])
    admissible = (r[:,None]<=m) & (m<=n-r[:,None])
    log_share = log_f[:,None]-log_mult[None,:]
    sector_given_type = np.exp(np.where(admissible,log_share,-np.inf))
    assert np.max(abs(sector_given_type.sum(axis=0)-1)) < 5e-11
    assert abs(dw.sum()) < 1e-9
    return dict(sites=n, completion=completion, yield_slope=float(log_f @ (sector_given_type @ dw)),
                yield_nats=float(log_f @ (sector_given_type @ weights)),
                entropy_nats=float(-weights @ log_eigenvalue))


def explicit_check():
    """Build an actual six-cell ket and total-spin projectors without using the type distribution."""
    theta = .53
    total = 6
    rotation = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
    matrix = np.ones((1, 1))
    for _ in range(total):
        matrix = np.kron(matrix, rotation)
    one = np.array([int(i.bit_count()==1) for i in range(2**total)])/np.sqrt(total)
    actual = matrix @ one
    errors = []
    for size in (3, 4, 6):
        marginal = np.sum(actual.reshape(2**size, -1)**2, axis=1)
        entropy = -np.sum(marginal*np.log(marginal))
        dim = 2**size
        second_spin = .75*size*np.eye(dim)
        states = np.arange(dim)
        for i in range(size):
            for j in range(i):
                bits_differ = ((states >> i) ^ (states >> j)) & 1
                exchanged = states ^ ((bits_differ << i) | (bits_differ << j))
                second_spin[exchanged,states] += 1
                second_spin -= .5*np.eye(dim)
        eigenvalues, vectors = np.linalg.eigh(second_spin)
        sector_probs = (vectors**2).T @ marginal
        yield_nats = 0.
        for r in range(size//2+1):
            spin = size/2-r
            rank = comb(size,r)-(comb(size,r-1) if r else 0)
            yield_nats += log(rank)*sector_probs[np.isclose(eigenvalues,spin*(spin+1))].sum()
        moments = patch(size,total,theta)
        errors.append(dict(sites=size,entropy_error=float(abs(entropy-moments["entropy_nats"])),
                           yield_error=float(abs(yield_nats-moments["yield_nats"]))))
    assert max(max(row["entropy_error"],row["yield_error"]) for row in errors)<1e-12
    return errors


def main():
    theta = .53
    records = []
    for n in (8,16,32,64,128,256,512):
        whole = patch(n,n,theta)
        half = patch(n//2,n,theta)
        three = patch(3*n//4,n,theta)
        dimension = (n//2+1)**2
        fisher = 4*(3*n-2)
        bound = np.sqrt(fisher*((log(dimension))**2+2*log(dimension)+2))/n
        defect = (whole["completion"]+whole["yield_slope"])/n
        assert abs(defect) <= bound
        step = 2e-6
        plus = patch(n,n,theta+step)
        minus = patch(n,n,theta-step)
        numerical = (plus["yield_nats"]-minus["yield_nats"])/(2*step*n)
        assert abs(numerical-whole["yield_slope"]/n)<2e-7
        records.append(dict(sites=n, completion_density=whole["completion"]/n,
                            yield_slope_density=whole["yield_slope"]/n,
                            signed_density_residual=defect,
                            fisher_density_bound=bound, total_pure_fisher=fisher,
                            signed_completion_join_density=(whole["completion"]-2*half["completion"])/n,
                            conditional_mutual_information_slope_density=(
                                whole["completion"]+half["completion"]-2*three["completion"])/n,
                            numerical_yield_slope_density=numerical))
    result = dict(three_level=concentration(), correlated_exchange=dict(theta=theta, data=records),
                  explicit_six_cell_check=explicit_check())
    (HERE/"exchange.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(records[-1],indent=2))


if __name__ == "__main__":
    main()
