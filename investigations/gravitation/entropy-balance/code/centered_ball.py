"""Independent fixed-volume and entropy measurements for J=A+c |x|^2."""
import json
from itertools import product
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "../emergent-geometry/state-dependence" / "code"))
from bcc_states import E, J0, diagonal, packet_direction, thermal_and_vacuum

RADIUS = 1.0
V0 = 4*np.pi*RADIUS**3/3
I3 = np.eye(3)


def continuum(c):
    def volume(offset):
        return 4*np.pi * quad(lambda r: r*r/(offset+c*r*r)**3, 0, RADIUS)[0]
    offset = brentq(lambda v: volume(v)-V0, .8, 1.2, xtol=2e-15)
    boundary = offset+c*RADIUS**2
    area = 4*np.pi*RADIUS**2/boundary**2
    lapse_integral = 4*np.pi*quad(lambda r:
        r*r*(RADIUS**2-r*r)/(2*RADIUS*(offset+c*r*r)**4), 0, RADIUS)[0]
    return dict(c=c, offset=offset, volume=volume(offset), area=area,
                curvature=24*offset*c, lapse_integral=lapse_integral,
                adjoint_lambda=2*(offset-c*RADIUS**2)/RADIUS)


def integration_points():
    """Tensor quadrature in the coordinate ball; the boundary uses the same directions."""
    radial, rw = leggauss(10)
    cosine, cw = leggauss(12)
    azimuth = 2*np.pi*np.arange(24)/24
    z, phi = np.meshgrid(cosine, azimuth, indexing="ij")
    sine = np.sqrt(1-z*z)
    directions = np.stack([sine*np.cos(phi), sine*np.sin(phi), z], axis=-1).reshape(-1,3)
    solid = np.repeat(cw, len(azimuth))*2*np.pi/len(azimuth)
    r = RADIUS*(radial+1)/2
    points = (r[:,None,None]*directions[None,:,:]).reshape(-1,3)
    weights = np.outer(r*r*rw*RADIUS/2,solid).ravel()
    return points, weights, directions, solid


def gram(points, spacing, c, offset):
    mid = points[:,None,:] + spacing*E[None,:,:]/2
    gains = offset+c*np.sum(mid*mid,axis=2)
    resistance = 1/gains
    projected = resistance[:,:,None]*np.eye(4)[None,:,:]
    projected -= resistance[:,:,None]*resistance[:,None,:]/resistance.sum(axis=1)[:,None,None]
    price = np.einsum("pi,npq->niq", E, projected)/2
    return price@price.transpose(0,2,1)


def rod_integrals(spacing, c, quadrature):
    points, weights, normals, solid = quadrature
    def volume(offset):
        return weights@np.sqrt(np.linalg.det(gram(points,spacing,c,offset)))
    offset = brentq(lambda v: volume(v)-V0, .8, 1.2, xtol=2e-15)
    h = gram(normals*RADIUS, spacing, c, offset)
    cofactor = np.linalg.det(h)[:,None,None]*np.linalg.inv(h)
    element = np.sqrt(np.einsum("ni,nij,nj->n",normals,cofactor,normals))
    return dict(c=c, offset=offset, volume=volume(offset), area=RADIUS**2*(solid@element))


def linear_scalar(spacing, rows):
    """Linearized scalar from differences of the actual price Gram in material coordinates."""
    minus, plus = rows
    def tangent(x):
        p = np.asarray(x).reshape(1,3)
        return ((gram(p,spacing,plus["c"],plus["offset"])-
                 gram(p,spacing,minus["c"],minus["offset"]))/(plus["c"]-minus["c"]))[0]
    def at(x):
        e = .05*I3
        lap_trace = 0.
        divdiv = 0.
        for i in range(3):
            second = (tangent(x+e[i])-2*tangent(x)+tangent(x-e[i]))/.05**2
            lap_trace += np.trace(second)
            for j in range(3):
                if j == i:
                    divdiv += second[i,i]
                else:
                    diagonal = (tangent(x+e[i]+e[j])-tangent(x+e[i]-e[j])-
                                tangent(x-e[i]+e[j])+tangent(x-e[i]-e[j]))/(4*.05**2)
                    divdiv += diagonal[i,j]
        return divdiv-lap_trace
    return [float(at(np.array(p))) for p in [(0,0,0),(.3,-.2,.1),(-.4,.1,.25)]]


