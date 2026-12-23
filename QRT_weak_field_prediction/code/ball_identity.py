"""Check the round-ball Weyl and Ricci identities on smooth auxiliary fields.

Uses only continuum quadrature. No principal matter-source data enter this check.
"""
import math

import numpy as np
from numpy.polynomial.legendre import leggauss


def electric_normal_component(radius, nx, ny, nz):
    """Electric Weyl eigenprojection for the static potential Phi + Psi in the report."""
    x, y, z = radius * nx, radius * ny, radius * nz
    hxx = 12*x*x + 4*y*y + 1.8*x*y
    hyy = 4*x*x
    hzz = 36*z*z + 6*z**4
    hxy = 8*x*y + 0.9*x*x
    normal_hessian = nx*nx*hxx + ny*ny*hyy + nz*nz*hzz + 2*nx*ny*hxy
    return (normal_hessian - (hxx + hyy + hzz)/3) / 2


def verify_ball(radius):
    cosine, weights = leggauss(10)
    azimuth = np.arange(32) * (2*math.pi/32)
    nx = np.sqrt(1-cosine[:, None]**2) * np.cos(azimuth)
    ny = np.sqrt(1-cosine[:, None]**2) * np.sin(azimuth)
    nz = np.broadcast_to(cosine[:, None], nx.shape)
    angular_weights = weights[:, None] * (2*math.pi/32)
    surface_e = radius**2 * np.sum(angular_weights*electric_normal_component(radius, nx, ny, nz))
    # Ricci test scalar is an independently specified constant plus quadratic.
    surface_r = radius**2 * np.sum(angular_weights * (1+2*(radius*nz)**2))

    radii = (1+cosine) * radius/2
    dr = weights * radius/2
    bach_bulk = 0.
    ricci_bulk = 0.
    for r, weight in zip(radii, dr):
        lapse = (radius**2-r**2)/(2*radius)
        z = r*nz
        bach = (112+72*z**2)/3
        factor = r**2 * weight * angular_weights
        bach_bulk += np.sum(factor*lapse*bach)
        ricci_bulk += np.sum(factor*(lapse*4 + 3*(1+2*z**2)/radius))

    analytic_weyl_integral = (4*math.pi/3) * (112*radius**4/15 + 72*radius**6/105)
    assert np.allclose([surface_e, bach_bulk], analytic_weyl_integral, rtol=3e-14, atol=1e-14)
    assert np.isclose(surface_r, ricci_bulk, rtol=3e-14, atol=1e-14)
    return surface_e, bach_bulk, surface_r, ricci_bulk


if __name__ == "__main__":
    print("radius    Weyl surface       weighted Bach      Ricci surface      Ricci bulk")
    for ell in (0.25, 1, 2):
        print(f"{ell:6.2f}", *(f"{v:17.10f}" for v in verify_ball(ell)))
