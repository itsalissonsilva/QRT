"""Conical determinant, zero-transfer stress bubble and physical split entropy."""
import json
import os
from pathlib import Path
for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.linalg import cholesky, eigvalsh, toeplitz
from scipy.special import ellipk, gammainc, kv, xlogy


BATH_COUNT = 2**20
BATH_MASS = 2.
LIGHT_MASS = 1.
PV_MASS = 512.


def covariant_measure(log_time, physical, order):
    time = np.exp(log_time)
    delta = PV_MASS**2 - physical**2
    return np.exp(-time*physical**2) * gammainc(order, time*delta)/time


def cone_and_bubble(mass, order):
    # This measure equals dt W(t)/t²; cut off smooth exponentially small tails.
    def integrate(fun):
        return quad(fun, -48, 8, epsabs=1.e-9, epsrel=5.e-13, limit=150)[0]
    measure = lambda z: covariant_measure(z, mass, order)
    moment = integrate(measure)
    a, b = mass**2, PV_MASS**2
    analytic = b/2+a*np.log(a/b)-a*a/(2*b)
    if order==4:
        analytic += (a-b)**3/(6*b*b)
    np.testing.assert_allclose(moment, analytic, rtol=1e-13)
    replica_step = .001
    def cone_logz_excess(n):
        # 1/2 for a real determinant, exact two-dimensional cone heat-trace
        # excess and the free transverse heat trace per unit area.
        return integrate(lambda z: (1/n-n)*measure(z)/(96*np.pi))
    coarse=(cone_logz_excess(1-replica_step)-cone_logz_excess(1+replica_step))/(2*replica_step)
    step=replica_step/2
    refined=(cone_logz_excess(1-step)-cone_logz_excess(1+step))/(2*step)
    eta=(4*refined-coarse)/3

    # Compute the physical shear bubble change at finite Euclidean Q² before
    # extracting its slope. The x quadrature is independent of the cone.
    nodes, weights=leggauss(32)
    x=(nodes+1)/2
    def finite_difference(Q2):
        def integrand(z):
            time=np.exp(z)
            quotient=np.expm1(-time*x*(1-x)*Q2)/(time*Q2)
            return measure(z)*np.dot(weights/2, quotient)/(32*np.pi**2)
        return integrate(integrand)
    resolutions=[.4,.2,.1,.05]
    finite=[finite_difference(q) for q in resolutions]
    first=[2*y-x0 for x0,y in zip(finite,finite[1:])]
    first=(4*first[-1]-first[-2])/3
    pole=-2*first
    np.testing.assert_allclose(eta,2*np.pi*pole,rtol=2.e-11)
    return dict(mass=mass,pv_order=order,proper_time_moment=moment,
                replica_q1_area_per_species=eta,euclidean_q_squared=resolutions,
                delta_bubble_over_q_squared=finite,pole_Mpl_squared=pole,
                ratio_eta_to_2pi_Mpl_squared=eta/(2*np.pi*pole))


def mutual_1d(t, cells):
    # Adapted from the previous pulse experiment's covariance calibration.
    # One interval of N sites fills a gap of proper width 1. Its complement
    # is the union of the two half-lines, so I = 2 S_half - S_interval.
    mlat=t/cells
    k=(2/(np.hypot(2,mlat)+mlat))**2
    spacing=np.pi*ellipk(1-k*k)/ellipk(k*k)
    levels=np.arange(1.,2+55/spacing,2.)*spacing
    half=np.sum(levels/np.expm1(levels)-np.log1p(-np.exp(-levels)))
    size=1 << int(np.ceil(np.log2(max(8*cells,32/mlat))))
    freq=np.hypot(mlat,2*np.sin(np.pi*np.arange(1+size//2)/size))
    xx=toeplitz(np.fft.irfft(.5/freq)[:cells])
    pp=toeplitz(np.fft.irfft(.5*freq)[:cells])
    chol=cholesky(xx,lower=True,check_finite=False)
    occupations=np.maximum(np.sqrt(eigvalsh(chol.T@pp@chol,check_finite=False))-.5,0.)
    interval=np.sum((1+occupations)*np.log1p(occupations)-xlogy(occupations,occupations))
    return 2*half-interval


def collar(mass):
    nodes,weights=leggauss(8)
    def density(cells,join=8.):
        bounds=sorted(set([mass,2.,4.,6.,join]))
        total=0.
        for left,right in zip(bounds,bounds[1:]):
            t=(left+right+(right-left)*nodes)/2
            total+=np.dot(weights,[y*mutual_1d(y,cells) for y in t])*(right-left)/(8*np.pi)
        return total+join*kv(1,2*join)/(64*np.pi)
    cells=[32,64,128,256]
    estimate=[density(n) for n in cells]
    extrap=[(4*y-x)/3 for x,y in zip(estimate,estimate[1:])]
    alternative=density(128,7.)
    assert abs(extrap[-1]-extrap[-2]) < 4e-11
    return dict(mass=mass,collar_width=1,interval_cells=cells,raw=estimate,
                extrapolated=extrap,eta_physical_gaussian=extrap[-1],
                tail_join_7_change_at_128=alternative-estimate[2])


def main():
    cones=[cone_and_bubble(m,p) for m in (BATH_MASS,LIGHT_MASS) for p in (3,4)]
    split=[collar(m) for m in (BATH_MASS,LIGHT_MASS)]
    cone=cones[0]["replica_q1_area_per_species"]
    pole=cones[0]["pole_Mpl_squared"]
    physical=split[0]["eta_physical_gaussian"]
    full_cone=BATH_COUNT*cone+cones[2]["replica_q1_area_per_species"]
    full_collar=BATH_COUNT*physical+split[1]["eta_physical_gaussian"]
    out=dict(matter_mass=LIGHT_MASS,bath_mass=BATH_MASS,bath_count=BATH_COUNT,
             pv_mass=PV_MASS,working_pv_order=3,collar_proper_width=1.,species_cones=cones,
             species_split_vacuum=split,eta_cone_leading_N=BATH_COUNT*cone,
             pole_Mpl_squared_leading_N=BATH_COUNT*pole,eta_collar_leading_N=BATH_COUNT*physical,
             eta_collar_over_eta_cone_leading_N=physical/cone,
             eta_cone_gaussian_with_light=full_cone,eta_collar_gaussian_with_light=full_collar)
    Path(__file__).with_name("vacuum.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print({k:v for k,v in out.items() if k.startswith("eta") or k.startswith("pole")})


if __name__=="__main__":
    main()
