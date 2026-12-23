"""Test the native lapse commutator against the independently known ring translation."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


def archive():
    name = Path(__file__).resolve().parents[1] / "finitegap" / "finitegap.py"
    spec = importlib.util.spec_from_file_location("finitegap_local", name)
    module = importlib.util.module_from_spec(spec)
    before = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = before
    return module


def translation():
    masks = [n for n in range(16) if n.bit_count() == 2]
    perm = []
    for mask in masks:
        shifted = ((mask << 1) & 15) | (mask >> 3)
        for config in range(256):
            new = ((config << 2) & 255) | (config >> 6)
            perm.append(256 * masks.index(shifted) + new)
    # The fermionic reordering sign cancels the antiperiodic wrap sign at N=2.
    return np.argsort(perm)


def decoded(state, mapping):
    positions, unitary = mapping
    tensor = np.zeros((8,) * 4)
    tensor[positions] = state
    for idx in range(4):
        tensor = np.moveaxis(np.tensordot(unitary, tensor, axes=(1, idx)), 0, idx)
    return tensor


def reduced(tensor, cut, matter):
    if matter:
        tensor = tensor.reshape((2, 4) * 4)
        cut = [2 * idx for idx in cut]
    rest = [idx for idx in range(tensor.ndim) if idx not in cut]
    return tensor.transpose(list(cut) + rest).reshape(np.prod([tensor.shape[i] for i in cut]), -1)


def stats(tensor, cut):
    result = []
    for matter in [False, True]:
        weights = np.linalg.svd(reduced(tensor, cut, matter), compute_uv=False) ** 2
        pos = weights > 1e-18
        result.append((-weights[pos] @ np.log(weights[pos]), weights @ weights))
    (sf, pf), (sm, pm) = result
    return np.array([sf - sm, np.log(pf / pm)])


def calc(t, ops, co, mapping, perm):
    onsite, hops, matter = ops
    ham = sum(onsite) + t * sum(hops)
    energies, vectors = eigh(ham.toarray(), driver="evd")
    vac, low = vectors[:, 0], vectors[:, :6]
    def lapse(f):
        return (sum(f[j] * onsite[j] + t * 0.5 * (f[j] + f[(j + 1) % 4]) * hops[j]
                    for j in range(4)) - 2 * co["path_asym"] * t**2 * diags(f @ matter))
    f = lapse(np.array([1., 0., -1., 0.]))
    g = lapse(np.array([0., 1., 0., -1.]))
    bracket = (f @ g - g @ f).tocsr()
    b = bracket @ vac
    bl = bracket @ low
    in_low = low.T @ bl
    a = bl - low @ in_low
    t_low = low.T @ low[perm]
    assert abs(vac @ vac[perm] - 1.0) < 1e-9
    assert np.linalg.norm(low[perm] - low @ t_low) < 1e-9
    assert np.linalg.norm((bracket[perm, :][:, perm] - bracket).data) < 1e-10
    assert np.linalg.norm((ham[perm, :][:, perm] - ham).data) < 1e-10
    # A deliberately generous bound: allow all real linear combinations of I,T,T²,T³.
    basis = np.stack([np.linalg.matrix_power(t_low, k).ravel() for k in range(4)], axis=1)
    coeff = np.linalg.lstsq(basis, in_low.ravel(), rcond=None)[0]
    dist_t = np.linalg.norm(in_low.ravel() - basis @ coeff)
    output = dict(t=t, upper_gap=energies[6]-energies[5],
                  ground_T=float(vac @ vac[perm]), bracket_ground_norm=np.linalg.norm(b),
                  bracket_ground_low_norm=np.linalg.norm(low.T @ b),
                  bracket_ground_translation_error=np.linalg.norm(b[perm]-b),
                  bracket_six_band_input_norm=np.linalg.norm(bl),
                  bracket_six_band_output_high_norm=np.linalg.norm(a),
                  bracket_six_band_within_norm=np.linalg.norm(in_low),
                  within_band_distance_to_translation_algebra=dist_t,
                  bracket_band_high_squared_fraction=np.linalg.norm(a)**2 / np.linalg.norm(bl)**2)
    # Adiabatic tangent to the ground state under a true, static lapse source.
    ex = vectors[:, 1:]
    v_f = -ex @ ((ex.T @ (f @ vac)) / (energies[1:] - energies[0]))
    h = 0.0002
    k = 0.12
    perturbed = [vac, vac-h*v_f, vac+h*v_f, expm_multiply(-k*bracket, vac),
                 expm_multiply(k*bracket, vac), expm_multiply(0.5*k*bracket, vac)]
    tensors = [decoded(v / np.linalg.norm(v), mapping) for v in perturbed]
    tensor_b = decoded(b, mapping)
    cuts = {}
    for cut in [(0,), (1,), (2,), (0, 1), (1, 2)]:
        base, fm, fp, bm, bp, half = [stats(z, cut) for z in tensors]
        dv = reduced(tensor_b, cut, False)
        v = reduced(tensors[0], cut, False)
        dr = dv @ v.T + v @ dv.T
        cuts["".join(map(str, cut))] = dict(
            conditional_entropy=base[0], log_purity_ratio=base[1],
            static_cosine_slopes=((fp-fm)/(2*h)).tolist(),
            bracket_slopes=((bp-bm)/(2*k)).tolist(),
            bracket_change=(bp-base).tolist(), bracket_half_change=(half-base).tolist(),
            complete_bracket_density_trace_speed=np.sum(abs(np.linalg.eigvalsh(dr)))/2)
    output["cuts"] = cuts
    return output


def run():
    src = archive()
    co = src.frames()
    on, hop, rod, matter = src.local_terms(co)
    ops = list(map(csr_matrix, on)), list(map(csr_matrix, hop)), np.array(matter)
    del on, hop, rod
    mapping = src.decoded_vacuum_map()
    rows = [calc(t, ops, co, mapping, translation()) for t in [0.0125, 0.05]]
    for row in rows:
        assert row["bracket_ground_norm"] > 1e-6
        assert row["bracket_ground_low_norm"] < 1e-9
        assert row["bracket_band_high_squared_fraction"] > 0.5
        left = row["cuts"]["01"]
        right = row["cuts"]["12"]
        assert abs(left["static_cosine_slopes"][0]) > 1e-6
        assert np.max(abs(np.add(left["static_cosine_slopes"], right["static_cosine_slopes"]))) < 1e-9
        assert max(abs(v) for v in left["bracket_slopes"]) < 1e-10
        assert left["complete_bracket_density_trace_speed"] > 1e-4
        assert 3.98 < left["bracket_change"][0] / left["bracket_half_change"][0] < 4.02
    return dict(bracket_parameter=.12, source_step=.0002,
                observable_order=["conditional_entropy", "log_purity_ratio"], rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    with threadpool_limits(limits=1):
        output = run()
    text = json.dumps(output, indent=2, allow_nan=False)
    if parser.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(text + "\n", encoding="utf8")
    print(text)
