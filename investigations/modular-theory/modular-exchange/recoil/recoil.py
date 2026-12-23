"""Autonomous first variation with physical endpoint-rotor traces on one BCC component."""
from collections import defaultdict
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/"../emergent-geometry/common-state-sector"/"code"))
from controller import PORTS, one_edge

A = .25
LENGTH = 16
INERTIA = 4.
PORT = tuple(PORTS[0])
X = (1,1,1)
Y = (2,2,2)
Z = (6,0,0)
FOCAL = (X, PORT)
BLOCKS = {tuple(p):one_edge(p)/A for p in PORTS}
P, Q = .2, .3


def plus(x, d):
    return tuple((int(i+j)+LENGTH//2)%LENGTH-LENGTH//2 for i,j in zip(x,d))


def amplitude(edge):
    x, direction = edge
    midpoint = ((x[0]+direction[0]/2+LENGTH/2)%LENGTH-LENGTH/2)*A
    return float(np.clip(.48*midpoint,-1,1))


def rotor_step(rotors, edge, change):
    updated = dict(rotors)
    updated[edge] = updated.get(edge,0)+change
    return tuple(sorted((e,k) for e,k in updated.items() if k))


def hamiltonian(state, coupling):
    # The Y-sector at site y uses the lower end of the oriented Wilson block.
    # A singly occupied state has no contribution from edges away from that site.
    out = defaultdict(complex)
    for (rotors, site, spin), coefficient in state.items():
        out[rotors,site,spin] += sum(k*k for e,k in rotors)*coefficient/(2*INERTIA)
        for port, matrix in BLOCKS.items():
            for reverse in (False,True):
                start = plus(site, tuple(-i for i in port)) if reverse else site
                stop = plus(start,port)
                edge = (start,port)
                column = matrix[:,spin+4*reverse]
                actions = [(rotors,1.)]
                u = amplitude(edge)
                if coupling*u:
                    actions += [(rotor_step(rotors,edge,s),coupling*u/2) for s in (-1,1)]
                for r, weight in actions:
                    for j in np.flatnonzero(column):
                        out[r,start if j<4 else stop,int(j%4)] += coefficient*weight*column[j]
    return {k:v for k,v in out.items() if abs(v)>1e-16}


def membership(site):
    # Every rod gain is between 1 and sqrt(1+g^2/2), so the following
    # material thresholds select the same stations as the proper thresholds.
    r = np.linalg.norm(site)
    return dict(x=1.1<r<2.1, y=3.1<r<4.1, d=r<2.6)


def split(label, region, full):
    rotors,site,spin = label
    allowed = lambda x:any(membership(x)[i] for i in region)
    inside, outside = [], []
    for (start,direction), k in rotors:
        for e,position in enumerate((start,plus(start,direction))):
            (inside if full and allowed(position) else outside).append(
                (start,direction,e, k if e else -k))
    a,b = (site,spin),()
    if not allowed(site):
        a,b = b,a
    return (tuple(inside),a),(tuple(outside),b)


def matrix(labels, coeff, tang, region, full):
    entries = [split(g,region,full) for g in labels]
    rows = {p:i for i,p in enumerate(dict.fromkeys(p for p,q in entries))}
    cols = {q:i for i,q in enumerate(dict.fromkeys(q for p,q in entries))}
    c = np.zeros((len(rows),len(cols)),complex)
    v = np.zeros_like(c)
    for g,(a,b) in zip(labels,entries):
        c[rows[a],cols[b]] += coeff.get(g,0.)
        v[rows[a],cols[b]] += tang.get(g,0.)
    return c,v


def entropy(weights):
    p = np.maximum(weights,0)
    return float(-np.sum(xlogy(p,p)))


def observe(c,v):
    rho = c@c.conj().T
    slope = v@c.conj().T+c@v.conj().T
    p,u = np.linalg.eigh(rho)
    diag = np.diag(u.conj().T@slope@u).real
    supported = p>1e-14
    assert np.max(np.abs(diag[~supported]),initial=0.)<1e-12
    paired = -float(np.dot(np.log(p[supported]),diag[supported]))
    def finite(h):
        w = c+h*v
        values = np.linalg.svd(w/np.linalg.norm(w),compute_uv=False)
        return entropy(values**2)
    checks = [(finite(h)-finite(-h))/(2*h) for h in (.001,.00025,.0000625)]
    assert abs(checks[-1]-paired)<2e-6,(checks,paired)
    return dict(entropy=entropy(p),slope=paired,tangent_vector_checks=checks)


def one(coupling, phase_sign):
    coeff = {((),X,0):np.sqrt(P),(((FOCAL,1),),Y,0):phase_sign*1j*np.sqrt(Q),
             ((),Z,0):np.sqrt(1-P-Q)}
    derivative = {g:-1j*v for g,v in hamiltonian(coeff,coupling).items()}
    # Remove the single common dynamical phase for the finite-difference control.
    energy = sum(coeff[g].conjugate()*1j*derivative.get(g,0) for g in coeff)
    assert abs(energy.imag)<1e-14
    for g,v in coeff.items():
        derivative[g] = derivative.get(g,0.)+1j*energy.real*v
    labels = sorted(set(coeff)|set(derivative))
    cuts = [("D","d",False),("X","x",True),("Y","y",True),("XY","xy",True),
            ("m","x",False),("n","y",False),("mn","xy",False)]
    table = {key:observe(*matrix(labels,coeff,derivative,region,full)) for key,region,full in cuts}
    s = {key:value["slope"] for key,value in table.items()}
    e = (s["X"]+s["Y"]-s["XY"]-s["m"]-s["n"]+s["mn"])/2
    omitted = s["Y"]+s["XY"]-s["X"]
    matter_mi = s["m"]+s["n"]-s["mn"]
    j = s["D"]+s["Y"]
    loss = (omitted+matter_mi)/2
    # All three basis branches have distinct matter positions. The initial
    # rotor marginal is diagonal in k, so every f(C) rate under H is zero.
    # A separate time-tangent contraction checks the two-site pricing moments.
    rods = []
    for edge in [FOCAL, (plus(Y,tuple(-i for i in tuple(PORTS[1]))),tuple(PORTS[1]))]:
        def shifted_pairing(offset):
            return sum(np.conj(v)*derivative.get((rotor_step(rot,edge,offset),st,sp),0.)
                       for (rot,st,sp),v in coeff.items())
        c1 = (shifted_pairing(1)+shifted_pairing(-1)).real
        c2 = (shifted_pairing(2)+shifted_pairing(-2)).real/2 + shifted_pairing(0).real
        u = amplitude(edge)
        rods.append(dict(amplitude=u,rms=np.sqrt(1+(coupling*u)**2/2),
                         rms_squared_slope=2*coupling*u*c1+(coupling*u)**2*c2))
    assert max(abs(r["rms_squared_slope"]) for r in rods)<1e-13
    z = float(np.real(coeff[((),X,0)].conj()*derivative[((),X,0)]))*2
    exact = -phase_sign*coupling*amplitude(FOCAL)*np.sqrt(P*Q)/(16*A)
    np.testing.assert_allclose(z,exact,atol=1e-14)
    expected = np.array([np.log((1-P)/P),np.log(Q/P),-np.log((1-Q)/Q),0,
                         np.log((1-P)/P),-np.log((1-Q)/Q),np.log(Q/P)])*z
    np.testing.assert_allclose(list(s.values()),expected,atol=2e-13)
    np.testing.assert_allclose(j-loss-e,s["D"],atol=1e-13)
    return dict(coupling=coupling,phase_sign=phase_sign,initial_energy=energy.real,
                rotor_momentum_slope=-z,probability_current_into_inner=z,
                initially_occupied_basis_states=len(coeff),nonzero_tangent_entries=len(derivative),
                rods=rods,cuts=table,omitted_MI_slope=omitted,matter_MI_slope=matter_mi,
                J=j,L=loss,R=e,defect=j-loss-e,area_slope=0,proper_volume_slope=0)


def main():
    with threadpool_limits(limits=1):
        rows = [one(.25,-1),one(.25,1),one(0.,-1)]
    # Minimum distance from any station to a mask threshold over the full
    # allowed range of local rod lengths, before any entropy is consulted.
    radii = sorted(set(np.linalg.norm(x) for x in product(range(-6,7),repeat=3)
                       if x[0]%2==x[1]%2==x[2]%2))
    gain_max = np.sqrt(1+.25**2/2)
    thresholds = [1.1,2.1,2.6,3.1,4.1]
    margin = min(min(abs(r-t),abs(r/gain_max-t)) for t in thresholds for r in radii)
    assert all((r-t)*(r/gain_max-t)>0 for r in radii for t in thresholds)
    output = dict(material_spacing=A,period_in_lattice_units=LENGTH,inertia=INERTIA,
                  thresholds_in_spacing_units=thresholds,minimum_mask_clearance_in_units_of_a=margin,
                  inner_site=list(X),outer_site=list(Y),omitted_site=list(Z),runs=rows)
    (HERE/"results.json").write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print([(r["J"],r["L"],r["R"],r["defect"]) for r in rows])


if __name__=="__main__":
    main()
