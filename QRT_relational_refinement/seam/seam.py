"""Same ordinary partition and onsite source, different measured cut entropies."""
import argparse
import json
from pathlib import Path

import numpy as np


def measure(x, coupled):
    identity = np.eye(2)
    z = np.diag([1., -1.])
    flip = np.array([[0., 1.], [1., 0.]])
    source = np.kron(z, identity)
    if coupled:
        h = -np.kron(flip, flip) - x * source - np.kron(z, z)
    else:
        h = -np.kron(flip, identity) - x * source - np.kron(identity, z)
    energies, states = np.linalg.eigh(h)
    vacuum = states[:, 0].reshape(2, 2)
    probabilities = np.linalg.eigvalsh(vacuum @ vacuum.T)
    supported = probabilities[probabilities > 1e-14]
    return dict(ground=float(energies[0]), log_Z=float(np.log(np.exp(-energies).sum())),
                conditional=float(supported @ np.log(supported)),
                replica_quotient=float(1 / (probabilities @ probabilities)))


def run():
    results = []
    step = 1.e-4
    for x in (.5, 1., 1.5):
        pairs = []
        for coupled in (False, True):
            row = measure(x, coupled)
            plus, minus = measure(x + step, coupled), measure(x - step, coupled)
            row["ground_force"] = (plus["ground"] - minus["ground"]) / (2 * step)
            row["conditional_slope"] = (plus["conditional"] - minus["conditional"]) / (2 * step)
            pairs.append(row)
        p = (1 + x / np.hypot(1, x)) / 2
        predicted = np.log(p / (1-p)) / (2 * np.hypot(1, x)**3)
        assert np.isclose(pairs[1]["conditional_slope"], predicted)
        assert np.isclose(pairs[0]["ground_force"], pairs[1]["ground_force"])
        assert np.isclose(pairs[0]["log_Z"], pairs[1]["log_Z"])
        results.append(dict(x=x, independent=pairs[0], coupled=pairs[1], analytical_slope=predicted))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    rendered = json.dumps(run(), indent=2, allow_nan=False)
    if parser.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
