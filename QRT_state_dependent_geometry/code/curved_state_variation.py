"""State-only modular susceptibilities on the archived inhomogeneous P32 BCC ball."""
from hashlib import sha256
import json

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from bcc_states import (PREVIOUS, ROOT, contraction, diagonal, divided_log,
                        packet_direction, probes)


def measure():
    source = PREVIOUS/'results'/'P32_T32_R4_A+0.3.npz'
    manifest = json.loads(source.with_suffix('.json').read_text(encoding='utf8'))
    with np.load(source) as data:
        c, k, h, points, w = [data[key] for key in
                              ('C', 'K', 'local_hamiltonian', 'points', 'trace_lapse')]
    np.testing.assert_array_equal(points, manifest['points'])
    np.testing.assert_allclose(w, manifest['trace_lapse'], atol=1e-14, rtol=0)
    base = diagonal(c)
    kernel_error = np.linalg.norm(k-base['k'])/np.linalg.norm(k)
    assert kernel_error < 1e-9
    n, v = base['n'], base['V']
    assert 1e-12 < n.min() < n.max() < 1-1e-12
    w_spinor = np.repeat(w, 4)
    local = np.pi*(w_spinor[:,None]+w_spinor[None,:])*h
    slope = manifest['mean_boundary_slope']
    probes_fixed = probes(points, manifest['R'], .93)
    curvature_weight = divided_log(n) + divided_log(1-n)
    packet, packet_info = packet_direction(points, manifest['R'], c)
    generator = 1j*(h@local-local@h)/(2*np.pi)
    e, u = eigh(generator)
    generator_direction = 1j*(generator@c-c@generator)

    def rotated(t):
        unitary = (u*np.exp(1j*t*e))@u.conj().T
        return unitary@c@unitary.conj().T

    runs = {}
    for name, tangent, state in [
            ('localized_particle_hole', packet, lambda t: c+t*packet),
            ('interior_energy_current', generator_direction, rotated)]:
        dc = (tangent+tangent.conj().T)/2
        coeff = v.conj().T@dc@v
        dk = -v@(curvature_weight*coeff)@v.conj().T
        entropy, geom = contraction(k, dc), contraction(local, dc)
        residual = contraction(k-local, dc)
        unit_residual = contraction(k-local/slope, dc)
        assert abs(entropy-geom-residual)<2e-10
        if name == 'interior_energy_current':
            assert abs(entropy)<1e-9
            expected = 1j*(generator@k-k@generator)
            assert np.linalg.norm(dk-expected)/np.linalg.norm(expected)<2e-7
        relative_scale = max(np.linalg.norm(coeff/np.sqrt(p[:,None]*p[None,:]))
                             for p in (n, 1-n))
        small = min(.0002, .01/relative_scale) if name=='localized_particle_hole' else .0002
        finite = []
        for t in [small, 2*small, .01]:
            changed = state(t)
            new = diagonal(changed)
            ds = new['entropy']-base['entropy']
            fixed = contraction(k,changed-c)
            finite.append(dict(parameter=t, entropy_change=ds, relative_entropy=fixed-ds,
                               one_body_modular_change_fro=float(np.linalg.norm(new['k']-k))))
            assert fixed-ds > -1e-10
        richardson = (2*finite[0]['entropy_change']/small
                       -finite[1]['entropy_change']/(2*small))
        assert abs(richardson-entropy)<5e-4
        runs[name] = dict(dS=entropy, fixed_lapse_matter_energy=geom,
                          residual=residual, unit_slope_lapse_matter_energy=geom/slope,
                          unit_slope_residual=unit_residual, entropy_richardson=richardson,
                          one_body_modular_derivative_fro=float(np.linalg.norm(dk)),
                          projected_modular_derivative_fro=float(np.linalg.norm(
                              probes_fixed.conj().T@dk@probes_fixed)),
                          reference_relative_entropy_hessian=float(np.sum(curvature_weight*abs(coeff)**2)),
                          steps=finite)
    return dict(archive=source.name, archive_sha256=sha256(source.read_bytes()).hexdigest(),
                P=manifest['P'], R=manifest['R'], hopping_amplitude=manifest['A'], sites=len(points),
                trace_lapse_lambda=2/manifest['R'], mean_boundary_slope=slope,
                archived_kernel_relative_check=float(kernel_error),
                vacuum_entropy=base['entropy'], occupation_range=[float(n.min()),float(n.max())],
                packet=packet_info, directions=runs)


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        report = measure()
    dest = ROOT/'results'/'curved_state_variation.json'
    dest.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n',encoding='utf8')
    for name, result in report['directions'].items():
        print(name, {k:result[k] for k in result if k!='steps'}, flush=True)