def rotor_check(sigma):
    """Use the actual spin-averaged one-hop gain, sqrt(<J_e^2>), on rotor packets at rest."""
    k = np.arange(-int(10*sigma),int(10*sigma)+1)
    coeff = np.exp(-k**2/(4*sigma**2))
    coeff /= np.linalg.norm(coeff)
    c1, c2 = coeff[1:]@coeff[:-1], coeff[2:]@coeff[:-2]
    g = .25
    def squared(z):
        return 1+2*g*c1*z+.5*g*g*(1+c2*(2*z*z-1))
    rows = []
    for v in (.90, 1.0, 1.10):
        phase = np.arccos(brentq(lambda z: squared(z)-v*v, -1, 1))
        state = coeff*np.exp(-1j*k*phase)
        shift1 = np.vdot(state[1:],state[:-1]).real
        shift2 = np.vdot(state[2:],state[:-2]).real
        mean = 1+g*shift1
        measured = np.sqrt(1+2*g*shift1+g*g*(1+shift2)/2)
        probs = abs(state)**2
        rows.append(dict(target=v, measured=measured, mean=mean, phase=phase,
                         link_entropy=-np.sum(xlogy(probs,probs))))
    assert max(abs(r["measured"]-r["target"]) for r in rows) < 5e-13
    return dict(momentum_width=sigma, rows=rows)


def native_station_check(spacing, rows, quadrature):
    """Reconstruct the quadratic flat-reference tangent using only actual BCC star samples."""
    reach = int(np.ceil(1.4*RADIUS/spacing))
    coords = np.array([p for p in product(range(-reach,reach+1),repeat=3)
                       if p[0]%2==p[1]%2==p[2]%2])*spacing
    def monomials(x):
        return np.column_stack([np.ones(len(x)), *x.T,
                                *(x[:,i]*x[:,j] for i in range(3) for j in range(i,3))])
    minus, plus = rows
    values = ((gram(coords,spacing,plus["c"],plus["offset"])-
               gram(coords,spacing,minus["c"],minus["offset"]))/(plus["c"]-minus["c"]))
    train = np.arange(len(coords))%3 != 0
    design = monomials(coords)
    coeff, _, rank, _ = np.linalg.lstsq(design[train],values[train].reshape(-1,9),rcond=None)
    assert rank == 10
    tangent = lambda x: (monomials(x)@coeff).reshape(-1,3,3)
    points, weights, normals, solid = quadrature
    hv = tangent(points)
    hs = tangent(RADIUS*normals)
    volume_slope = .5*(weights@np.trace(hv,axis1=1,axis2=2))
    area_slope = .5*RADIUS**2*(solid@(np.trace(hs,axis1=1,axis2=2) -
                                      np.einsum("ni,nij,nj->n",normals,hs,normals)))
    divdiv = 0.
    lap_trace = 0.
    for block,(i,j) in zip(coeff[4:],((i,j) for i in range(3) for j in range(i,3))):
        matrix = block.reshape(3,3)
        divdiv += 2*matrix[i,j]
        if i==j:
            lap_trace += 2*np.trace(matrix)
    return dict(native_stars=len(coords), holdout_error=np.max(abs(tangent(coords[~train])-values[~train])),
                volume_slope=volume_slope, area_slope=area_slope, scalar_slope=divdiv-lap_trace)


