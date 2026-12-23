"""Moving energy in the specified, decoupled positive Weyl band on the principal torus."""
import json
from pathlib import Path

import numpy as np

from source import addition_energy


ROOT = Path(__file__).resolve().parents[1]
SPATIAL = (0, 1, 2)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def apply_pauli(i, spinor):
    return np.einsum("ab,...b->...a", PAULI[i], spinor)


def packet(L, a, carrier):
    modes = np.meshgrid(*(np.fft.fftfreq(L)*L,)*3, indexing="ij")
    k = np.asarray(modes)*2*np.pi/(L*a)
    d = np.sin(k*a)/a
    energy = np.linalg.norm(d, axis=0)
    distance2 = sum((m-c)**2 for m, c in zip(modes, carrier))
    active = distance2 <= 2.25
    assert np.all(energy[active]>0)
    unit = d[:, active] / energy[active]
    # A smooth positive-band spinor gauge on the occupied momentum patch.
    assert np.min(1+unit[2]) > .1
    spinor = np.column_stack((1+unit[2], unit[0]+1j*unit[1])) / np.sqrt(2*(1+unit[2]))[:,None]
    center = np.full(3, L*a/2)
    phase = np.exp(-1j*(center @ k[:, active]))
    envelope = np.exp(-distance2[active]/(4*.65**2))*phase
    state = np.zeros((*energy.shape, 2), dtype=complex)
    state[active] = spinor*envelope[:,None]
    state /= np.sqrt(np.sum(abs(state)**2))
    h_state = sum(d[i,...,None]*apply_pauli(i, state) for i in SPATIAL)
    projection_error = float(np.max(abs(h_state - energy[...,None]*state)))
    assert projection_error < 1e-13
    weight = np.sum(abs(state)**2, axis=-1)
    band_energy = float(np.sum(weight*energy))
    velocity = [float(np.sum(weight[active] * unit[i] * np.cos(k[i][active]*a))) for i in SPATIAL]
    return state, energy, band_energy, velocity, projection_error, int(active.sum())


def snapshots(state, energy, probability, a):
    records = []
    for t in (0., 2., 4., 8.):
        at_t = np.exp(-1j*energy*t)[...,None]*state
        psi = np.fft.ifftn(at_t, axes=SPATIAL, norm="ortho")
        density = np.sum(abs(psi)**2, axis=-1)
        hpsi = np.zeros_like(psi)
        flux_div = np.zeros_like(density)
        velocity = []
        for i in SPATIAL:
            forward, back = np.roll(psi,-1,axis=i), np.roll(psi,1,axis=i)
            hpsi += apply_pauli(i, forward-back)/(2j*a)
            flux = np.sum(psi.conj()*apply_pauli(i,forward),axis=-1).real/a
            flux_div += flux - np.roll(flux,1,axis=i)
            velocity.append(float(a*flux.sum()))
        local_energy = probability*np.sum(psi.conj()*hpsi, axis=-1).real
        density_derivative = 2*np.sum(psi.conj()*hpsi,axis=-1).imag
        uniform = local_energy.mean()
        records.append({
            "t":t, "one_particle_norm": float(density.sum()),
            "mixture_energy": float(local_energy.sum()),
            "mixture_energy_per_site_min": float(local_energy.min()),
            "mixture_energy_per_site_max": float(local_energy.max()),
            "relative_rms_energy_contrast": float(np.std(local_energy)/uniform),
            "peak_energy_site": list(map(int,np.unravel_index(local_energy.argmax(),local_energy.shape))),
            "real_space_conditional_number_current_times_spacing": velocity,
            "site_continuity_max_abs_error": float(np.max(np.abs(density_derivative+flux_div))),
        })
    return records


def main():
    proto = json.loads((ROOT/"protocol.json").read_text(encoding="utf-8"))
    spec = proto["principal"]
    target = float(json.loads((ROOT/"freeze"/"record.json").read_text(encoding="utf-8"))["added_energy"])
    assert abs(target-spec["probability"]*addition_energy(spec).sum()) < 1e-12
    rows = []
    for carrier in ((2,0,0), (0,1,2)):
        state, band, mean_energy, velocity, projection_error, modes = packet(spec["L"],spec["a"],carrier)
        probability = target/mean_energy
        assert 0 < probability <= 1
        samples = snapshots(state,band,probability,spec["a"])
        for row in samples:
            assert abs(row["one_particle_norm"]-1)<1e-12
            assert abs(row["mixture_energy"]-target)<1e-12
            assert np.max(abs(np.array(velocity)-row["real_space_conditional_number_current_times_spacing"]))<1e-12
            assert row["site_continuity_max_abs_error"] < 1e-12
        assert samples[0]["relative_rms_energy_contrast"] > 1.
        rows.append({"carrier_grid_index":list(carrier),"momentum_modes_count":modes,
                     "positive_band_max_component_error":projection_error,
                     "one_particle_energy":mean_energy,"occupation_probability":probability,
                     "conditional_mean_group_velocity":velocity, "snapshots": samples})
    data = {"box_side_sites":spec["L"],"spacing":spec["a"],"principal_expected_added_energy":target,
            "matched_quantity":"Total energy over the empty reference. Position and stress profiles are not matched.",
            "description":"Post-freeze moving-source control. Results from the hopping Hamiltonian and commutation with the material sector.",
            "center_position":[spec["L"]*spec["a"]/2]*3, "momentum_index_sigma":.65,"momentum_index_cut_radius":1.5,
            "exact_material_response":{"rod_price_shift":0, "Ramsey_centroid_shift":0, "constant_clock_shift":0,
                                       "Regge_curvature_change":0, "reason":"Product of the unchanged controller vacuum and a separate band state."},
            "packets":rows}
    out = ROOT/"results"/"wavepacket_source.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
