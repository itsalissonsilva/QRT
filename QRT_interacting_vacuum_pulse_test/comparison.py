"""Compare a parallel optical bundle with the wedge boost charge of the same packet."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson

from pulses.packets import METRIC, PHASES, nodes, sources, transitions, wedge_slice


ROOT = Path(__file__).resolve().parent
ENERGY = 1.e-4
KAPPA = 1 / 512.**4
X, Y, Z = np.eye(3)
RAYS = dict(x=X, y=Y, z=Z, xy_plus=(X+Y)/np.sqrt(2), xz_plus=(X+Z)/np.sqrt(2),
            yz_plus=(Y+Z)/np.sqrt(2), xz_minus=(X-Z)/np.sqrt(2))
ORDERS = (44, 24, 4, 8)


def transverse_frame(n):
    a = np.cross(n, np.eye(3)[np.argmin(abs(n))])
    a /= np.linalg.norm(a)
    return [np.r_[0., t] for t in (a, np.cross(n, a))]


def evaluate(g, pulse, n, interference, eta):
    k = np.r_[1., n]
    p = g.P @ METRIC
    freq = p @ k
    stress = np.einsum("i,nij,j->n", k, pulse.T, k)
    transverse_q = np.zeros_like(freq)
    for e in transverse_frame(n):
        transported = e - ((p @ e) / freq)[:, None] * k
        transverse_q += np.einsum("ni,nij,nj->n", transported, pulse.Q, transported)
    # Check the detector calculation against the independent scalar-pair Ward identities.
    ward = -g.mass**2*pulse.phi2 - g.omega**2*stress/freq**2
    absolute_scale = max(np.sum(abs(pulse.Q)), np.finfo(float).tiny)
    ward_error = np.sum(abs(transverse_q-ward))/absolute_scale
    assert ward_error < 5e-14
    area = KAPPA * transverse_q.sum() / 2
    records = []
    for phase in PHASES:
        real = interference*np.cos(phase)
        flux = interference*np.sin(phase)*np.sum(stress/freq)
        moment = -real*np.sum(stress/freq**2)
        c = -2*np.pi*moment
        d = real*area
        records.append(dict(phase=float(phase), half_flux=flux, affine_moment=moment,
                            minus_delta_K=c, optical_area=d, predicted_area=c/eta,
                            defect_c_minus_eta_d=c-eta*d))
    return records, float(ward_error)


def tagged_ray_check():
    """Numerically evolve the two separation vectors from a known incoming packet solution.

    Centered differences in the physical labels y give the spatial derivative of the ray
    displacement. The integral uses Christoffel accelerations, without the optical area formula.
    """
    g = nodes(3.2, orders=(16, 6, 6, 8))
    pulse = transitions(g, sources()["xz_shear"])
    n = RAYS["xz_plus"]
    k = np.r_[1., n]
    p = g.P @ METRIC
    freq = p @ k
    phase = PHASES[0]
    # Use H/kappa to keep the weak signal numerically resolved.
    h = -pulse.Q
    hk = np.einsum("nij,j->ni", h, k)
    hkk = hk @ k
    force = freq[:,None]*(hk @ METRIC) - g.P*hkk[:,None]/2
    start = -6.
    direct = evaluate(g, pulse, n, 1., 1.)[0][0]["optical_area"]/KAPPA
    estimates = []
    for step_count, separation in ((64,.08),(128,.04),(256,.02)):
        time = np.linspace(start, 0, step_count+1)
        integral = np.zeros(len(freq), dtype=complex)
        for first in range(0,len(freq),256):
            block = slice(first,first+256)
            integral[block] = simpson((-time[:,None])*np.exp(-1j*time[:,None]*freq[block]),
                                       x=time,axis=0)
        # Initial position and velocity use the incoming Fourier solution at t=start.
        evolved = ((-1j/freq**2 + start/freq)*np.exp(-1j*freq*start) + 1j*integral)
        result = 0.
        local = 0.
        for e in transverse_frame(n):
            metric_term = -.5*np.cos(phase)*np.einsum("i,nij,j->",e,h,e)
            local += metric_term
            spatial_force = force[:,1:] @ e[1:]
            def shift(y):
                return np.real(np.sum(spatial_force*evolved*np.exp(1j*(phase-y*(p@e)))))
            result += metric_term + (shift(separation)-shift(-separation))/(2*separation)
        estimates.append(dict(time_steps=step_count,label_separation=separation,
                              direct_rays=result,relative_error=abs(result/direct-1)))
    assert estimates[-1]["relative_error"] < 2.e-7
    return dict(analytic_area_over_kappa=direct, local_screen_term_only=local,
                integrated_rays=estimates)


def main():
    eta = json.loads((ROOT/"calibration/vacuum_collar.json").read_text())["eta_vacuum_leading"]
    bands = []
    for center in (2.6, 3.2, 3.6):
        grid = nodes(center,orders=ORDERS)
        rows = []
        stresses = []
        errors = []
        for source,B in sources().items():
            wave = transitions(grid,B)
            epsilon = np.sqrt(ENERGY/(wave.energy-ENERGY))
            factor = 2*epsilon/(1+epsilon**2)
            energy = epsilon**2*wave.energy/(1+epsilon**2)
            assert np.isclose(energy,ENERGY,rtol=1.e-14,atol=0)
            observed_stress = factor*np.cos(PHASES[0])*wave.T.sum(axis=0)[1:,1:]
            stresses.append(observed_stress)
            for label,n in RAYS.items():
                full_grid,full_pulse = wedge_slice(grid,B,n,wave)
                for region,g,w in (("central_pencil",grid,wave),("full_wedge",full_grid,full_pulse)):
                    pair,ward_error = evaluate(g,w,n,factor,eta)
                    errors.append(ward_error)
                    rows.append(dict(source=source, ray=label, aperture=region, energy=energy,
                                     pair_energy=wave.energy, epsilon=epsilon, signals=pair))
        singular = np.linalg.svd(np.array(stresses[:6]).reshape(6,9), compute_uv=False)
        assert singular[-1] > .001*singular[0]
        for scope in ("central_pencil", "full_wedge"):
            for ray in ("xz_plus","xz_minus"):
                case = next(r for r in rows if (r["source"],r["ray"],r["aperture"]) ==
                            ("xz_shear",ray,scope))
                a,b = case["signals"]
                assert abs(a["half_flux"]/b["half_flux"]-1) < 1e-13
                assert abs(a["affine_moment"]/b["affine_moment"]+1) < 1e-13
                assert a["minus_delta_K"]*a["optical_area"] < 0
        # A common free normalization would have to hold for trace and shear separately.
        diagnostic = {}
        for label,src,ray in (("trace","trace","z"),("shear","xz_shear","xz_plus")):
            a = next(r["signals"][0] for r in rows if (r["source"],r["ray"],r["aperture"]) ==
                     (src,ray,"full_wedge"))
            diagnostic[label] = a["minus_delta_K"]/a["optical_area"]
        diagnostic["trace_over_shear"] = diagnostic["trace"]/diagnostic["shear"]
        angular_factors = np.array([np.linalg.norm(t) for t in stresses[:6]])
        assert np.ptp(angular_factors)/angular_factors[0] < 1e-12
        bands.append(dict(center=center, stress_singular_values=singular.tolist(),
                          spatial_stresses=[t.tolist() for t in stresses], max_ward_error=max(errors),
                          incompatible_normalizations=diagnostic, cases=rows))
    record = dict(energy=ENERGY, eta=eta, kappa=KAPPA, quadrature_orders=list(ORDERS),
                  signals="phase-dependent interference; half the phase difference for cosine terms",
                  stress_order=list(sources()), bands=bands, tagged_rays=tagged_ray_check())
    (ROOT/"comparison.json").write_text(json.dumps(record,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for band in bands:
        row = next(r for r in band["cases"] if (r["source"],r["ray"],r["aperture"]) ==
                   ("xz_shear","xz_plus","full_wedge"))
        print(band["center"],row["signals"][0],band["incompatible_normalizations"])
    print("tagged rays",record["tagged_rays"])


if __name__ == "__main__":
    main()
