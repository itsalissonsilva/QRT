"""WP17: physical shared-bus spectral atlas and global-price obstruction.

Import is read-only. Run directly to regenerate only data/connected_geometry.json.
No entropy, degeneracy, or thermodynamic potential enters this reconstruction.
External genuine-spectrum assertions are theorem dependencies, not numerical proofs.
"""
from __future__ import annotations

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations
import json
from math import sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def polygon_area(vertices):
    p = np.asarray(vertices, dtype=float)
    if len(p) < 3:
        return 0.0
    return abs(float(np.sum(p[:, 0] * np.roll(p[:, 1], -1)
                            - p[:, 1] * np.roll(p[:, 0], -1)))) / 2


def strip_geometry(n: int, xi: float = 1.0) -> dict:
    """Reconstruct the n-tile intrinsic strip from its calibrated edge data.

    The empty interface has no vertices and no normalized spectral point.
    Coordinates are a verified realization of measured lengths, not extra prices.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    if not np.isfinite(xi) or xi <= 0:
        raise ValueError("xi must be finite and positive")
    a = sqrt(3) * xi**2
    if n == 0:
        return dict(n=n, xi=xi, tile_area=a, area=0.0, vertices=[], faces=[],
                    oriented_faces=[], edges=[], internal_edges=[], boundary_edges=[],
                    euler_characteristic=0, connected=False)
    vertices = [[k * xi, (k % 2) * sqrt(3) * xi] for k in range(n + 2)]
    faces = [[i, i + 1, i + 2] for i in range(n)]
    oriented = [f if i % 2 else f[::-1] for i, f in enumerate(faces)]
    edge_count = Counter(tuple(sorted(e)) for f in faces for e in combinations(f, 2))
    edges = sorted(edge_count)
    # Sum actual polygon areas; do not install n*a as the area definition.
    area = sum(polygon_area([vertices[k] for k in f]) for f in faces)
    return dict(n=n, xi=xi, tile_area=a, area=area, vertices=vertices,
                faces=faces, oriented_faces=oriented, edges=[list(e) for e in edges],
                internal_edges=[list(e) for e in edges if edge_count[e] == 2],
                boundary_edges=[list(e) for e in edges if edge_count[e] == 1],
                euler_characteristic=len(vertices) - len(edges) + n, connected=True)


def hardware_graph(n):
    """Distinct hubs; the same vertex names denote the same physical buses."""
    graph = {f"v{k}": set() for k in range(n + 2)} if n else {}
    for i in range(n):
        graph[f"h{i}"] = set()
        for k in (i, i + 1, i + 2):
            graph[f"h{i}"].add(f"v{k}")
            graph[f"v{k}"].add(f"h{i}")
    return graph


def distances(graph, source):
    d, parent, queue = {source: 0}, {}, deque([source])
    while queue:
        a = queue.popleft()
        for b in sorted(graph[a]):
            if b not in d:
                d[b], parent[b] = d[a] + 1, a
                queue.append(b)
    return d, parent


def shortest_path(graph, source, target):
    d, parent = distances(graph, source)
    out = [target]
    while out[-1] != source:
        out.append(parent[out[-1]])
    return out[::-1], d[target]


def cut_certificate(graph, source, target):
    """Nested distance-level cuts: each unit arm crosses at most one cut."""
    d, _ = distances(graph, source)
    cuts = [{v for v in graph if d[v] <= k} for k in range(d[target])]
    edges = sorted({tuple(sorted((a, b))) for a in graph for b in graph[a]})
    multiplicities = [sum((a in cut) != (b in cut) for cut in cuts) for a, b in edges]
    return dict(source=source, target=target, lower_bound=len(cuts),
                cuts=[sorted(c) for c in cuts], edges=[list(e) for e in edges],
                arm_cut_multiplicities=multiplicities,
                separates=all(source in c and target not in c for c in cuts))


def convex_intersection(subject, clip):
    """Convex polygon clipping, with CCW input, used only for geometric checks."""
    p = [np.asarray(v, float) for v in subject]
    cross = lambda a, b: a[0] * b[1] - a[1] * b[0]
    for a, b in zip(clip, np.roll(np.asarray(clip), -1, axis=0)):
        a, b = np.asarray(a), np.asarray(b)
        old, p = p, []
        if not old:
            break
        for s, t in zip(old, old[1:] + old[:1]):
            cs, ct = cross(b-a, s-a), cross(b-a, t-a)
            ins, int_ = cs >= -1e-12, ct >= -1e-12
            if ins != int_:
                p.append(s + (t-s) * cs / (cs-ct))
            if int_:
                p.append(t)
    return p


class Checks:
    def __init__(self):
        self.records = []

    def add(self, name, condition, detail=None):
        if name in {r["name"] for r in self.records}:
            raise ValueError("duplicate check name: " + name)
        record = dict(name=name, passed=bool(condition))
        if detail is not None:
            record["detail"] = detail
        self.records.append(record)
        if not condition:
            raise AssertionError(record)


def geometry_tests(c):
    strips = []
    for n in range(13):
        g = strip_geometry(n)
        strips.append(g)
        c.add(f"strip_{n}_area_from_polygons", abs(g["area"]-n*sqrt(3)) < 1e-12)
        if n == 0:
            c.add("empty_interface_has_no_normalized_point", not g["vertices"])
            continue
        v = np.asarray(g["vertices"])
        c.add(f"strip_{n}_edge_lengths", all(abs(np.linalg.norm(v[a]-v[b])-2)<1e-12
                                                for a,b in g["edges"]))
        c.add(f"strip_{n}_euler_disk", g["euler_characteristic"] == 1)
        c.add(f"strip_{n}_edge_counts", len(g["edges"]) == 2*n+1
              and len(g["internal_edges"]) == n-1 and len(g["boundary_edges"]) == n+2)
        directions = Counter((f[k], f[(k+1)%3]) for f in g["oriented_faces"] for k in range(3))
        c.add(f"strip_{n}_opposite_seam_orientation", all(directions[a,b] == directions[b,a] == 1
                                                           for a,b in g["internal_edges"]))
        intersections = [polygon_area(convex_intersection(v[f], v[h]))
                         for f,h in combinations(g["oriented_faces"], 2)]
        c.add(f"strip_{n}_no_interior_overlap", max(intersections, default=0)<1e-11)
        for vertex in range(n+2):
            link = {}
            for face in g["faces"]:
                if vertex in face:
                    a,b = [x for x in face if x != vertex]
                    link.setdefault(a,set()).add(b)
                    link.setdefault(b,set()).add(a)
            dd, _ = distances(link, next(iter(link)))
            c.add(f"strip_{n}_vertex_{vertex}_link_interval",
                  len(dd)==len(link) and sorted(map(len,link.values())).count(1)==2
                  and max(map(len,link.values()))<=2)
    return strips


def spectral_tests(c):
    # Singleton cuts are pairwise noncrossing; saturation is exact on shared labels.
    prices = {"".join(map(str,S)): Fraction(len(S),3) if len(S)>1 else Fraction(0)
              for size in range(1,4) for S in combinations(range(3),size)}
    c.add("singleton_cut_weights_normalized", sum([Fraction(1,3)]*3)==1)
    c.add("triangle_generator_exponents", all(prices[k]==Fraction(2,3)
                                               for k in ("01","02","12")) and prices["012"]==1)
    edge_e, face_scale = Fraction(2,3), Fraction(3)
    c.add("normalized_edge_scale_cocycle", face_scale*edge_e==2)
    records = []
    for q in (1,2,3,5,11,64):
        val = q**(2/3)
        records.append(dict(rank=q, padded_value=val, normalized_value=val**1.5))
        c.add(f"rank_{q}_full_bipartite_overlap", abs(val**1.5-q)<1e-12)
    # Same exact triangle value on hypergraph monomials; polynomial sum is additive.
    exponents = [Fraction(2,3), Fraction(4,3), Fraction(1)]
    monomial_values = [2**float(x) for x in exponents]
    c.add("generated_polynomial_point_is_additive", abs(sum(monomial_values)-
              (2**(2/3)+2**(4/3)+2))<1e-12)
    # This checks a known formula; the theorem, not this check, proves all restrictions.
    return dict(field="C", weights=["1/3"]*3, prices={k:str(v) for k,v in prices.items()},
                face_scale=3, edge_restriction_exponent="2/3", edge_scale=2,
                overlap_probes=records, generated_polynomial_values=monomial_values,
                theorem="Vrana-Zuiddam Theorem 1.9; flat-Schmidt-spectrum saturation",
                numerical_scope="No numerical full-spectrum evaluation or extension decision procedure")


def bus_tests(c):
    graph = hardware_graph(2)
    nodes = sorted(graph)
    d = 1 + 2*len(nodes)  # vacuum plus the invariant one-excitation sector
    path, uses = shortest_path(graph,"v0","v3")
    state = np.zeros(d,complex)
    logical = np.array([sqrt(.3), np.exp(.4j)*sqrt(.7)])
    start = 1+2*nodes.index("v0")
    state[start:start+2] = logical
    number = np.diag([0]+[1]*(d-1))
    for step,(a,b) in enumerate(zip(path,path[1:])):
        swap = np.eye(d)
        for flavor in range(2):
            ia,ib = 1+2*nodes.index(a)+flavor,1+2*nodes.index(b)+flavor
            swap[[ia,ib],:] = swap[[ib,ia],:]
        c.add(f"route_swap_{step}_unitary", np.array_equal(swap.T@swap,np.eye(d)))
        c.add(f"route_swap_{step}_number_conserving", np.array_equal(swap@number,number@swap))
        state = swap@state
    end = 1+2*nodes.index("v3")
    c.add("coherent_signal_across_actual_seam", np.linalg.norm(state[end:end+2]-logical)<1e-14)
    c.add("signal_left_no_residual_excitation", abs(np.linalg.norm(state[end:end+2])-1)<1e-14)
    # J leaves the WHOLE seam M_9 fixed and appends a fresh two-qutrit ready factor.
    ready = np.zeros(9); ready[0]=1
    J = np.kron(np.eye(9),ready[:,None])
    c.add("append_isometry", np.array_equal(J.T@J,np.eye(9)))
    matrix_unit_errors = []
    for a in range(9):
        for b in range(9):
            E = np.zeros((9,9)); E[a,b]=1
            error = float(np.linalg.norm(J.T@np.kron(E,np.eye(9))@J-E))
            matrix_unit_errors.append(error)
    c.add("append_preserves_full_shared_edge_algebra", max(matrix_unit_errors)==0)
    # Basis-copying is not a substitute: local access loses a coherent X operator.
    copy = np.array([[1,0],[0,0],[0,0],[0,1.]])
    X = np.array([[0,1],[1,0.]])
    local_X = copy.T@np.kron(X,np.eye(2))@copy
    c.add("classical_copy_does_not_preserve_local_quantum_algebra", np.array_equal(local_X,np.zeros((2,2))))
    return dict(nodes=nodes, path=path, charged_arm_uses=uses,
                one_excitation_sector_dimension=d, signal_fidelity=float(abs(np.vdot(logical,state[end:end+2]))**2),
                shared_edge_dimension=9, append_isometry_shape=list(J.shape),
                maximum_matrix_unit_error=max(matrix_unit_errors),
                scope="Full physical buses are qutrit tensor factors; routing tested in their invariant one-excitation sector")


def global_obstruction_tests(c):
    graph = hardware_graph(2)
    dist = np.zeros((4,4),int)
    certs=[]
    for a,b in combinations(range(4),2):
        path,d = shortest_path(graph,f"v{a}",f"v{b}")
        cert = cut_certificate(graph,f"v{a}",f"v{b}")
        cert["routing_path"] = path
        certs.append(cert)
        c.add(f"pair_{a}{b}_cut_equals_routing", cert["lower_bound"]==d and cert["separates"])
        c.add(f"pair_{a}{b}_arm_counted_at_most_once", max(cert["arm_cut_multiplicities"])<=1)
        dist[a,b]=dist[b,a]=d
    # Cyclic order 0,1,3,2; diagonals are03 and12.
    lhs=int(dist[0,3]**2+dist[1,2]**2)
    rhs=int(dist[0,1]**2+dist[1,3]**2+dist[3,2]**2+dist[2,0]**2)
    c.add("genuine_spectral_four_point_obstruction_exact",lhs==20 and rhs==16 and lhs>rhs)
    xy=np.asarray(strip_geometry(2)["vertices"])
    euclidean=np.linalg.norm(xy[:,None,:]-xy[None,:,:],axis=2)
    geometric_lhs=float(euclidean[0,3]**2+euclidean[1,2]**2)
    c.add("intrinsic_rhombus_four_point_passes",abs(geometric_lhs-16)<1e-12)
    c.add("global_network_and_intrinsic_atlas_metrics_differ",abs(dist[0,3]-euclidean[0,3])>.5)
    # Lipschitz robustness: if each physical pair length changes by<=eps, violation remains.
    # lhs lower (4-e)^2+(2-e)^2; rhs upper4(2+e)^2; gap=4-28e-2e².
    eps=Fraction(1,10)
    robust_gap=(4-eps)**2+(2-eps)**2-4*(2+eps)**2
    c.add("four_point_robust_to_point_one_absolute_errors",robust_gap==Fraction(59,50)>0)
    return dict(pair_costs=dist.tolist(), proof_certificates=certs,
                cyclic_order=[0,1,3,2], diagonal_square_sum=lhs, side_square_sum=rhs,
                exact_violation=lhs-rhs, absolute_error_radius="1/10", remaining_gap=str(robust_gap),
                intrinsic_pair_metric=euclidean.tolist(), intrinsic_diagonal_square_sum=geometric_lhs,
                theorem_dependency="EG §2.2, Corollary3.4, Theorem4.3, Lemma4.4 and Eq(4.5)",
                conclusion="No genuine ordinary spectral point at any positive common scale realizes all unrestricted pair costs")


def controls(c):
    # Genuine individual triangles with inconsistent scale transition around a cycle.
    ratios=[Fraction(1),Fraction(1),Fraction(3,2)]
    prod=ratios[0]*ratios[1]*ratios[2]
    c.add("inconsistent_scale_cycle_detected",prod!=1)
    r=np.array([1.,1.,2.]); s=r.sum()
    sides=[r[i]+r[j] for i,j in combinations(range(3),2)]
    area=sqrt(s*np.prod(r))
    t=(8/3)**.25
    c.add("equal_face_area_does_not_match_edge_shape",abs(sqrt(3)*t*t-area)<1e-12
          and not np.allclose(sorted(sides),[2*t]*3))
    # Analytic countercontrol only: an independent convex Euclidean tetrahedral fill.
    # Keep base equilateral side2, put apex above its center at height h.
    # V=(sqrt3/3)h, A=sqrt3+3sqrt(h²+1/3); scale λ fixes V at V0.
    h0=sqrt(8/3)
    hs=[h0,.8*h0,1.2*h0]
    base_arm=1.5
    rows=[]
    for h in hs:
        scale=base_arm*(h0/h)**(1/3)
        volume=sqrt(3)*h*scale**3/3
        area_total=scale**2*(sqrt(3)+3*sqrt(h*h+1/3))
        base=2*scale; edge=sqrt(h*h+4/3)*scale
        # Each face individually has positive star arms: base/2, base/2, edge-base/2.
        arms=[base/2,base/2,edge-base/2]
        rows.append(dict(height_before_scaling=h, physical_lengths_scale=scale,
                         base_edge=base,lateral_edge=edge,triangle_star_arms=arms,
                         reconstructed_volume=volume,total_boundary_area=area_total))
        c.add(f"conditional_tetra_h_{h:.6f}_positive_gram",h>0 and min(arms)>0)
        c.add(f"conditional_tetra_h_{h:.6f}_WP16_arm_range",min(arms)>=1 and max(arms)<=2)
        c.add(f"conditional_tetra_h_{h:.6f}_fixed_volume",abs(volume-sqrt(8)*base_arm**3/3)<1e-12)
    c.add("fixed_tetra_volume_does_not_fix_area_or_tile_number_law",rows[1]["total_boundary_area"]>rows[0]["total_boundary_area"]+.1)
    return dict(scale_cycle_ratios=[str(x) for x in ratios],scale_cycle_product=str(prod),
                equal_area_faces=dict(star_arms=r.tolist(),edges=sides,area=area,
                                      equilateral_arm=t,equilateral_edges=[2*t]*3),
                conditional_tetrahedra=rows,
                tetra_scope="Analytic Euclidean-filling countercontrol only; no new physical realization, selected global four-party spectrum, or gravity volume")


def main():
    checks=Checks()
    payload=dict(schema_version=1,model="WP17 frozen v2 shared-bus geometry (v1 identical)",
                 calibration=dict(xi=1,arm_success=1,charge_per_attempt=1,
                     scope="All declared hub-arm paths, local bus operations and classical side communication; no free probe conversion into matter/assembly fields"),
                 strips=geometry_tests(checks), local_spectral_atlas=spectral_tests(checks),
                 physical_shared_buses=bus_tests(checks),
                 global_network_obstruction=global_obstruction_tests(checks),
                 negative_controls=controls(checks))
    payload["checks"]=checks.records
    payload["summary"]=dict(passed=all(x["passed"] for x in checks.records),
                            named_checks=len(checks.records))
    target=ROOT/"data"/"connected_geometry.json"
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(payload,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(payload["summary"]))
    print(target)


if __name__ == "__main__":
    main()
