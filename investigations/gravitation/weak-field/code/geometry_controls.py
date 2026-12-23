"""Checks of the resource geometry and a calibrated, independent propagation probe.

Only prescribed uniform fields and smooth cosines are used. This routine never
imports a principal-source preparation or a matter-to-geometry response.
"""
from pathlib import Path
import argparse
import json
from time import perf_counter

import numpy as np
from scipy.optimize import brentq

from geometry import AXES, edge_lengths, face_areas, geometry, ramsey_potential


def cosine_checks():
    rows = []
    length = 12.0
    amplitude = 1e-4
    nu = 0.25
    for cells in (12, 24, 48):
        a = length/cells
        coords = np.indices((cells,)*3)
        for name, direction in (("axis", (1, 0, 0)), ("face diagonal", (1, 1, 0)),
                                ("body diagonal", (1, 1, 1)), ("reflected", (1, -1, 0))):
            phase = np.einsum("i,ixyz->xyz", direction, coords)*(2*np.pi/cells)
            s = amplitude*np.cos(phase)
            exact = -4*nu*amplitude*np.cos(phase)*(2*np.pi/length)**2*np.dot(direction,direction)
            front = geometry(s, a, nu)
            back = geometry(-s, a, nu)
            linear = (front["R"]-back["R"])/2
            # The exact response at zero amplitude has errors O(amplitude**2) in this difference.
            err = np.linalg.norm(linear-exact)/np.linalg.norm(exact)
            rows.append({"direction": name, "cells": cells, "a":a, "relative_R_error":float(err)})
    for name in {r["direction"] for r in rows}:
        errors = [r["relative_R_error"] for r in rows if r["direction"]==name]
        assert all(y<x/3.5 for x,y in zip(errors[:-1],errors[1:])), (name, errors)
    return rows


def flat_and_uniform():
    cells=12
    const=np.ones((cells,)*3)
    a=0.8
    nu=.25
    rows=[]
    for s0 in (0., .12):
        s=const*s0
        length=a/(1+nu*s0)
        start=perf_counter()
        res=geometry(s,a,nu)
        run_time=perf_counter()-start
        edges=edge_lengths(s,a,nu)
        for step, field in edges.items():
            assert np.max(abs(field-length*np.sqrt(sum(step))))<1e-14
        for axis in AXES:
            area=face_areas(edges,axis)[0,0,0]
            assert abs(area-length**2)<1e-13
        assert np.max(abs(res["R"]))<1e-12/a**2
        assert np.max(abs(res["volume"]-length**3))<1e-13
        rows.append({"s":s0,"max_abs_R":float(np.max(abs(res["R"]))),"vertex_volume":float(res["volume"].mean()),
                     "psi_rods":float(res["psi"].mean()),"axis_face_area":float(area),
                     "elapsed_seconds":round(run_time,3)})
    alt=geometry(0.*const, a,nu,protocol="double")
    alt_l=edge_lengths(0.*const,a,nu,protocol="double")
    return rows, {"flat_R_times_a2":float(alt["R"].mean()*a*a),
                  "face_diagonal_over_axial":float(alt_l[1,1,0][0,0,0]/alt_l[1,0,0][0,0,0]),
                  "body_diagonal_over_axial":float(alt_l[1,1,1][0,0,0]/alt_l[1,0,0][0,0,0])}


def probe_packet():
    """Exact one-particle evolution on the positive x-chirality branch, ky=kz=0."""
    cells=512
    x=np.arange(cells)
    x0=128
    k0=.18
    width=13.
    distance=48.
    k=2*np.pi*np.fft.fftfreq(cells)
    packet=np.exp(-(x-x0)**2/(4*width**2)+1j*k0*(x-x0))
    packet/=np.linalg.norm(packet)
    spectrum=np.fft.fft(packet,norm="ortho")
    energies=np.sin(k)   # c=a=1
    velocities=np.cos(k)
    expected=float(np.abs(spectrum)**2 @ velocities)
    def displacement(t):
        wave=np.fft.ifft(spectrum*np.exp(-1j*energies*t),norm="ortho")
        return float(np.dot(abs(wave)**2,x)-x0)
    arrival=brentq(lambda t: displacement(t)-distance,0.,2*distance)
    assert abs(distance/arrival-expected)<1e-10
    comparisons=[]
    for ka in (.05,.24):
        for d in (1,2,3):
            # Derivative measured from two nearby positive-band energies.
            def energy(p):
                return np.sqrt(d)*abs(np.sin(p/np.sqrt(d)))
            dk=1e-6
            v=(energy(ka+dk)-energy(ka-dk))/(2*dk)
            assert abs(v-np.cos(ka/np.sqrt(d)))<3e-10
            comparisons.append({"ka":ka,"direction_components":d,"group_speed_over_c":float(v)})
    return {"a":1,"c":1,"cells":cells,"nominal_ka":k0,"width_sites":width,"distance":distance,
            "centroid_arrival":arrival,"wavepacket_speed":expected,"clock_reference_gap":1,
            "group_speeds":comparisons}


def ramsey_centroid():
    """Independent spectral sum including sidebands for a single prescribed oscillator."""
    levels=32
    lower=np.diag(np.sqrt(np.arange(1,levels)),1)
    position=(lower+lower.T)/np.sqrt(2)
    x,u=np.linalg.eigh(position)
    oscillator=np.diag(np.arange(levels)+0.5)
    rows=[]
    for center in (0.0,0.13,-0.27):
        # Oscillator basis is centered at the trap minimum; the clock uses physical X.
        sine=(u*np.sin(x+center))@u.T
        excited=oscillator+np.eye(levels)+.25*sine
        energies,states=np.linalg.eigh(excited)
        weights=abs(states[0,:])**2
        frequencies=energies-.5
        observed=float(weights@frequencies)
        s=np.exp(-.25)*np.sin(center)
        assert abs(observed-1-ramsey_potential(s))<1e-12
        rows.append({"prescribed_trap_center":center,"sin_X_mean":float(s),
                     "centroid_frequency":observed,"dominant_frequency":float(frequencies[np.argmax(weights)]),
                     "summed_sideband_weight":float(1-np.max(weights))})
    return rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    flat,alternative=flat_and_uniform()
    result={"flat_and_uniform":flat,"two_attempt_service":alternative,
            "prescribed_curvature":cosine_checks(),"propagation":probe_packet(),
            "ramsey_clock_calibration":ramsey_centroid()}
    out=json.dumps(result,indent=2,allow_nan=False)+"\n"
    if args.output is None:
        print(out,end="")
    else:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(out,encoding="utf-8")
        print(args.output)


if __name__=="__main__":
    main()

