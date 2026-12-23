"""Coherent contact test using the angular modes of a half-filled hopping vacuum."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal, matmul_toeplitz
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


def binary_entropy(p):
    return -xlogy(p,p)-xlogy(1-p,1-p)


def angular_modes(half, speed=2.):
    # Measured bandwidth sets hopping = speed/2. Rapidity is normalized by speed.
    length = 2*half
    bonds = (length/(2*np.pi))*np.sin(2*np.pi*np.arange(1,half)/length)
    energies, wave = eigh_tridiagonal(np.zeros(half), -(.5*speed)*bonds/speed,
                                      select="v", select_range=(0.,.72))
    index = np.arange(half)
    def kernel(delta):
        # Filled antiperiodic momenta |k| < pi/2, signed wrap in the cross block.
        return .5*np.sinc(delta/2)/np.sinc(delta/length)
    right = (kernel(index),kernel(-index))
    cross = (kernel(half+index),kernel(half-index))
    rows = []
    for b, u in zip(energies,wave.T):
        cu=matmul_toeplitz(right,u)
        p = float(u@cu)
        partner = matmul_toeplitz(cross,u)/np.sqrt(p*(1-p))
        left_p = float(partner@matmul_toeplitz(right,partner))
        left_energy = -np.sum(bonds*partner[1:]*partner[:-1])
        mod = np.log((1-p)/p)
        rows.append(dict(b=b,p=p,modular_cost=mod,rapidity_ratio=mod/b,
                         covariance_eigen_error=float(np.linalg.norm(cu-p*u)),
                         partner_norm_error=abs(np.linalg.norm(partner)-1),
                         partner_occupation=left_p,partner_boost=left_energy))
        assert abs(left_energy+b)<2e-8 and abs(left_p+p-1)<2e-8
    return rows


def faces():
    core = ("0124","0134","0234","1245")
    counts = []
    for last in ("0123","0125","1456"):
        incidence = Counter(f for tet in (*core,last) for f in combinations(tet,3))
        assert max(incidence.values())==2
        counts.append(sum(v==1 for v in incidence.values()))
    return np.array(counts)


def prep(n, total, p, bias, rates, amplitude, cap=1, extra_weight=1.):
    # Ground state of the unbiased graph of allowed assembly moves plus a local bias.
    grad = np.diff(np.eye(len(n)),axis=0)
    h = grad.T@np.diag(rates)@grad+np.diag(amplitude*bias)
    raw = np.linalg.eigh(h)[1][:,0]**2
    accept = (p if cap else 1-p)*extra_weight
    weights = raw*accept**(total-n)
    success = weights.sum()
    prob = weights/success
    return prob, success


def experiment(n, total, p, b, bias, rates, area, cap=1, extra_weight=1.):
    def read(s):
        prob, success = prep(n,total,p,bias,rates,s,cap,extra_weight)
        count = prob@n
        right = count*p+(total-count)*cap
        return np.array([count,area*count, -np.sum(xlogy(prob,prob))+count*binary_entropy(p),
                         b*right, b*(total-right),success])
    step = 3e-5
    base = read(0)
    slope = (read(step)-read(-step))/(2*step)
    assert abs(slope[3]+slope[4])<3e-9
    return dict(mean_faces=base[0],area=base[1],flat_or_branch_completion=-base[2],
                success=base[5],face_slope=slope[0],area_slope=slope[1],
                completion_slope=-slope[2],interior_slope=slope[3],outward_slope=slope[4],
                eta_measured=-slope[2]/slope[1],entropy_charge_ratio=-slope[2]/slope[4])


def run():
    scales = {}
    for half in (16,32,64,128,256,512,1024,4096,16384):
        scales[str(2*half)] = angular_modes(half)
    # Frequency is set in rapidity units, rather than following the lowest
    # angular level all the way to zero as the regulator is removed.
    frequency_checks = {
        str(target): {size:min(modes,key=lambda m:abs(m["b"]-target)) for size,modes in scales.items()}
        for target in (.10,.30)}
    selected = frequency_checks["0.1"]["512"]
    p,b = selected["p"],selected["b"]
    # Single terminal use carries one asymptotic logical qubit in a reset service.
    pair_length = 2.
    face_area = np.sqrt(3)*(3*pair_length)**2/4
    flat = experiment(np.array([0,1]),1,p,b,np.array([0,1]),[1.],face_area)
    eta = flat["eta_measured"]
    n = faces()
    held = []
    for rates in ([1.,1.],[.55,1.75]):
        for bias in ([0,1,0],[0,0,1]):
            row = experiment(n,20,p,b,np.array(bias),rates,face_area)
            row.update(rates=rates,bias=bias,
                       geometric_defect=row["completion_slope"]-eta*row["area_slope"])
            assert abs(row["geometric_defect"])<1e-8
            held.append(row)
    controls = {}
    for name,cap,eff in [("particle",1,1.),("hole",0,1.),("imperfect_herald",1,.76)]:
        controls[name] = experiment(n,20,p,b,np.array([0,1,0]),[1.,1.],face_area,cap,eff)
    # A within-pair rotation is a permitted number-conserving physical operation.
    # theta increases the |1,0> probability in an open pair from p to sin(theta)^2.
    controls["rotate_one_always_open_pair"] = dict(area_slope=0.,
        completion_slope=-np.log((1-p)/p)*2*np.sqrt(p*(1-p)),
        outward_slope=-b*2*np.sqrt(p*(1-p)))
    other=frequency_checks["0.3"]["512"]
    p2,b2=other["p"],other["b"]
    # A unitary rotates the |10>,|01> right-word amplitudes along with
    # their complementary left words. Both outcomes have one right particle.
    swap_slope=2*np.sqrt(p*(1-p2)*(1-p)*p2)
    charge_slope=(b2-b)*swap_slope
    entropy_slope=(other["modular_cost"]-selected["modular_cost"])*swap_slope
    double_port=dict(frequencies=[b,b2],occupations=[p,p2],cap_probability=p*p2,
                     eta_conditional=(selected["modular_cost"]*(1-p)+other["modular_cost"]*(1-p2))/face_area,
                     outward_charge_per_face=b*(1-p)+b2*(1-p2),
                     fixed_number_word_rotation=dict(right_number_slope=0.,right_boost_slope=charge_slope,
                         right_entropy_slope=entropy_slope,ratio=entropy_slope/charge_slope))
    speed_check = angular_modes(128,1.44)[0]
    return dict(angular_spectra=scales,frequency_checks=frequency_checks,selected=selected,speed_control=speed_check,
                exposed_faces=n.tolist(),calibrated_face_area=face_area,
                simplex_volume=(3*pair_length)**3/(6*np.sqrt(2)),
                flat_calibration=flat,held_out=held,controls=controls,two_mode_port=double_port)


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--write",action="store_true")
    with threadpool_limits(limits=1):
        out=json.dumps(run(),indent=2,allow_nan=False)
    if cli.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(out+"\n",encoding="utf-8")
    print(out)
