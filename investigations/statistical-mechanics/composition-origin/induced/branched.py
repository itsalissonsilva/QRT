"""Sew actual 4-simplex copies along a tetrahedron and integrate hinge deficits."""

from itertools import combinations
from pathlib import Path
import argparse
import json
import numpy as np


class Groups:
    def __init__(self):
        self.nodes = {}

    def find(self, x):
        parent = self.nodes.setdefault(x, x)
        if parent != x:
            self.nodes[x] = self.find(parent)
        return self.nodes[x]

    def join(self, x, y):
        self.nodes[self.find(x)] = self.find(y)


def angles(vertices, arms):
    lengths = np.array([[0.0 if a == b else arms[a]+arms[b] for a in vertices]
                        for b in vertices])
    gram = (lengths[0,1:,None]**2 + lengths[None,0,1:]**2 - lengths[1:,1:]**2)/2
    coords = np.vstack((np.zeros(4), np.linalg.cholesky(gram)))
    basis = np.linalg.inv(np.column_stack((np.ones(5),coords)))[1:,:].T
    normal = basis/np.linalg.norm(basis,axis=1)[:,None]
    result = {}
    for i,j in combinations(range(5),2):
        h = tuple(v for k,v in enumerate(vertices) if k not in (i,j))
        ta,tb,tc = [coords[vertices.index(v)] for v in h]
        edges = np.stack([tb-ta, tc-ta])
        area = np.sqrt(np.linalg.det(edges @ edges.T))/2
        result[h] = (area, np.arccos(np.clip(-normal[i]@normal[j], -1, 1)))
    return result


def curvature(arms, copies):
    labels = range(6)
    cells = [tuple(v for v in labels if v != j) for j in labels]
    branch = set(combinations(range(4),3))
    incidence = [angles(c, arms) for c in cells]
    groups = Groups()
    for s in range(copies):
        for j,k in combinations(labels,2):
            target = (s+int((j,k) == (4,5))) % copies
            face = set(cells[j]).intersection(cells[k])
            for h in combinations(sorted(face),3):
                groups.join((s,j,h),(target,k,h))
    hinges = {}
    for s in range(copies):
        for j,block in enumerate(incidence):
            for h,(area, dihedral) in block.items():
                key = groups.find((s,j,h))
                if key not in hinges:
                    hinges[key] = [area, 0, h in branch]
                assert np.isclose(hinges[key][0], area)
                hinges[key][1] += dihedral
    total = sum(2*area*(2*np.pi-angle) for area,angle,_ in hinges.values())
    cut_area = sum(area for area,_,branched in hinges.values() if branched)
    return total, cut_area, hinges


def run():
    arms = np.array([1.1,1.26,1.19,1.27,1.22,1.15])  # reciprocal port success rates
    dx = np.array([0.11,-0.07,0.06,-0.03,0.04,-0.02])
    dt = 1e-4
    def shifted(t, copies):
        return curvature(arms+t*dx,copies)
    r1, area, native = shifted(0,1)
    rp, ap, hp = shifted(dt,1)
    rm, am, hm = shifted(-dt,1)
    da = (ap-am)/(2*dt)
    # The unreplicated curvature derivative from independent hinge-area changes.
    schlafli = sum(2*(2*np.pi-v[1])*(hp[h][0]-hm[h][0])/(2*dt)
                   for h,v in native.items())
    assert np.isclose((rp-rm)/(2*dt), schlafli, atol=1e-8, rtol=1e-7)
    rows = []
    for n in (2,3,4):
        rn, an, hn = shifted(0,n)
        got = rn-n*r1
        expect = 4*np.pi*(1-n)*area
        got_slope = ((shifted(dt,n)[0]-shifted(-dt,n)[0])/(2*dt)
                     -n*(rp-rm)/(2*dt))
        assert len(hn) == n*(len(native)-4)+4
        assert np.isclose(an,area) and abs(got-expect)<1e-10
        assert np.isclose(got_slope,4*np.pi*(1-n)*da,atol=1e-7)
        rows.append(dict(copies=n, hinge_classes=len(hn), sewn_curvature_excess=got,
                         from_independent_areas=expect, sewn_area_response=got_slope,
                         from_price_response=4*np.pi*(1-n)*da))
    return dict(arm_costs=arms.tolist(), price_tangent=dx.tolist(), branch_area=area,
                branch_area_derivative=da, base_curvature=r1, base_derivative=(rp-rm)/(2*dt),
                schlafli_from_areas=schlafli, covers=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    out = json.dumps(run(),indent=2)
    if args.write:
        Path(__file__).with_name("branched.json").write_text(out+"\n",encoding="utf-8")
    print(out)
