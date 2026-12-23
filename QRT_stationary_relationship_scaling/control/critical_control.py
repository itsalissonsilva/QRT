"""Number-conserving critical geometry field with an independently read BCC hopping gain."""
from pathlib import Path
import json
import sys
import os

for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from scipy.optimize import brentq
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]/"QRT_operational_relationship_density"/"bands"/"vacuum"))
import slabs


ALPHA = [np.kron(slabs.S1, s) for s in (slabs.S1, slabs.S2, slabs.S3)]
BETA = np.kron(slabs.S3, slabs.IDENTITY)
GAMMA = .25
SPIN_WEIGHT = 1/16


def density_spectrum(n, bare_mass):
    """Spinor covariances on a site and its [111] neighbour, conditional on occupied flavor."""
    t = ((np.arange(n)+.5)/n-.5)*np.pi
    y, z = np.meshgrid(t,t,indexing="ij")
    cube = np.zeros((2,5),complex)
    for x in 2*t:
        product = np.cos(x)*np.cos(y)*np.cos(z)
        d = np.array([np.sin(x)*np.cos(y)*np.cos(z),np.cos(x)*np.sin(y)*np.cos(z),
                      np.cos(x)*np.cos(y)*np.sin(z),bare_mass+.5*(1-product)])
        d /= np.linalg.norm(d,axis=0)[None]
        coeff = np.concatenate((np.ones((1,n,n)),-d),axis=0)/2
        cube[0] += np.mean(coeff,axis=(1,2))/n
        cube[1] += np.mean(coeff*np.exp(1j*(x+y+z))[None],axis=(1,2))/n
    local, offsite = np.einsum("ic,cab->iab",cube,[np.eye(4),*ALPHA,BETA])
    block = np.block([[local,offsite],[offsite.conj().T,local]])
    return np.linalg.eigvalsh(block)


def gain_from_distribution(z, spectrum):
    # Each occupied spatial eigenmode is found in flavor up/down with probabilities (1±z)/2.
    weights = np.array([1.])
    for occupation in spectrum:
        weights = np.convolve(weights,[occupation*(1-z)/2,1-occupation,occupation*(1+z)/2])
    charges = np.arange(-len(spectrum),len(spectrum)+1)
    # Independent on-site Bell spins give the mean Z on two sites the values -1, 0, 1.
    gain = (1+GAMMA*((1-SPIN_WEIGHT)*charges[:,None]/8+
            SPIN_WEIGHT*np.arange(-1,2)[None,:]))
    return np.sqrt(weights @ gain**2 @ np.array([.25,.5,.25]))


def read_gain(z, moments):
    # z is the occupied flavor's expectation of sigma_z.
    trace, trace_squared = moments
    weight = 1-SPIN_WEIGHT
    mean = weight*z*trace/8
    var = weight**2*(trace-z*z*trace_squared)/64 + SPIN_WEIGHT**2/2
    return np.sqrt((1+GAMMA*mean)**2+GAMMA**2*var)


def massive_half_mi(y,z,width,gap,period,mass):
    k = 2*np.pi*(np.arange(period)+.5)/period
    u = np.cos(y)*np.cos(z)
    transverse = np.hypot(np.sin(y)*np.cos(z),np.cos(y)*np.sin(z))
    d = np.column_stack((np.sin(k)*u,np.cos(k)*transverse,mass+.5*(1-u*np.cos(k))))
    projector = (np.eye(2)-np.einsum("ia,ajk->ijk",d/np.linalg.norm(d,axis=1)[:,None],
                                      [slabs.S2,slabs.S1,slabs.S3]))/2
    sites = np.r_[np.arange(width),width+gap+np.arange(width)]
    joint = slabs.restriction(projector,sites)
    return 2*slabs.entropy(joint[:2*width,:2*width])-slabs.entropy(joint)


