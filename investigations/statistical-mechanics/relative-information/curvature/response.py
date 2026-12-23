"""Finite-collar shape derivative in a scale-invariant spherical vacuum."""
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_legendre, spherical_jn
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / "../emergent-geometry/collective-geometry"
sys.path.insert(0, str(PREVIOUS / "elastic_ball"))
from curved_ball import entropy


def measured_interface_derivatives(inner, outer, box, lmax):
    """Measure both radial derivatives from nine independent flat vacuum masks."""
    offsets = np.arange(-2, 3)
    masks = sorted({(inner+s, outer) for s in offsets} | {(inner, outer+s) for s in offsets})
    sizes = np.unique(masks)
    partial = np.zeros((lmax+1, len(masks)))
    grid = np.arange(1., box+1)
    for ell in range(lmax+1):
        if ell == 0:
            nodes, weights = roots_legendre(4*outer+40)
            k = (nodes+1)*np.pi/2
            vec = np.sin(grid[:outer+2, None]*k)
            omega = 2*np.sin(k/2)
            x = (vec*(weights/(2*omega))) @ vec.T
            p = (vec*(weights*omega/2)) @ vec.T
        else:
            vals, vec = eigh_tridiagonal(2+ell*(ell+1)/grid**2, -np.ones(box-1),
                                         lapack_driver="stemr")
            vec = vec[:outer+2]
            omega = np.sqrt(vals)
            x = (vec*(.5/omega)) @ vec.T
            p = (vec*(.5*omega)) @ vec.T
        ball_entropies = {n: entropy(x[:n, :n], p[:n, :n]) for n in sizes}
        for i, (a, b) in enumerate(masks):
            collar_entropy = entropy(x[a:b, a:b], p[a:b, a:b])
            partial[ell, i] = (2*ell+1)*(ball_entropies[a]+ball_entropies[b]-collar_entropy)/2
    total = dict(zip(masks, partial.sum(axis=0)))
    stencil = np.array([1, -8, 0, 8, -1])/12
    em = stencil @ [total[inner+s, outer] for s in offsets]
    ep = stencil @ [total[inner, outer+s] for s in offsets]
    return dict(inner=inner, outer=outer, box=box, lmax=lmax,
                partial_inner=em, partial_outer=ep,
                last_six_modes=np.max(abs(partial[-6:].sum(axis=0))),
                mask_information=[dict(inner=int(a), outer=int(b), half_information=e)
                                  for (a,b), e in total.items()])


def test_profiles():
    # All functions use x=r/R. The two polynomials inherit a possible smooth
    # completion away from the measured patch. Only their values inside it enter.
    profiles = {}
    for name, coeff in (("quadratic", [-3/5,0,1]),
                        ("zero_area_zero_boundary_scalar", [-8/15,0,7/3,0,-14/5,0,1])):
        f = Polynomial(coeff)
        profiles[name] = f, f.deriv(1)(1.), f.deriv(2)(1.)
    native = json.loads((PREVIOUS/"dirac_shell"/"waveband.json").read_text())
    for name, z, amps in (("axial", np.array([np.pi/2]), np.array([1.])),
                          ("localized", native["radius"]*np.array(native["momenta"]),
                           np.array(native["amplitudes"]))):
        mean = amps @ (3*spherical_jn(1,z)/z)
        norm = .4 / (amps @ spherical_jn(0,z)-mean)
        def angular(x, z=z, amps=amps, mean=mean, norm=norm):
            return norm*(amps @ spherical_jn(0,z*x)-mean)
        first = -(amps @ (z*spherical_jn(1,z)))*norm
        second = -(amps @ (z*z*spherical_jn(0,z)))*norm - 2*first
        profiles[name] = angular, first, second
    return profiles


def series_and_velocities(profile, x):
    f, dr, ddr = profile
    t = x/2
    vol = 3*quad(lambda r: r*r*f(r), 0, 1)[0]
    d = vol
    u = np.array([d+quad(f, 1, 1+s)[0] for s in (-t,t)])
    shift = u.mean()-(u[1]-u[0])/(2*t)
    area = d-f(1.)
    scalar = 4*(ddr+2*dr)
    ric_nn = 2*(ddr+dr)
    correction = dr/2-ddr/6
    assert abs(correction-(scalar/6-5*ric_nn/12)) < 1e-12
    assert abs(vol) < 1e-12
    return dict(gap_over_R=x, dimensionless_area_displacement=area,
                v_minus_over_R=u[0], v_plus_over_R=u[1], exact_displacement=shift,
                expansion_through_second=area+t*t*correction,
                boundary_scalar_times_R2=scalar, boundary_ricnn_times_R2=ric_nn)


def main():
    profiles = test_profiles()
    comparisons = []
    with threadpool_limits(limits=1):
        for inner, outer, box, lmax in ((24,40,384,62),(36,60,512,75),(48,64,512,105)):
            ref = measured_interface_derivatives(inner,outer,box,lmax)
            radius = (inner+outer+1)/2
            gap = (outer-inner)/radius
            em, ep = ref["partial_inner"], ref["partial_outer"]
            ref["eta_sphere"] = (em+ep)/(8*np.pi*radius)
            ref["profiles"] = {}
            for name, profile in profiles.items():
                r = series_and_velocities(profile, gap)
                observed = (em*r["v_minus_over_R"]+ep*r["v_plus_over_R"])/(em+ep)
                r["direct_covariance_displacement"] = observed
                r["direct_entropy_derivative_nats"] = observed*radius*(em+ep)
                if name == "zero_area_zero_boundary_scalar":
                    t = gap/2
                    analytic = -4*t*t/9 - 6*t**4/25 + 6*t**6/7
                    assert abs(r["exact_displacement"]-analytic) < 2e-14
                    assert abs(r["boundary_scalar_times_R2"]) < 1e-12
                    assert abs(r["dimensionless_area_displacement"]) < 1e-12
                    assert observed < 0
                ref["profiles"][name] = r
            comparisons.append(ref)
    gap_scan = {name: [series_and_velocities(f, x) for x in (.5,.25,.125,.0625)]
                for name,f in profiles.items()}
    for name, rows in gap_scan.items():
        errors = [abs(r["exact_displacement"]-r["expansion_through_second"]) for r in rows]
        if name != "quadratic":
            assert 14 < errors[-2]/errors[-1] < 18
    output = dict(units="displacements in units of R; information in nats",
                  direct_scalar_radial_covariance=comparisons, continuum_gap_scan=gap_scan)
    (HERE/"results.json").write_text(json.dumps(output, indent=2, allow_nan=False)+"\n")
    for ref in comparisons:
        print(ref["inner"], ref["outer"], [(k,round(r["direct_covariance_displacement"],8),
                                           round(r["exact_displacement"],8))
                                          for k,r in ref["profiles"].items()])


if __name__ == "__main__":
    main()
