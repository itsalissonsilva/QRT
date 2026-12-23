"""Small independent consolidation checks. Reads/writes only WP-Final.

No archived experiment is imported or executed. Numerical assertions are finite
evidence; Fraction assertions separately certify exact elementary identities.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import json
import math
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def simplex_volume(points):
    q = len(points) - 1
    if q == 0:
        return 1.0
    edges = points[1:] - points[0]
    return math.sqrt(max(0.0, float(np.linalg.det(edges @ edges.T)))) / math.factorial(q)


def simplex_data(vertices, distances):
    """Dihedrals from orthogonal projections away from each hinge span."""
    m = len(vertices) - 1
    sq = np.array([[0 if i == j else distances[tuple(sorted((i, j)))]**2
                    for j in vertices] for i in vertices])
    gram = (sq[0, 1:, None] + sq[None, 0, 1:] - sq[1:, 1:]) / 2
    points = np.vstack((np.zeros(m), np.linalg.cholesky(gram)))
    result = {}
    for omitted in combinations(range(m + 1), 2):
        ids = [i for i in range(m + 1) if i not in omitted]
        hp = points[ids]
        base = hp[0]
        if len(hp) > 1:
            basis, _ = np.linalg.qr((hp[1:] - base).T)
        else:
            basis = np.zeros((m, 0))
        a, b = (points[i] - base for i in omitted)
        a = a - basis @ (basis.T @ a)
        b = b - basis @ (basis.T @ b)
        theta = math.acos(float(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))
        key = tuple(vertices[i] for i in ids)
        result[key] = (simplex_volume(hp), theta)
    return result


def evaluate_complex(tops, distances):
    tops = sorted(set(tuple(sorted(s)) for s in tops))
    d = len(tops[0]) - 1
    facets = sorted({f for s in tops for f in combinations(s, d)})
    hinges = sorted({h for s in tops for h in combinations(s, d - 1)})
    angles = {h: [] for h in hinges}
    volumes = {}
    top_sum = 0.0
    for s in tops:
        local = simplex_data(s, distances)
        top_sum += sum(v * (math.pi - theta) / (2 * math.pi) for v, theta in local.values())
        for h, (v, theta) in local.items():
            angles[h].append(theta)
            volumes[h] = v
    facet_sum = sum(sum(volumes[h] for h in combinations(f, d - 1)) / 2 for f in facets)
    hinge_sum = sum(volumes.values())
    boundary_facets = [f for f in facets if sum(set(f) <= set(s) for s in tops) == 1]
    rows = []
    for h in hinges:
        chi = sum(set(h) <= set(f) for f in facets) - len(angles[h])
        boundary = any(set(h) <= set(f) for f in boundary_facets)
        euler_defect = 2 * math.pi - math.pi * chi - sum(angles[h])
        naive_defect = (math.pi if boundary else 2 * math.pi) - sum(angles[h])
        rows.append(dict(hinge=h, link_chi=chi, volume=volumes[h],
                         euler_defect=euler_defect, naive_defect=naive_defect))
    return dict(dimension=d, top_count=len(tops), alternating=top_sum-facet_sum+hinge_sum,
                euler_sum=sum(r['volume']*r['euler_defect'] for r in rows),
                naive_sum=sum(r['volume']*r['naive_defect'] for r in rows), hinges=rows)


def main():
    checks = []
    names = set()
    def check(name, condition, kind='numerical'):
        if name in names:
            raise ValueError('Duplicate check name: ' + name)
        names.add(name)
        checks.append(dict(name=name, kind=kind, passed=bool(condition)))
        if not condition:
            raise AssertionError(name)

    cases = {}
    for d in (2, 3, 4):
        unit = lambda tops: {e: 1.0 for s in tops for e in combinations(s, 2)}
        single = [tuple(range(d+1))]
        closed = list(combinations(range(d+2), d+1))
        hinge = tuple(range(d-1))
        nonmanifold = [hinge+(d-1,d), hinge+(d+1,d+2)]
        for label, tops in [('single', single), ('closed', closed), ('nonmanifold', nonmanifold)]:
            key = f'd{d}_{label}'
            z = evaluate_complex(tops, unit(tops))
            cases[key] = z
            check(key+' Euler-link equality', abs(2*math.pi*z['alternating']-z['euler_sum']) < 2e-12)
            if label != 'nonmanifold':
                check(key+' manifold normalization', abs(z['naive_sum']-z['euler_sum']) < 2e-12)
            else:
                hv = next(r['volume'] for r in z['hinges'] if tuple(r['hinge']) == hinge)
                check(key+' exact missing-link coefficient', abs(z['naive_sum']-z['euler_sum']-math.pi*hv) < 2e-12)
            scale = 1.7
            scaled = evaluate_complex(tops, {e: scale for e in unit(tops)})
            check(key+' homogeneity', abs(scaled['alternating']-scale**(d-2)*z['alternating']) < 5e-12)
        # Kuhn triangulations of independently embedded unit cubes.
        points = np.array(list(product((0, 1), repeat=d)), float)
        lookup = {tuple(x): i for i, x in enumerate(points)}
        tops = []
        for perm in permutations(range(d)):
            x = np.zeros(d)
            s = [lookup[tuple(x)]]
            for j in perm:
                x[j] = 1
                s.append(lookup[tuple(x)])
            tops.append(tuple(sorted(s)))
        distances = {e: float(np.linalg.norm(points[e[0]]-points[e[1]]))
                     for s in tops for e in combinations(s, 2)}
        z = evaluate_complex(tops, distances)
        cases[f'd{d}_cube'] = z
        check(f'd{d} cube Euler-link equality', abs(2*math.pi*z['alternating']-z['euler_sum']) < 3e-11)
        check(f'd{d} cube intrinsic volume', abs(z['alternating']-math.comb(d, 2)) < 3e-12)
        check(f'd{d} cube manifold normalization', abs(z['naive_sum']-z['euler_sum']) < 3e-11)

    exact = {}
    c_face, exponent = F(3), F(2,3)
    check('regional calibrated scale', c_face*exponent == 2, 'exact_rational')
    e_wu, e_uv = F(3,5), F(2,3)
    check('nested restriction exponent', (1/e_uv)*(1/e_wu) == 1/(e_wu*e_uv), 'exact_rational')
    check('nontrivial scale holonomy', F(1)*F(1)*F(3,2) != 1, 'exact_rational')
    check('connected service four-point obstruction', F(4)**2+F(2)**2 > 4*F(2)**2, 'exact_rational')
    eps = F(1,10)
    robust = (4-eps)**2+(2-eps)**2-4*(2+eps)**2
    check('robust four-point margin', robust == F(59,50), 'exact_rational')
    exact['four_point_margin'] = str(robust)
    check('raw cut mean direct-sum failure', 3 > 2*math.sqrt(2))
    # Unit-radius ball, gamma=2 r^k delta, divide all area/curvature integrals by 4pi.
    # DR=-4 Delta r^k=-4 k(k+1)r^(k-2); w=(1-r^2)/2.
    radial = []
    for k in (0, 2, 4, 6):
        d_area = F(2)
        d_volume = F(3,k+3)
        geometric = d_area-2*d_volume
        curvature_weighted = F(0) if k == 0 else F(2*k*(k+1))*(F(1,2*(k+1))-F(1,2*(k+3)))
        check(f'radial conformal k{k} weighted identity', geometric == curvature_weighted, 'exact_rational')
        radial.append(dict(power=k, geometric=str(geometric), weighted=str(curvature_weighted)))
    # Constant-R replacement calibrates k=2, but fails for k=4.
    unweighted_2, unweighted_4 = F(-8), F(-16)
    constant_factor = F(4,5)/unweighted_2
    check('unweighted constant-curvature shortcut fails for varying R',
          constant_factor*unweighted_4 != F(8,7), 'exact_rational')
    # Check interior/boundary conventions on a unit ball: V1=4, H integral=8pi.
    check('sphere V1 versus trace mean curvature', abs(8*math.pi/(2*math.pi)-4) < 1e-14)

    output = dict(scope='Independent finite checks only; no archived scripts imported or run.',
                  validation=dict(passed=True, count=len(checks), checks=checks),
                  complex_cases=cases, exact_certificates=exact, radial_conformal=radial,
                  no_claims=['No spectral point oracle', 'No continuum or derivative-limit proof',
                             'No physical curved bulk realization'])
    dest = ROOT/'data'/'spectral_geometry_reproduction.json'
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps(output, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(dict(passed=True, count=len(checks), output=str(dest))))


if __name__ == '__main__':
    main()
