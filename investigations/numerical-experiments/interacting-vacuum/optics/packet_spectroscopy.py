"""Transverse lengths from actual probe sideband amplitudes on a normalizable stress packet."""
import json
from pathlib import Path
import sys

import numpy as np

from sidebands import HEAVY, KAPPA, MASS, PROBE, sphere, transverse

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "pulses"))
import packets

PROBE_MOMENTA = (.35, .55, .85, 5.)


def aperture_operators(slice_grid, momentum_ratio, angular_order=12):
    """Input P=(P0,0,0,q). Output per-node screen area operators contracted later with B."""
    unit, weights = sphere(angular_order)
    omega = slice_grid.omega[:, None]
    p0 = slice_grid.P[:, :1]
    q = slice_grid.P[:, 3:4]
    radius = np.sqrt(omega**2/4 - MASS**2)
    relative = radius[:, :, None] * unit[None, :, :]
    pvec = relative.copy()
    pvec[:, :, 2] = q/2 + p0/omega * relative[:, :, 2]
    qvec = -pvec.copy()
    qvec[:, :, 2] += q
    ep = p0/2 + q/omega * relative[:, :, 2]
    eq = p0 - ep
    stress = (-pvec[:, :, :, None]*qvec[:, :, None, :]
              -qvec[:, :, :, None]*pvec[:, :, None, :]
              -omega[:, :, None, None]**2 * np.eye(3)[None, None, :, :]/2)

    def transfer(lvec):
        """Return symmetric transfer Y/kappa and the directly observed crest-frequency shift/kappa."""
        energy = np.sqrt(PROBE**2 + lvec@lvec)
        pdot = ep*energy - pvec@lvec
        qdot = eq*energy - qvec@lvec
        shifts = {}
        for side in (-1, 1):
            numerator_p = pdot * (qdot + side*omega**2/2)
            numerator_q = qdot * (pdot + side*omega**2/2)
            dp = 1 - (PROBE**2+MASS**2+2*side*pdot)/HEAVY**2
            dq = 1 - (PROBE**2+MASS**2+2*side*qdot)/HEAVY**2
            exact = -numerator_p/dp - numerator_q/dq
            local = -numerator_p - numerator_q
            # E(l+bP)^2 - (E(l)+bP0)^2 = -s-2b l.P for a sideband.
            pole = -omega**2 - 2*side*(energy*p0 - lvec[2]*q)
            shifts[side] = (local, exact, exact/(2*pole))
        return np.stack(((shifts[1][0]+shifts[-1][0])/2,
                         (shifts[1][1]+shifts[-1][1])/2,
                         -p0*(shifts[-1][2]-shifts[1][2])))

    rest = transfer(np.zeros(3))
    lapse = np.stack((rest[0]/PROBE**2, rest[1]/PROBE**2, -2*rest[2]/PROBE))
    k = PROBE*momentum_ratio
    energy = np.sqrt(PROBE**2+k**2)
    aperture = np.zeros_like(rest)
    for tangent in np.eye(3)[:2]:
        both = (transfer(k*tangent)+transfer(-k*tangent))/2
        both[2] *= -2*energy
        aperture += (both-lapse*energy**2)/(2*k**2)
    # An actual packet is created by B^ij T_ij. The independent readout only uses
    # the transition vertices, transfer amplitudes, sideband frequencies and clock.
    return np.einsum("w,nwij,cnw->cnij", weights, stress, aperture, optimize=True)


def main():
    x,y,z = np.eye(3)
    rays = dict(x=x, y=y, z=z, xy_plus=(x+y)/np.sqrt(2), xz_plus=(x+z)/np.sqrt(2),
                yz_plus=(y+z)/np.sqrt(2), xz_minus=(x-z)/np.sqrt(2))
    rows = []
    representative_fine_error = None
    for center in (2.6, 3.2, 3.6):
        full_grid = packets.nodes(center)
        grid, _ = packets.wedge_slice(full_grid, np.eye(3)/3, z)
        operators = {k:aperture_operators(grid, k) for k in PROBE_MOMENTA}
        if center == 3.2:
            fine = aperture_operators(grid, .55, angular_order=20)
            representative_fine_error = np.linalg.norm(fine - operators[.55])/np.linalg.norm(fine)
            assert representative_fine_error < 1e-12
        for source, B in packets.sources().items():
            wave = packets.transitions(full_grid, B)
            epsilon = packets.matched_epsilon(wave.energy)
            for name, n in rays.items():
                a,b = transverse(n)
                axes = np.column_stack((a,b,n))
                rotated = axes.T @ B @ axes
                projected, pulse = packets.wedge_slice(full_grid, B, n, wave)
                tangent_metric = np.sum(np.einsum("i,nij,j->n", a,pulse.Q[:,1:,1:],a)
                                        +np.einsum("i,nij,j->n", b,pulse.Q[:,1:,1:],b))/2
                k4 = np.r_[1., n]
                distance = projected.P[:,0] - projected.P[:,1:]@n
                modular = 2*np.pi*np.sum(np.einsum("i,nij,j->n", k4,pulse.T,k4)/distance**2)
                spectral_weights = grid.weight*grid.window/wave.norm
                for radius_ratio, response in operators.items():
                    readouts = np.einsum("n,ij,cnij->c", spectral_weights, rotated, response)
                    for phase in packets.PHASES:
                        factor = 2*np.cos(phase)*epsilon/(1+epsilon**2)
                        rows.append(dict(center=center, source=source, ray=name, momentum_ratio=radius_ratio,
                                         phase=float(phase), epsilon=float(epsilon),
                                         modular=float(factor*modular),
                                         optical_local=float(factor*KAPPA*readouts[0]),
                                         optical_exchange=float(factor*KAPPA*readouts[1]),
                                         optical_crest=float(factor*KAPPA*readouts[2]),
                                         projected_metric=float(factor*KAPPA*tangent_metric)))

    # Use norms over all preparations and rays in a setting so a vanishing channel
    # cannot produce a meaningless fractional error.
    errors = []
    for center in (2.6, 3.2, 3.6):
        for radius_ratio in PROBE_MOMENTA:
            selected = [r for r in rows if r['center']==center and r['momentum_ratio']==radius_ratio]
            expected = np.array([r['projected_metric'] for r in selected])
            relative = {key:float(np.linalg.norm([r[key]-r['projected_metric'] for r in selected]) /
                                  np.linalg.norm(expected)) for key in ('optical_local','optical_exchange','optical_crest')}
            errors.append(dict(center=center, momentum_ratio=radius_ratio, relative=relative))
    assert max(r['relative']['optical_local'] for r in errors)<1e-12
    assert max(r['relative']['optical_exchange'] for r in errors)<.004
    assert max(r['relative']['optical_crest'] for r in errors)<.03
    shear=[r for r in rows if r['source']=='xz_shear' and r['ray'] in ('xz_plus','xz_minus')]
    assert all(r['optical_exchange']*r['modular']<0 and r['optical_crest']*r['modular']<0 for r in shear)
    output = dict(parameters=dict(angular_order=12,mass=MASS,probe=PROBE,mediator=HEAVY,kappa=KAPPA),
                  finer_angular_relative_difference=float(representative_fine_error),
                  errors=errors,readouts=rows)
    (ROOT/'packet_spectroscopy.json').write_text(json.dumps(output, indent=2)+'\n',encoding='utf-8')
    print('maximum relative errors', {key:max(r['relative'][key] for r in errors) for key in errors[0]['relative']})
    print('representative shear', next(r for r in shear if r['center']==3.2 and r['momentum_ratio']==.55))


if __name__ == '__main__':
    main()
