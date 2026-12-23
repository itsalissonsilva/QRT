"""Transfer the independent plane calibration to a stationary localized gain profile."""
import json
from pathlib import Path

import numpy as np
from scipy.special import sici, spherical_jn
from threadpoolctl import threadpool_limits

from radial import sample


HERE = Path(__file__).resolve().parent


def mean_interface_shift(data):
    # The sphere solver sets the central radius to one. Each Fourier mode's
    # volume average fixes its contribution to the compensating uniform gain.
    wave_numbers = np.asarray(data["momenta"]) * data["radius"]
    amplitudes = np.asarray(data["amplitudes"])
    if np.any(wave_numbers <= 0):
        raise ValueError("expected positive Fourier momenta")
    bulk_mean = np.dot(amplitudes, 3 * spherical_jn(1, wave_numbers) / wave_numbers)
    boundary_mean = np.dot(amplitudes, spherical_jn(0, wave_numbers)) - bulk_mean
    normalization = 0.4 / boundary_mean
    initial_integrals = sici(wave_numbers)[0]

    def shift(radius):
        r = np.asarray(radius)
        integrals = (sici(r[..., None] * wave_numbers)[0] - initial_integrals) / wave_numbers
        return normalization * (integrals @ amplitudes - bulk_mean * (r - 1))

    return shift, boundary_mean


def main():
    data = json.loads((HERE / "waveband.json").read_text(encoding="utf-8"))
    plane = json.loads((HERE / "results.json").read_text(encoding="utf-8"))["planar_scaled_eta"]
    shift, boundary_mean = mean_interface_shift(data)
    np.testing.assert_allclose(shift(1.), 0., atol=2e-12)
    np.testing.assert_allclose((shift(1.00001)-shift(.99999))/.00002, .4, rtol=2e-8)
    with threadpool_limits(limits=1):
        runs = []
        for b, n, z in [(3,12,.0125), (4,12,.0125), (6,12,.0125), (8,12,.0125),
                        (4,16,.00625)]:
            row = sample(b, n, z, plane[str(n)], profile="waveband", interface_shift=shift)
            runs.append(row)
            print(b, n, z, row["over_planar_prediction"], flush=True)
    out = dict(band_radius=data["radius"], fractional_area_slope=-2*boundary_mean, runs=runs)
    (HERE / "waveband_shells.json").write_text(json.dumps(out, indent=2, allow_nan=False)+"\n",
                                               encoding="utf-8")


if __name__ == "__main__":
    main()
