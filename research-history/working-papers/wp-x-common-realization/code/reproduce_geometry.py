"""Reproduce finite geometry and exact regular-control checks; WP-X writes only."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import hashlib
import json
import math
import numpy as np
from geometry import geometry_for_record, geometry_table, record_z, simplex_geometry

ROOT = Path(__file__).resolve().parents[1]
FROZEN_SHA256 = "68885d10ef1c4ef031b836a8db4a1898e3e41906b8f163c38660d1c97d3a73d5"


def jsonable(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {(",".join(map(str, k)) if isinstance(k, tuple) else str(k)):
                jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [jsonable(v) for v in value]
    return value


def link_type(edge, cells):
    link_edges = [tuple(v for v in cell["vertices"] if v not in edge)
                  for cell in cells if set(edge).issubset(cell["vertices"])]
    vertices = set(v for pair in link_edges for v in pair)
    adjacency = {v: set() for v in vertices}
    for a, b in link_edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    seen = {next(iter(vertices))}
    while True:
        enlarged = seen | set().union(*(adjacency[v] for v in seen))
        if enlarged == seen:
            break
        seen = enlarged
    degrees = sorted(len(adjacency[v]) for v in vertices)
    if seen != vertices:
        return "disconnected"
    if all(d == 2 for d in degrees):
        return "circle"
    if degrees[:2] == [1, 1] and all(d == 2 for d in degrees[2:]):
        return "interval"
    return "other"


def main():
    checks = []
    names = set()

    def check(name, predicate, evidence=None, kind="numerical"):
        if name in names:
            raise AssertionError("duplicate check: " + name)
        names.add(name)
        passed = bool(predicate)
        checks.append({"name": name, "passed": passed, "kind": kind,
                       "evidence": jsonable(evidence)})
        if not passed:
            raise AssertionError(name + ": " + str(evidence))

    near = lambda a, b: bool(np.allclose(a, b, atol=2e-11, rtol=2e-12))
    frozen = hashlib.sha256((ROOT / "FROZEN_MODEL_v1.md").read_bytes()).hexdigest()
    check("frozen specification SHA256", frozen == FROZEN_SHA256, frozen, "provenance")
    check("MSB controller record indexing", np.array_equal(record_z(1), [1, 1, 1, 1, -1])
          and np.array_equal(record_z(16), [-1, 1, 1, 1, 1]), kind="exact")

    # Exact algebraic regular-control certificate.  acos is decreasing on [-1,1].
    # For edge 2r, Gram=r²(2I+2J), det=32r^6.  Internal cos(theta)=1/3<1/2.
    exact_gram = [[4, 2, 2], [2, 4, 2], [2, 2, 4]]
    det = (4 * (4 * 4 - 2 * 2) - 2 * (2 * 4 - 2 * 2)
           + 2 * (2 * 2 - 4 * 2))
    check("regular Gram determinant exactly32", det == 32, exact_gram, "exact")
    check("regular solid-angle gap strictly positive by cosine order",
          Fraction(1, 3) < Fraction(1, 2),
          "theta=acos(1/3)>pi/3; gap/r=6theta/pi-2>0", "exact")
    check("regular weighted-solid-angle identity exact coefficients",
          Fraction(4, 1) - Fraction(6, 1) == -2
          and Fraction(4, 2) * 3 == 6,
          "4-6(pi-theta)/pi = 4(3theta-pi)/(2pi)", "exact")
    regular = simplex_geometry(np.ones(4))
    theta = math.acos(1 / 3)
    check("regular analytic dihedral, width and volume",
          near(list(regular["dihedrals"].values()), theta)
          and near(regular["V1"], 6 * (math.pi - theta) / math.pi)
          and near(regular["V"], 2 * math.sqrt(2) / 3),
          {"V1": regular["V1"], "V": regular["V"], "gap": regular["service_gap"]})

    records = []
    for index in range(32):
        rec = geometry_for_record(record_z(index))
        prefix = f"record{index:02d} "
        cells = rec["cells"]
        check(prefix + "native hopping probabilities and fixed costs",
              near(rec["p"], (1 + rec["z"] * np.sin(.1)) / 2)
              and near(rec["r"] * rec["p"], 1)
              and np.all((rec["p"] > 0) & (rec["p"] < 1)))
        check(prefix + "all three Gram matrices positive definite",
              all(c["gram_eigenvalues"][0] > 0 for c in cells),
              [float(c["gram_eigenvalues"][0]) for c in cells])
        check(prefix + "Gram coordinates reconstruct every priced edge",
              all(near(np.linalg.norm(c["coordinates"][i] - c["coordinates"][j]), l)
                  for c in cells for (i, j), l in c["lengths"].items()))
        check(prefix + "areas independently match Heron",
              all(near(c["face_areas"][f], c["face_heron_areas"][f])
                  for c in cells for f in c["face_areas"]))
        check(prefix + "volumes independently match coordinate determinant",
              all(near(c["V"], abs(np.linalg.det(np.array(
                  [c["coordinates"][v] for v in c["vertices"][1:]]))) / 6)
                  for c in cells))
        check(prefix + "three shared faces and six boundary faces",
              len(rec["interior_faces"]) == 3 and len(rec["boundary_faces"]) == 6
              and len(rec["edge_cells"]) == 10, kind="exact")
        check(prefix + "all shared-face metrics and areas agree",
              all(near(cells[ks[0]]["face_areas"][f], cells[ks[1]]["face_areas"][f])
                  and all(near(cells[ks[0]]["lengths"][e], cells[ks[1]]["lengths"][e])
                          for e in combinations(f, 2))
                  for f, ks in rec["face_cells"].items() if len(ks) == 2))
        check(prefix + "triangle service matches every geometric V1",
              all(near(rec["face_V1"][f], rec["face_service"][f])
                  for f in rec["face_V1"]))
        restrictions = []
        for f, ks in rec["face_cells"].items():
            shared_sum = sum(rec["r"][v] for v in f)
            for k in ks:
                total = cells[k]["service_full"]
                e = shared_sum / total
                restrictions.append(near(total * e, shared_sum)
                                    and near([rec["r"][v] / total / e for v in f],
                                             [rec["r"][v] / shared_sum for v in f]))
        check(prefix + "normalized singleton restrictions and scales", all(restrictions))
        check(prefix + "only central edge interior; valid hinge links",
              rec["interior_edges"] == ((0, 1),)
              and link_type((0, 1), cells) == "circle"
              and all(link_type(e, cells) == "interval" for e in rec["boundary_edges"]),
              kind="exact")
        check(prefix + "solid angles agree by independent formulas",
              all(near(c["solid_angles"][v], c["solid_angles_from_dihedrals"][v])
                  for c in cells for v in c["vertices"]))
        check(prefix + "strict full-label mismatch in every tetrahedron",
              all(c["service_gap"] > 0 and min(c["solid_angles"].values()) > 0
                  for c in cells), [c["service_gap"] for c in cells])
        check(prefix + "exactly derived solid-angle gap identity",
              all(near(c["service_gap"], c["gap_solid_angles"]) for c in cells))
        check(prefix + "Regge alternating valuation including boundary",
              near(2 * np.pi * rec["geometric_valuation"], rec["Q"] + rec["Q_boundary"]))
        check(prefix + "service valuation has precisely summed local defect",
              near(rec["service_valuation"] - rec["geometric_valuation"], rec["service_gap"]))
        check(prefix + "proper boundary subtraction retains service defect",
              near(rec["service_after_boundary_subtraction"],
                   rec["regge_after_boundary_subtraction"] + rec["service_gap"]))
        check(prefix + "all recorded observables finite",
              all(np.isfinite(rec[k]) for k in ("V", "A", "Q", "service_gap")))
        records.append({"index": index, **rec})
    table = geometry_table()
    check("public table agrees with records and preserves basis order",
          all(near(table[k], [r[k] for r in records]) for k in ("V", "A", "Q", "service_gap"))
          and np.array_equal(table["z"], [r["z"] for r in records]))
    check("fixed constituent number admits distinct branch volume area curvature",
          all(np.ptp(table[k]) > 0 for k in ("V", "A", "Q")),
          {k: float(np.ptp(table[k])) for k in ("V", "A", "Q")})
    # No new physical record: this verifies that positive arm costs alone do not imply Gram positivity.
    rejected = False
    try:
        simplex_geometry([1, 10, 10, 10])
    except ValueError:
        rejected = True
    check("mathematical non-Euclidean arm tuple rejected", rejected)
    report = {
        "scope": "frozen32-record wire geometry, not a full Euclidean spectral realization",
        "frozen_sha256": frozen,
        "source_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in (Path(__file__), Path(__file__).with_name("geometry.py"))},
        "all_passed": all(c["passed"] for c in checks), "check_count": len(checks),
        "checks": checks, "regular_control": regular,
        "regular_exact_certificate": {
            "Gram": exact_gram, "determinant": det,
            "dihedral": "acos(1/3)", "volume": "2sqrt(2)/3",
            "V1": "6(pi-acos(1/3))/pi",
            "gap": "6acos(1/3)/pi-2>0 since1/3<1/2",
            "status": "analytic normalization control, not an extra physical model",
        },
        "ranges": {k: [float(table[k].min()), float(table[k].max())]
                   for k in ("V", "A", "Q", "service_gap")},
        "records": records,
    }
    destination = ROOT / "data" / "geometry_reproduction.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(jsonable(report), indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"checks": len(checks), "passed": report["all_passed"],
                      "output": str(destination)}))


if __name__ == "__main__":
    main()
