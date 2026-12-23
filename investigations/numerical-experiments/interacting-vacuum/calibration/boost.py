"""Check the massive scalar wedge modular energy on its spacelike Cauchy slice.

The only imported packet data used to prepare the state are its source, envelope
parameters and state norm. Angular form factors below use on-shell momenta.
"""

import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson


HERE = Path(__file__).resolve().parent
EYE = np.eye(3)
X, Y, Z = EYE
RAYS = np.asarray([X, Y, Z, (X+Y)/np.sqrt(2), (X+Z)/np.sqrt(2),
                   (Y+Z)/np.sqrt(2), (X-Z)/np.sqrt(2)])
SOURCES = {label: np.outer(n,n) for label,n in zip(
    ('x','y','z','xy_plus','xz_plus','yz_plus'), RAYS)}
SOURCES['trace'] = EYE / 3
SOURCES['xz_shear'] = (np.outer(X,Z) + np.outer(Z,X)) / 2
SOURCES['mixture'] = .4*SOURCES['x']-.3*SOURCES['y']+.7*SOURCES['xz_shear']+.2*SOURCES['yz_plus']


def halfspace_modes(packet, center, n, omega_order, q_order):
    """Integrate -M00/q^2 times the stress source at each signed normal momentum.

    These are the regular Fourier amplitudes of the spacelike boost charge after
    integrating the whole transverse plane. The unweighted T00 density is -q^2
    times the returned amplitude. The ratio is evaluated algebraically at q=0.
    """
    u, du = leggauss(omega_order)
    v, dv = leggauss(q_order)
    width = packet['half_width']
    qcut = packet['spatial_cutoff']
    omega = (center + width*u)[:,None]
    qabs = qcut*(1+v)/2
    q = np.r_[-qabs,qabs]
    dq = np.tile(dv*qcut/2,2)
    energy = np.hypot(omega, q)
    gamma = energy/omega
    s = omega**2
    r2 = s/4 - packet['mass']**2
    measure = width*du[:,None]*dq*omega/energy*np.sqrt(4*r2/s)/(16*np.pi*(2*np.pi)**2)
    envelope = np.exp(2-1/(1-u**2)[:,None]-1/(1-(q/qcut)**2))

    a = np.cross(n,EYE[np.argmin(abs(n))])
    a /= np.linalg.norm(a)
    b = np.cross(n,a)
    z,dz = leggauss(4)
    phi = np.arange(8)*np.pi/4
    # In pair CM coordinates, relative spatial u is boosted along the normal n.
    # T_ij = 2 r² u'_i u'_j - q² n_i n_j/2 - s delta_ij/2.
    # M00 = -q² (1-4r² z²/s)/2 from the two constituent energies.
    tensor = np.zeros((len(u),len(q),3,3))
    for c, dc in zip(z,dz):
        perp = np.sqrt(1-c*c)*(np.cos(phi)[:,None]*a + np.sin(phi)[:,None]*b)
        boosted = perp+gamma[:,:,None,None]*c*n
        uu = np.einsum('wqai,wqaj->wqij',boosted,boosted)/len(phi)
        tij = 2*r2[:,:,None,None]*uu-q[None,:,None,None]**2*np.outer(n,n)/2-s[:,:,None,None]*EYE/2
        minus_t00_over_q2 = (1-4*r2*c*c/s)/2
        tensor += dc/2 * minus_t00_over_q2[:,:,None,None]*tij
    return q,np.einsum('wq,wqij->qij',measure*envelope,tensor)


def main():
    packet = json.loads((HERE.parent/'pulses'/'packets.json').read_text())
    phases = np.array(packet['phases'])
    factor = 4*np.pi*np.cos(phases)
    omega_order, q_order = packet['orders'][:2]
    per_band = []
    for band in packet['bands']:
        responses = np.array([halfspace_modes(packet,band['center'],n,omega_order,q_order)[1].sum(axis=0)
                              for n in RAYS])
        primary = []
        for src in band['sources']:
            boost = (np.einsum('rij,ij->r',responses,SOURCES[src['source']]) / src['pair_norm'])[:,None]*factor
            null = 2*np.pi*np.array(src['full_plane_flux_and_moment_by_ray'])[:,:,1]
            primary.append({'source':src['source'],'max_abs_difference':float(np.max(abs(boost-null))),
                            'max_abs_boost':float(np.max(abs(boost)))})
        scale = max(r['max_abs_boost'] for r in primary)
        error = max(r['max_abs_difference'] for r in primary)/scale
        assert error < 1.e-10
        per_band.append(dict(center=band['center'],relative_to_largest=error,checks=primary))

    # Direct spatial integration, with independent higher radial quadrature. This
    # route first reconstructs the spacelike energy density and then integrates x T00.
    selected = packet['bands'][1]
    source = next(x for x in selected['sources'] if x['source']=='z')
    q, tensor = halfspace_modes(packet, selected['center'], Z, 48, 64)
    coefficient = np.einsum('qij,ij->q',tensor,SOURCES['z'])/source['pair_norm']
    limit = coefficient.sum()*factor
    archive = 2*np.pi*np.array(source['full_plane_flux_and_moment_by_ray'][2])[:,1]
    epsilon = source['matched_epsilon']
    finite_odd = epsilon/(1+epsilon**2)*(limit[0]-limit[1])/2
    x = np.linspace(0,800,8001)
    profile = np.exp(1j*np.outer(x,q))@(-q**2*coefficient)
    direct = []
    for cutoff in (150,300,500,800):
        z = np.clip(2-2*x/cutoff,0,1)
        taper = z**5*(126-420*z+540*z**2-315*z**3+70*z**4)
        values = [float(4*np.pi*simpson(x*taper*np.real(np.exp(1j*phase)*profile),x=x)) for phase in phases]
        direct.append(dict(cutoff=cutoff,boost=values,max_relative_error=float(np.max(abs(values/limit-1)))))
    assert direct[-1]['max_relative_error'] < 5.e-6
    output = dict(observable='d<right-wedge K>/d(pair amplitude) at zero, hbar=c=1',
                  generator='2 pi integral at t=0 over x dot n>0 of (x dot n) T00 d3x',
                  fixed_order='Minimal canonical scalar T, leading term of the interacting vacuum expansion',
                  normalization='Same normalized packets and quadrature nodes for the Cauchy/horizon comparison',
                  archive_orders=packet['orders'],
                  comparisons=per_band,direct_spatial_check=dict(center=selected['center'],source='z',ray='z',
                  phases=phases.tolist(),fourier_boost=limit.tolist(),archived_null_boost=archive.tolist(),
                  matched_epsilon=epsilon,matched_finite_phase_half_difference=float(finite_odd),
                  relative_change_refining_charge_at_fixed_norm=float(np.max(abs(limit/archive-1))),
                  spatial_integrals=direct))
    (HERE/'boost.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print([b['relative_to_largest'] for b in per_band],limit,direct[-1])


if __name__ == '__main__':
    main()