def information(gap,mass,aspect=1,period_ratio=48,orders=(5,22,12)):
    """Return u² times half-MI/material area, a=1 and slab width=aspect*gap."""
    width = gap*aspect
    if mass == 0:
        return slabs.density(width,length_ratio=period_ratio,orders=orders,gap=gap)/aspect**2
    answer = 0.
    angles, weights = slabs.quadrature(orders[0],0,np.pi/4)
    for phi, wp in zip(angles,weights):
        upper = gap*np.pi/(2*np.cos(phi))
        split = min(7.,upper)
        for lo,hi,order in ((0.,split,orders[1]),(split,upper,orders[2])):
            if lo == hi:
                continue
            radii,wr = slabs.quadrature(order,lo,hi)
            for t,w in zip(radii,wr):
                q = t/gap
                answer += wp*w*t*massive_half_mi(q*np.cos(phi),q*np.sin(phi),width,gap,
                                                 period_ratio*width,mass)
    return float(8*answer/(2*np.pi)**2)


def direct_dressing():
    """Three-site pure-state partial trace, with one itinerant orbital per station."""
    state = np.zeros((8,8,8),complex)
    orbital = [.5,-1/np.sqrt(2),.5]
    for x in np.ndindex(2,2,2):
        for occupied,amp in enumerate(orbital):
            indices = [4*(i==occupied)+3*b for i,b in enumerate(x)]
            state[tuple(indices)] = amp*(-1)**x[occupied]/np.sqrt(8)
    v = state.reshape((2,)*9)
    def S(indices):
        traced = [i for i in range(9) if i not in indices]
        mat = v.transpose([*indices,*traced]).reshape(2**len(indices),-1)
        p = np.linalg.svd(mat,compute_uv=False)**2
        return float(-sum(p[p>1e-14]*np.log(p[p>1e-14])))
    left,right = [0,1,2],[6,7,8]
    full = S(left)+S(right)-S(left+right)
    matter = S([2])+S([8])-S([2,8])
    bit_entropy = lambda p: -p*np.log(p)-(1-p)*np.log(1-p)
    predicted = 2*bit_entropy(.25)-bit_entropy(.5)
    assert abs(full-predicted)<1e-13 and abs(matter)<1e-13
    return dict(total_mi=full,matter_mi=matter,undressed=predicted)


def main():
    results = {}
    for mass in (0.,.12):
        spectrum = density_spectrum(80,mass)
        coarse = density_spectrum(40,mass)
        moments = float(spectrum.sum()), float(spectrum @ spectrum)
        lower = float(coarse.sum()), float(coarse @ coarse)
        assert abs(moments[0]-4)<1e-11
        assert abs(moments[1]-lower[1])<.0001
        for momentum in ((0.,0.),(.11,.03),(.5,.8)):
            error = abs(massive_half_mi(*momentum,5,5,240,0.)-
                        slabs.half_mi(*momentum,5,5,240,original=True))
            assert error < 2e-12
        gains = []
        for target in (.9,1.,1.1):
            z = brentq(lambda z: read_gain(z,moments)-target,-1,1)
            direct = gain_from_distribution(z,spectrum)
            assert abs(direct-target)<1e-12
            gains.append(dict(target=target,polarization=z,measured_gain=read_gain(z,moments),
                              coarse_grid_gain=read_gain(z,lower),full_distribution_gain=direct))
        rows = []
        for eps in (10,20,40):
            for r in gains:
                j = r["target"]
                if mass and j != 1.:
                    continue
                u = round(eps*j)
                cov = information(u,mass)
                rows.append(dict(proper_gap=eps,gain=j,material_gap=u,
                                 scaled=cov,per_material_area=cov/u**2,
                                 per_proper_area=cov*j*j/u**2))
                print(mass,eps,j,cov,flush=True)
        results[str(mass)] = dict(moments=moments,gains=gains,slabs=rows)
    extra = {}
    for u in (8,16):
        extra[str(u)] = dict(width_twice_gap=information(u,0.,aspect=2))
    for u in (9,44):
        extra.setdefault(str(u),{}).update(refined_quadrature=information(u,0.,orders=(7,30,16)),
                                          doubled_period=information(u,0.,period_ratio=96))
    data = dict(units="one material Cartesian step, natural logarithms",masses=results,checks=extra,
                direct_dressing=direct_dressing())
    (ROOT/"results.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf8")


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
