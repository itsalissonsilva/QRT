"""Static response to the native local energy in one connected 3D Wilson BCC crystal."""
from pathlib import Path
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
WILSON = 0.5
CELL_VOLUME = 4
C_T = 2 / np.pi**4


def band(length):
    """One representative per reciprocal-lattice class, antiperiodic in all axes."""
    k = (np.arange(-length//2, length//2) + .5) * (2*np.pi/length)
    reduced = k[np.abs(k) < np.pi/2]
    z, y, x = np.meshgrid(k, reduced, reduced, indexing="ij")
    cx, cy, cz = np.cos(x), np.cos(y), np.cos(z)
    coeff = np.stack([-np.sin(x)*cy*cz, -cx*np.sin(y)*cz, -cx*cy*np.sin(z),
                      WILSON*(1-cx*cy*cz)], axis=-1)
    energy = np.linalg.norm(coeff, axis=-1)
    return k, energy, coeff/energy[..., None]


def reference(r):
    # Each local source/receiver is one site integral, with primitive volume four.
    scale = CELL_VOLUME**2*C_T*np.pi/(64*r**7)
    return np.array([8, 6, 13])*scale  # T00, T00+T_parallel, T00+T_perpendicular


def separated_response(length, distances, degree=10):
    """Spectral (imaginary-time) Kubo integral of occupied/empty projectors."""
    k, energy, direction = band(length)
    distances = np.asarray(distances)
    phase = np.exp(1j*np.outer(distances,k))
    # At axial separation, transverse vector Fourier coefficients vanish by parity.
    features = np.stack([np.ones_like(energy), direction[...,2], direction[...,3],
                         direction[...,2]**2, direction[...,0]**2], axis=-1)
    features = features.reshape(length, -1, 5)
    energy = energy.reshape(length, -1)
    num_sites = energy.size
    nodes, weights = leggauss(degree)
    edges = [0, 1]
    while edges[-1] * energy.min() < 22:
        edges.append(2*edges[-1])
    values = np.zeros((len(distances), 3))
    for lower, upper in zip(edges[:-1], edges[1:]):
        for node, weight in zip(nodes, weights):
            tau = (upper+lower + node*(upper-lower)) / 2
            moment = np.exp(-tau*energy)
            fourier = []
            for power in range(3):
                transverse_sum = np.einsum('ij,ijm->im',moment,features)
                fourier.append(phase @ transverse_sum / num_sites)
                if power < 2:
                    moment = moment*energy
            m0, m1, m2 = fourier
            def component(j):
                return (m2[:,j]*m0[:,j].conj()).real - abs(m1[:,j])**2
            density = component(0)-component(1)-component(2)
            pressure_z = (m2[:,3]*m0[:,0].conj()-m1[:,0]*m1[:,3].conj()).real-component(1)
            pressure_x = (m2[:,4]*m0[:,0].conj()-m1[:,0]*m1[:,4].conj()).real
            values += weight*(upper-lower)/2*np.stack([density, density+pressure_z, density+pressure_x], axis=1)
    return values


def direct(length, r):
    """Unfactorized signed-energy Lehmann sum for an independent small-box check."""
    k, energy, direction = band(length)
    kz = np.broadcast_to(k[:,None,None],energy.shape).ravel()
    energy = energy.ravel()
    direction = direction.reshape(-1,4)
    ep, eq = energy[:,None], energy[None,:]
    kernel = np.cos((kz[:,None]-kz[None,:])*r) / (2*len(energy)**2*(ep+eq))
    density = kernel*(ep-eq)**2*(1-direction @ direction.T)
    def pressure(index):
        unit = direction[:,index]
        coefficient = energy*unit
        return kernel*(ep-eq)*(coefficient[:,None]+coefficient[None,:])*(unit[:,None]-unit[None,:])
    return np.array([density.sum(), (density+pressure(2)).sum(), (density+pressure(0)).sum()])


def main():
    check = np.max(np.abs(direct(12,4)-separated_response(12,[4])[0]))
    assert check < 1e-15
    rows = []
    for length in (48,72,96,120,144):
        distance = length//6
        distances = range(4,length//4+1,2)
        results = separated_response(length,distances)
        for r, measured in zip(distances,results):
            theory = reference(r)
            rows.append(dict(length=length, distance=r, on_refinement=(r==distance),
                             susceptibility=measured.tolist(), continuum=theory.tolist(),
                             measured_over_continuum=(measured/theory).tolist()))
        print(length,distance,next(row["measured_over_continuum"] for row in rows
                                   if row["length"]==length and row["on_refinement"]),flush=True)
    fine = separated_response(48,[4,8],degree=14)
    coarse = separated_response(48,[4,8])
    record = dict(columns=["energy","null_along_separation","null_perpendicular_to_separation"],
                  two_momentum_check_max_abs=check, quadrature_check_max_abs=np.max(abs(fine-coarse)),
                  primitive_site_volume=CELL_VOLUME, C_T=C_T, rows=rows)
    (HERE/"wilson_stress.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
