"""Dressed, half-filled cubic docking ensemble in the controlled large-gap limit."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


def frames(field=0.0):
    closed = np.diag([0., 0., 1.])
    exchange = np.zeros((3, 3))
    exchange[:2, 2] = exchange[2, :2] = 1 / np.sqrt(2)
    ident = np.eye(3)
    a, b = np.kron(closed, ident), np.kron(ident, closed)
    bare = (.35 + field) * a + .55 * b - .4 * np.kron(exchange, ident) - .3 * np.kron(ident, exchange)
    eye = np.eye(9)
    energy = (eye + .30 * b) @ (.70 * eye + .40 * a)
    gain = (eye + .30 * b) @ (eye + .40 * a)
    states, spectra = [], []
    for matrix in (bare, bare + energy):
        ev, vec = eigh(matrix)
        u = vec[:, 0]
        states.append(u * np.sign(u[np.argmax(abs(u))]))
        spectra.append(ev)
    u, w = states
    pa = [float(x @ a @ x) for x in states]
    pb = [float(x @ b @ x) for x in states]
    return dict(overlap=float(u @ w), gain=float((u @ w) * (u @ gain @ w)), pa=pa, pb=pb,
                gap=min(energy[1] - energy[0] for energy in spectra),
                addition_energy=spectra[1][0] - spectra[0][0])


class FluxCube:
    """Antiperiodic twists in a periodic basis. Energies in units t times gain."""
    def __init__(self, length):
        self.L = length
        self.xyz = np.indices((length,) * 3)
        self.eta = [1, (-1.)**self.xyz[0], (-1.)**(self.xyz[0] + self.xyz[1])]
        self.chiral = (-1.)**np.sum(self.xyz, axis=0)
        self.phase = np.exp(1j * np.pi / length)
        self.k = 2 * np.pi * (np.arange(length) + .5) / length
        wave = np.meshgrid(self.k, self.k, self.k, indexing="ij", sparse=True)
        self.abs_h = 2 * np.sqrt(sum(np.cos(x)**2 for x in wave))
        self.inv_kernel = np.fft.ifftn(1 / self.abs_h)

    def hopping(self, field):
        return -sum(sign * (self.phase * np.roll(field, -1, axis=i) +
                            self.phase.conjugate() * np.roll(field, 1, axis=i))
                    for i, sign in enumerate(self.eta))

    def covariance(self, sites):
        diff = sites[:, None, :] - sites[None, :, :]
        matter = .5 * np.eye(len(sites), dtype=complex)
        for axis, sign in enumerate(self.eta):
            dx = np.eye(3, dtype=int)[axis]
            plus = self.inv_kernel[tuple(((diff + dx) % self.L).transpose(2, 0, 1))]
            signs = 1 if axis == 0 else sign[tuple(sites.T)][:, None]
            minus = self.inv_kernel[tuple(((diff - dx) % self.L).transpose(2, 0, 1))]
            matter += .5 * signs * (self.phase * plus + self.phase.conjugate() * minus)
        return matter

    def positive(self, field):
        inverse = np.fft.ifftn(np.fft.fftn(field) / self.abs_h)
        return .5 * (field + self.hopping(inverse))


def region(cube, center, radius):
    distance = np.sqrt(np.sum((cube.xyz - np.array(center)[:, None, None, None])**2, axis=0))
    sites = np.argwhere(distance < radius)
    cov = cube.covariance(sites)
    values, vectors = eigh(cov)
    if values[0] < -1e-11 or values[-1] > 1 + 1e-11:
        raise ValueError("Region covariance violates positivity.")
    def generator(floor):
        numbers = np.clip(values, floor, 1 - floor)
        return (vectors * (np.log1p(-numbers) - np.log(numbers))) @ vectors.conj().T
    return dict(center=center, radius=radius, sites=tuple(sites.T), size=len(sites),
                edge=min(values[0], 1 - values[-1]), K=generator(1e-13), Ktest=generator(1e-11),
                lapse=np.maximum(radius**2 - distance**2, 0) / (2 * radius))


def apply_static_source(cube, regs, site, order):
    # Source +s { |site><site|, h }/2. Measure reference energies throughout.
    # The Laplace representation computes dP_- directly, with normalization fixed by the gap.
    nodes, weights = leggauss(order)
    z = .5 * (1 + nodes)
    slopes = np.zeros((len(regs), 2))
    density = np.zeros_like(cube.abs_h)
    delta_number = np.zeros_like(density)
    for tau, weight in zip(z / (1 - z), .5 * weights / (1 - z)**2):
        def column(power):
            base = np.fft.ifftn(cube.abs_h**power * np.exp(-tau * cube.abs_h))
            return np.roll(base, site, axis=(0, 1, 2))
        unit, inverse, absolute = column(0), column(-1), column(1)
        hx = cube.hopping(unit)
        sign = cube.hopping(inverse)
        xp, xm = .5 * (unit + sign), .5 * (unit - sign)
        yp, ym = .5 * (hx + absolute), .5 * (hx - absolute)
        # h times yp and ym (both columns have energy sign included).
        zp, zm = cube.hopping(yp), cube.hopping(ym)
        delta_number -= weight * (yp * xm.conj() + xp * ym.conj()).real
        density -= .5 * weight * (zp * xm.conj() + 2 * yp * ym.conj() + zm * xp.conj()).real
        for idx, reg in enumerate(regs):
            ids = reg["sites"]
            for probe, label in enumerate(("K", "Ktest")):
                k = reg[label]
                slopes[idx, probe] -= weight * (np.vdot(xm[ids], k @ yp[ids]) +
                                                 np.vdot(ym[ids], k @ xp[ids])).real
    return dict(site=site, max_charge_slope=float(abs(delta_number).max()),
                net_reference_energy=float(density.sum()), regions=[
                    dict(modular=float(row[0]), cutoff_shift=float(row[1]-row[0]),
                         measured_energy_with_lapse=float(np.pi*np.sum(reg["lapse"]*density)),
                         completion_slope=float(-row[0]), fixed_volume_area=0.0, curvature=0.0,
                         absolute_defect=float(abs(row[0])))
                    for row, reg in zip(slopes, regs)])


def packet(cube, regs, center, width, valley):
    delta = cube.xyz - np.array(center)[:, None, None, None]
    phase = np.tensordot(valley, delta, axes=1)
    g = np.exp(-np.sum(delta**2, axis=0) / (4 * width**2) + 1j * phase)
    u = cube.positive(g)
    u /= np.linalg.norm(u)
    v = cube.chiral * u
    energies = (u.conj()*cube.hopping(u) - v.conj()*cube.hopping(v)).real
    rows = []
    for reg in regs:
        ids, k = reg["sites"], reg["K"]
        slope = (np.vdot(u[ids], k @ u[ids]) - np.vdot(v[ids], k @ v[ids])).real
        rows.append(dict(modular=float(slope), measured_energy_with_lapse=float(np.pi*np.sum(reg["lapse"]*energies)),
                         geometric_slope=0.0))
    return dict(energy=float(energies.sum()), charge_slope=float(np.max(abs(abs(u)**2-abs(v)**2))),
                single_particle_peak_density=float(np.max(abs(u)**2)), regions=rows)


def independent_small_cube():
    cube = FluxCube(8)
    dimension = cube.L**3
    basis = np.eye(dimension).reshape((dimension,) + (cube.L,)*3)
    h = np.stack([cube.hopping(v).ravel() for v in basis], axis=1)
    reg = region(cube, [2, 2, 2], 1.6)
    row = apply_static_source(cube, [reg], [2, 2, 1], 40)["regions"][0]["modular"]
    site = np.ravel_multi_index((2, 2, 1), (cube.L,)*3)
    v = np.zeros_like(h)
    v[:, site] += h[:, site]/2
    v[site, :] += h[site, :]/2
    sites = np.ravel_multi_index(reg["sites"], (cube.L,)*3)
    def response(s):
        ev, vec = eigh(h+s*v)
        occupied = vec[sites][:, ev < 0]
        return np.trace(reg["K"] @ (occupied @ occupied.conj().T)).real
    step = .00015
    fd = (response(step)-response(-step))/(2*step)
    if abs(row) < 1e-5 or not np.isclose(row,fd,rtol=1e-6,atol=2e-9):
        raise ValueError(f"Static susceptibility discrepancy: {row}, {fd}")
    return dict(laplace=row, rediagonalized=float(fd))


def run():
    fr = frames()
    fr["d_log_gain_du"] = (np.log(frames(.0001)["gain"]) - np.log(frames(-.0001)["gain"]))/.0002
    p = np.mean(fr["pa"])
    fr["payload_nats_per_face"] = (1-p)*np.log(2)
    fr["eta_in_attempt_units"] = fr["payload_nats_per_face"]*(1-p/2)**2
    cube = FluxCube(32)
    regs = [region(cube,c,r) for c,r in [([15,16,16],3.6),([17,15,16],4.2),([16,17,16],4.6)]]
    source_sites = [[16,16,16], [18,16,16], [20,17,16]]
    runs = [apply_static_source(cube,regs,site,32) for site in source_sites]
    convergence = apply_static_source(cube,regs,source_sites[-1],48)
    momenta = [[np.pi/2+.36,np.pi/2,np.pi/2],[-np.pi/2,np.pi/2+.36,np.pi/2]]
    # Bulk half-filled energy density, computed from the bands of the two native sign patterns.
    kk = np.meshgrid(cube.k,cube.k,cube.k,indexing="ij",sparse=True)
    zero_flux = -2*sum(np.cos(x) for x in kk)
    return dict(frames=fr, length=cube.L, band_ground_energy_per_site={
                "pi_flux":-float(np.mean(cube.abs_h))/2,"zero_flux":float(np.mean(np.minimum(zero_flux,0)))},
                regions=[{key:reg[key] for key in ("center","radius","size","edge")} for reg in regs],
                small_cube_audit=independent_small_cube(), sources=runs, quadrature_control=convergence,
                particle_hole_packets=[packet(cube,regs,[16,16,16],1.15,v) for v in momenta])


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        result=run()
    data=json.dumps(result,indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_name("dirac.json").write_text(data+"\n",encoding="utf-8")
    print(data)
