"""Energy and price derivatives on a single native temporal orbit in the ordered quadratic theory."""
import json
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits


PORT = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
SITE_VOLUME = 4.0
G = 0.25
J = 1 + G
WILSON = 0.5


def inner(a, b):
    return np.einsum("ij,ij->i", a, b)


def band(phase):
    return np.column_stack((-np.sin(phase) @ PORT / 4,
                            WILSON * (1 - np.cos(phase).mean(axis=1))))


def quadrature(n):
    # Primitive reciprocal coordinates. Midpoints integrate the infinite-volume
    # Brillouin torus and avoid choosing a vacuum for the uniform angular mode.
    t = 2 * np.pi * ((np.arange(n) + .5) / n - .5)
    p = np.stack(np.meshgrid(t, t, t, indexing="ij"), axis=-1).reshape(-1, 3)
    return np.column_stack((p, -p.sum(axis=1)))


def responses(phase, q, stiffness, inertia, include_static=False):
    shift = q * PORT[:, 0]
    weight = np.cos(shift / 2)
    d = 2 * np.sin(phase / 2)
    other = 2 * np.sin((shift - phase) / 2)
    wa = np.sqrt(stiffness / inertia * inner(d, d))
    wb = np.sqrt(stiffness / inertia * inner(other, other))
    root = np.sqrt(wa * wb)
    potential = inner(d * weight, other)
    energy_vertex = -(root + (stiffness / inertia) * potential / root) / 2
    price_vertex = potential / (8 * inertia * root)
    phonon = np.mean((wa + wb) * energy_vertex**2)
    cosine = np.mean((wa + wb) * price_vertex * energy_vertex)

    a, b = band(phase), band(phase + shift)
    ea, eb = np.linalg.norm(a, axis=1), np.linalg.norm(b, axis=1)
    na, nb = a / ea[:, None], b / eb[:, None]
    mid = phase + shift / 2
    u = np.column_stack((-(np.sin(mid) * weight) @ PORT / 4,
                         WILSON * ((weight - np.cos(mid)) * weight).mean(axis=1)))
    # Split off the symmetric Hamiltonian vertex (a+b)/2. Between occupied a
    # and empty b this equals (eb-ea)/2 times their overlap. All residuals
    # then start at second order, avoiding cancellation of band-scale terms.
    rem = u - (a + b) / 2
    cdiff = (eb - ea) / 2
    diff = nb - na
    transition = (cdiff**2 * inner(diff, diff) / 2
                  + 2 * cdiff * inner(diff, rem)
                  + (1 + inner(na, nb)) * inner(rem, rem)
                  - 2 * inner(na, rem) * inner(nb, rem))
    assert transition.min() >= -1e-14
    fermion = 2 * J**3 * np.mean((ea + eb) * transition)
    if include_static:
        # A scalar, clamped incident bond-energy modulation is specified at the
        # midpoints. Its site-assigned energy amplitude is 4 J cos(q/2) per
        # unit bare bond load. The measured price remains site-assigned.
        mid_price_vertex = price_vertex / np.cos(q/2)
        static = np.mean(price_vertex * mid_price_vertex / (wa+wb))
        return cosine, phonon, fermion, static
    return cosine, phonon, fermion


def main():
    cuts = [24, 48, 72]
    values = []
    for n in cuts:
        phase = quadrature(n)
        load = np.linalg.norm(band(phase), axis=1).mean() / 2
        for flavors in (32, 64):
            stiffness = flavors * G * load
            inertia = 4 * stiffness / J**2
            d = 2 * np.sin(phase / 2)
            omega = np.sqrt(stiffness / inertia * inner(d, d))
            variance = np.mean(inner(d, d) / (8 * inertia * omega))
            for q in (.4, .2, .1, .05, .025):
                dc, er, em, static = responses(phase, q, stiffness, inertia, True)
                total = er + flavors * em
                row = dict(mesh=n, momentum=q, flavors=flavors, band_load=load,
                           stiffness=stiffness, inertia=inertia, bond_variance=variance,
                           price_dc_over_q2=dc/q**2, frame_energy_over_q4=er/q**4,
                           dirac_energy_per_flavor_over_q4=em/q**4,
                           energy_total=total, loggain=G / J * dc,
                           proper_pulse_ratio=-SITE_VOLUME / J * q*q * (G/J*dc) / total,
                           static_susceptibility=static, zero_q_static=variance/(16*stiffness),
                           proper_static_residue=SITE_VOLUME*G**2*q**2*static/(J**3*np.cos(q/2)))
                values.append(row)
    high = [r for r in values if r['mesh'] == cuts[-1]]
    assert all(r['energy_total'] > 0 for r in high)
    for row in high:
        print(row['flavors'], row['momentum'], row['price_dc_over_q2'],
              row['frame_energy_over_q4'], row['dirac_energy_per_flavor_over_q4'],
              row['proper_pulse_ratio'])
    Path(__file__).with_name("pulse.json").write_text(json.dumps(values, indent=2) + "\n")


if __name__ == "__main__":
    with threadpool_limits(1):
        main()

