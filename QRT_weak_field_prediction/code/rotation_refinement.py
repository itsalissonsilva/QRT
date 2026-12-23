"""Compare equal-radius lattice directions for a smooth spherical source at fixed physical size."""
from pathlib import Path
import json

import numpy as np

from dynamics import run_native
from source import position_weights


def main():
    root = Path(__file__).resolve().parents[1]
    protocol = json.loads((root / "protocol.json").read_text())
    rows = []
    for cells, spacing in ((24, 1.0), (48, 0.5), (96, 0.25)):
        source = dict(protocol["principal"], L=cells, a=spacing, widths=[2.2]*3,
                      center_fraction=[0.5]*3)
        fields = run_native(position_weights(source), spacing, source["probability"],
                            source["coupling"], protocol["nu"])
        center = np.full(3, cells // 2)
        directions = ((5, 0, 0), (4, 3, 0), (0, 4, -3), (-3, 0, 4))
        row = {"a": spacing, "cells": cells, "radius": 5, "directions": directions}
        for field in ("R", "Phi", "Psi"):
            sample = [float(fields[field][tuple(center + np.rint(np.array(d)/spacing).astype(int))])
                      for d in directions]
            peak = float(fields[field][tuple(center)])
            row[field] = {"values": sample, "center": peak,
                          "spread_over_center": (max(sample)-min(sample))/abs(peak)}
        rows.append(row)
    output = root / "results/rotation_refinement.json"
    output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    for row in rows:
        print(row["a"], [row[name]["spread_over_center"] for name in ("R", "Phi", "Psi")])


if __name__ == "__main__":
    main()
