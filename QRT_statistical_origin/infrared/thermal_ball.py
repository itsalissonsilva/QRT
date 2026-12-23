"""Virtual Gibbs response on the operational Dirac algebra of the occupied BCC model."""
import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.special import expit, roots_legendre
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
SX = np.array([[0, 1], [1, 0]])
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.diag([1, -1])
ALPHA = np.array([np.kron(SX, pauli) for pauli in (SX, SY, SZ)])
BETA = np.kron(SZ, np.eye(2))
GAMMA = np.array([*ALPHA, BETA])
THETA = .5
FLAVORS = 2
CELL = 4.
I4 = 7*np.pi**2/240
CONTINUUM = FLAVORS*14*np.pi**4*THETA**4/225


def band(x, y, z):
    cx, cy, cz = np.cos(x), np.cos(y), np.cos(z)
    return np.array([-np.sin(x)*cy*cz, -cx*np.sin(y)*cz,
                     -cx*cy*np.sin(z), .5*(1-cx*cy*cz)])


def thermal_integrals(temp, order=36):
    """BCC primitive momentum integral; exploit reflection to keep one octant."""
    nodes, weights = roots_legendre(order)
    def grid(limit):
        edges = [0, min(12*temp, limit/2), limit]
        points = np.concatenate([(b+a)/2 + (b-a)*nodes/2 for a,b in zip(edges,edges[1:])])
        measure = np.concatenate([(b-a)*weights/2 for a,b in zip(edges,edges[1:])])
        return points, measure
    x, wx = grid(np.pi)
    y, wy = grid(np.pi/2)
    h = band(x[:,None,None], y[None,:,None], y[None,None,:])
    energy = np.linalg.norm(h,axis=0)
    occupancy = expit(-energy/temp)
    measure = (8/(2*np.pi)**3)*wx[:,None,None]*wy[None,:,None]*wy[None,None,:]
    density = 4*np.sum(measure*energy*occupancy)
    # Coefficients of beta at zero separation, and imaginary alpha_x between
    # stations separated by (1,1,1). The phases must respect BCC parity.
    d_beta = CELL*np.sum(measure*(h[3]/energy)*occupancy)
    phase = np.sin(x[:,None,None])*np.cos(y[None,:,None])*np.cos(y[None,None,:])
    d_x = CELL*np.sum(measure*phase*h[0]/energy*occupancy)
    return dict(T=temp, bare_energy_density=density, density_per_T4=density/temp**4,
                center_beta_per_T4=d_beta/temp**4, neighbor_i_alpha_per_T4=d_x/temp**4)


def vacuum_kernel(period):
    mesh = 2*np.pi*np.arange(period)/period
    h = band((mesh+np.pi/period)[:,None,None],mesh[None,:,None],mesh[None,None,:])
    h /= np.linalg.norm(h,axis=0)
    return -.5*np.fft.ifftn(h,axes=(1,2,3))


def ball(kernel, radius):
    period = kernel.shape[1]
    extent = int(np.ceil(radius))
    sites = np.array([p for p in product(range(-extent,extent+1),repeat=3)
                      if p[0]%2==p[1]%2==p[2]%2 and sum(i*i for i in p)<radius**2])
    d = sites[:,None,:]-sites[None,:,:]
    ix = tuple(np.moveaxis(d%period, -1, 0))
    block = kernel[(slice(None),*ix)]*np.exp(1j*np.pi*d[:,:,0]/period)
    cov = np.einsum("aij,ast->isjt",block,GAMMA).reshape(4*len(sites),-1)
    cov += .5*np.eye(len(cov))
    e, u = eigh(cov, driver="evd")
    assert e.min()>-2e-13 and e.max()<1+2e-13
    vectors = u.reshape(len(sites),4,-1)
    constant = vectors.sum(axis=0)
    # Analytic derivative of the local thermal covariance at T=0 in an
    # infinite system. Position differences make it a low-rank matrix.
    beta = (constant.conj()*(BETA@constant)).sum(axis=0).real/4
    coords = np.einsum("ia,isn->asn",sites,vectors)
    derivative = beta.astype(complex)
    for axis in range(3):
        cross = (coords[axis].conj()*(ALPHA[axis]@constant)).sum(axis=0)
        derivative += (-1j/3)*(cross-cross.conj())
    thermal = CELL*I4*(THETA/radius)**4*derivative.real
    outcomes = []
    for floor in [1e-10,1e-12,1e-14]:
        constrained = np.clip(e,floor,1-floor)
        logs = np.log1p(-constrained)-np.log(constrained)
        outcomes.append(float(FLAVORS*logs@thermal))
    return dict(radius=radius,stations=len(sites),period=period,
                min_occupation=float(e[0]),max_occupation=float(e[-1]),
                log_floor_checks=outcomes,absolute_modular_derivative=outcomes[1],
                continuum_limit=CONTINUUM)


def run(quick=False):
    rows=[]
    with threadpool_limits(limits=1):
        for n in ([48] if quick else [48,80]):
            kernel=vacuum_kernel(n)
            for radius in ([3.5,4.5] if quick else [2.5,3.5,4.5,5.5,6.5,7.5]):
                rows.append(ball(kernel,radius))
                print(n,radius,rows[-1]["absolute_modular_derivative"],flush=True)
        thermal=[thermal_integrals(t) for t in [.05,.025,.0125,.00625]]
    np.testing.assert_allclose(thermal[-1]["density_per_T4"],4*I4,rtol=.003)
    np.testing.assert_allclose(thermal[-1]["center_beta_per_T4"],CELL*I4/4,rtol=.004)
    np.testing.assert_allclose(thermal[-1]["neighbor_i_alpha_per_T4"],-CELL*I4/3,rtol=.004)
    result=dict(temperature_scale=THETA,dirac_flavors=FLAVORS,continuum_limit=CONTINUUM,
                zero_curvature_area_derivative=0.,thermal_band_integrals=thermal,
                band_T4_limits=[4*I4,CELL*I4/4,-CELL*I4/3],balls=rows)
    if quick:
        known=json.loads((HERE/"thermal.json").read_text(encoding="utf-8"))
        for row in rows:
            ref=next(r for r in known["balls"] if r["period"]==row["period"] and r["radius"]==row["radius"])
            np.testing.assert_allclose(row["log_floor_checks"],ref["log_floor_checks"],atol=3e-10)
    else:
        (HERE/"thermal.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--quick",action="store_true")
    run(parser.parse_args().quick)