def specimen(period, sigma, entropy_per_crossing, quadrature):
    a = 8 / period
    extent = int(np.ceil(RADIUS/a))
    points = np.array([v for v in product(range(-extent,extent+1),repeat=3)
                       if v[0]%2==v[1]%2==v[2]%2 and np.dot(v,v)*a*a<RADIUS**2])
    region = set(map(tuple,points))
    midpoints = np.array([a*(p+d/2) for p in points for d in np.vstack([E,-E])
                          if tuple(p+d) not in region])
    crossing = len(midpoints)
    cov, _ = thermal_and_vacuum(period,points,1.0)
    vacuum = diagonal(cov)
    direction, _ = packet_direction(points,RADIUS/(a*J0),cov)
    slope = float(np.vdot(vacuum["k"],direction).real)
    dose = 2e-7
    first = diagonal(cov+dose*direction)["entropy"] - vacuum["entropy"]
    second = diagonal(cov+2*dose*direction)["entropy"] - vacuum["entropy"]
    total = crossing*entropy_per_crossing+vacuum["entropy"]
    k = np.arange(-int(10*sigma),int(10*sigma)+1)
    f = np.exp(-k**2/(4*sigma**2))
    f /= np.linalg.norm(f)
    g = .25
    c1, c2 = f[1:]@f[:-1], f[2:]@f[:-2]
    comparisons = []
    for c in (-.02,0.,.02):
        rods = rod_integrals(a,c,quadrature)
        offset = rods["offset"]
        target = offset+c*np.sum(midpoints**2,axis=1)
        # Stable root of the quadratic equation for the physical pulse onset.
        linear = 2*g*c1
        constant = 1+g*g*(1-c2)/2-target**2
        cosine = -2*constant/(linear+np.sqrt(linear**2-4*g*g*c2*constant))
        waves = np.exp(-1j*np.arccos(cosine)[:,None]*k)*f
        probabilities = abs(waves)**2
        bond_entropy = -np.sum(xlogy(probabilities,probabilities))
        comparisons.append(dict(c=c, offset=offset, proper_volume=rods["volume"],area=rods["area"],
                                rotor_entropy=float(bond_entropy),
                                complete_entropy=bond_entropy+vacuum["entropy"]))
    assert max(abs(r["complete_entropy"]-total) for r in comparisons) < 1e-9
    return dict(period=period, spacing=a, sites=len(points), crossing_edges=crossing,
                entropy_per_rotor_bond=entropy_per_crossing, field_entropy=vacuum["entropy"],
                total_initial_entropy=total, fixed_cut_state_comparison=comparisons,
                occupation_range=[min(vacuum["n"]),max(vacuum["n"])],
                packet_entropy_slope=slope, packet_extrapolated_slope=(4*first-second)/(2*dose),
                packet_step=dose)


def main():
    cases = [continuum(c) for c in (-.02,-.01,0.,.01,.02)]
    epsilon = .0001
    quadrature = integration_points()
    rod_cases = []
    for spacing in (.25, .125):
        rows = [rod_integrals(spacing,c,quadrature) for c in (-epsilon,epsilon)]
        area_derivative = (rows[1]["area"]-rows[0]["area"])/(2*epsilon)
        measured = linear_scalar(spacing,rows)
        assert max(abs(v-24) for v in measured) < 2e-5
        assert abs(area_derivative+16*np.pi*RADIUS**4/5) < 1e-5
        rod_cases.append(dict(spacing=spacing, records=rows, area_derivative=area_derivative,
                              scalar_derivative=measured, native_stations=native_station_check(spacing,rows,quadrature)))
    rotors = [rotor_check(s) for s in (4, 8, 16)]
    link_entropy = rotors[0]["rows"][1]["link_entropy"]
    with threadpool_limits(limits=1):
        samples = [specimen(p,4,link_entropy,quadrature) for p in (24,32)]
    out = dict(radius=RADIUS, proper_volume=V0, continuum=cases, finite_rod_controls=rod_cases,
               area_derivative=-16*np.pi*RADIUS**4/5, scalar_derivative=24.,
               reference_lapse_integral=4*np.pi*RADIUS**4/15,
               rotor_calibration=rotors, specimens=samples)
    dest = ROOT/"results"/"centered_ball.json"
    dest.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for row in rod_cases:
        print(row["spacing"],row["area_derivative"],row["scalar_derivative"])
    for s in samples:
        print(s)


if __name__ == "__main__":
    main()
