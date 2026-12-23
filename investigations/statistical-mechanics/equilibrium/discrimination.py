"""Two independent discrimination challenges for a regulated relational receiver."""
from math import comb, log
from pathlib import Path
import json

import numpy as np


SLOTS = 4
TILT = 0.7
FILLING = 0.25
HERE = Path(__file__).resolve().parent


def divergence(p, q):
    active = p > 0
    return float(p[active] @ np.log(p[active] / q[active]))


def entropy(matrix):
    eig = np.linalg.eigvalsh(matrix)
    return -float(eig @ np.log(eig))


def shell(reservoir):
    """Return the probability of a particular material bit string, indexed by vacancy count."""
    if reservoir is None:
        return np.array([(1-FILLING)**a * FILLING**(SLOTS-a) for a in range(SLOTS+1)])
    total = SLOTS + reservoir
    charge = int(FILLING*total)
    assert charge == FILLING*total and charge >= SLOTS
    return np.array([comb(reservoir,charge-SLOTS+a)/comb(total,charge)
                     for a in range(SLOTS+1)])


def challenges(reservoir):
    one_string = shell(reservoir)
    multiplicity = np.array([comb(SLOTS,a) for a in range(SLOTS+1)])
    reference = multiplicity/2**SLOTS
    biased = reference*one_string**TILT
    biased /= biased.sum()
    vacancies = np.array([SLOTS-z.bit_count() for z in range(2**SLOTS)])
    rho = np.diag(one_string[vacancies])
    assert np.isclose(np.trace(rho),1)
    full_ref = np.full(2**SLOTS, 2.**(-SLOTS))
    full_challenge = one_string[vacancies]**TILT
    full_challenge /= full_challenge.sum()
    loss = divergence(full_challenge, full_ref)-divergence(biased,reference)
    pooled0 = np.convolve(reference,reference)
    pooled1 = np.convolve(biased,biased)
    pool_loss = 2*divergence(biased,reference)-divergence(pooled1,pooled0)
    # Uncontrolled off-diagonal coherences and within-count populations are both present.
    gen = np.random.default_rng(941)
    wave = gen.normal(size=len(vacancies))+1j*gen.normal(size=len(vacancies))
    wave /= np.linalg.norm(wave)
    tangent = np.diag((vacancies-vacancies.mean())/20) + np.outer(wave,wave.conj())-np.eye(len(wave))/len(wave)
    step = 1.e-6
    completion = -(entropy(rho+step*tangent)-entropy(rho-step*tangent))/(2*step)
    area = float(np.diag(tangent).real @ vacancies)
    score = np.log(biased/reference)/TILT
    score_prediction = float(np.diag(tangent).real @ score[vacancies])
    interval_slopes = np.diff(score)
    eta_flat = log((1-FILLING)/FILLING)
    assert abs(loss)<2.e-13 and pool_loss>-2.e-13
    assert abs(completion-score_prediction)<2.e-8
    return dict(reservoir=reservoir,geometry_challenge_loss=loss,pooling_loss=pool_loss,
                modular_score_steps=interval_slopes.tolist(),completion=completion,
                count_change=area,score_prediction=score_prediction,
                constant_coefficient_prediction=eta_flat*area,
                constant_coefficient_error=completion-eta_flat*area)


def noisy_binary():
    error=.13
    channel=np.array([[1-error,error],[error,1-error]])
    ref=np.array([.5,.5])
    sigma=np.array([.25,.75])
    tilted=ref*sigma**TILT
    tilted/=tilted.sum()
    tangent=np.array([-.21,.21])
    coefficient=log(3)/(1-2*error)
    c=float(tangent@np.log(sigma))
    d=float((channel@tangent)[1])
    loss=divergence(tilted,ref)-divergence(channel@tilted,channel@ref)
    assert abs(c-coefficient*d)<1.e-14 and loss>.02
    return dict(bitflip=error,calibration_loss=loss,completion=c,
                measured_area_change=d,signed_response_ratio=coefficient)


if __name__=="__main__":
    results=[challenges(r) for r in (28,60,124,252,508,1020,None)]
    assert results[0]["pooling_loss"]>1.e-5
    assert abs(results[-1]["pooling_loss"])<2.e-13
    assert abs(results[-1]["constant_coefficient_error"])<2.e-8
    output=dict(reference_filling=FILLING,slots=SLOTS,tilt=TILT,
                shell_challenges=results,noisy_binary=noisy_binary())
    path=HERE/"discrimination.json"
    path.write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print(path.name)
    print([(r["reservoir"],r["pooling_loss"],r["constant_coefficient_error"]) for r in results])
