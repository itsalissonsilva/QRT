"""Euclidean simplicial curvature; continuation code, independent of tensor pricing.

Intrinsic volumes use Vol_d(K+r B)=sum_k kappa_(d-k) V_k(K) r^(d-k).
All lengths are consistent on shared faces. No global embedding is required.
"""
from itertools import combinations, permutations, product
from math import factorial, pi
import numpy as np


def faces(simplex, size):
    return [tuple(sorted(f)) for f in combinations(simplex, size)]


def edge_lengths(points, simplices):
    return {e: float(np.linalg.norm(points[e[0]]-points[e[1]]))
            for s in simplices for e in faces(s, 2)}


def coordinates(simplex, lengths):
    s = tuple(simplex)
    q = np.array([[0 if a == b else lengths[tuple(sorted((a,b)))]**2
                   for b in s] for a in s])
    gram = (q[0, 1:, None] + q[None, 0, 1:] - q[1:, 1:])/2
    return np.vstack((np.zeros(len(s)-1), np.linalg.cholesky(gram)))


def content(simplex, lengths):
    x = coordinates(simplex, lengths)
    return float(abs(np.linalg.det(x[1:]))/factorial(len(simplex)-1))


def dihedrals(simplex, lengths):
    s = tuple(simplex)
    x = coordinates(s, lengths)
    grads = np.linalg.inv(x[1:]).T
    grads = np.vstack((-grads.sum(0), grads))
    normals = grads / np.linalg.norm(grads, axis=1)[:, None]
    return {tuple(sorted(s[k] for k in range(len(s)) if k not in (i,j))):
            float(np.arccos(np.clip(-normals[i] @ normals[j], -1, 1)))
            for i,j in combinations(range(len(s)), 2)}


def intrinsic_codim2(simplex, lengths):
    return sum(content(h, lengths)*(pi-theta)/(2*pi)
               for h,theta in dihedrals(simplex, lengths).items())


def curvature(simplices, lengths):
    """Two independent assemblies: alternating volumes and hinge deficits.

    Standard boundary status is inferred from facets of multiplicity 1. It is
    meaningful as Regge curvature only for a pure simplicial manifold. The
    link-Euler formula remains an algebraic identity for nonmanifold complexes.
    """
    simplices = sorted(set(tuple(sorted(s)) for s in simplices))
    d = len(simplices[0])-1
    facets = sorted(set(f for s in simplices for f in faces(s, d)))
    hinges = sorted(set(h for s in simplices for h in faces(s, d-1)))
    facet_counts = {f: sum(set(f) <= set(s) for s in simplices) for f in facets}
    boundary = {h for f in facets if facet_counts[f] == 1 for h in faces(f, d-1)}
    top = sum(intrinsic_codim2(s, lengths) for s in simplices)
    middle = sum(sum(content(h,lengths) for h in faces(f,d-1))/2 for f in facets)
    bottom = sum(content(h,lengths) for h in hinges)
    angles = {h: 0.0 for h in hinges}
    n_top = {h: 0 for h in hinges}
    for s in simplices:
        for h,t in dihedrals(s,lengths).items():
            angles[h] += t
            n_top[h] += 1
    rows = []
    for h in hinges:
        measure = content(h,lengths)
        n_facets = sum(set(h) <= set(f) for f in facets)
        chi = n_facets-n_top[h]  # Euler characteristic of 1D hinge link
        defect = (pi if h in boundary else 2*pi)-angles[h]
        rows.append({'hinge':list(h), 'measure':measure, 'angle_sum':angles[h],
                     'boundary':h in boundary, 'defect':defect, 'link_chi':chi,
                     'euler_defect':2*pi-pi*chi-angles[h]})
    regge = sum(r['measure']*r['defect'] for r in rows)
    euler = sum(r['measure']*r['euler_defect'] for r in rows)
    return {'dimension':d, 'simplices':len(simplices), 'facets':len(facets),
            'hinges':len(hinges), 'alternating':top-middle+bottom,
            'regge':regge, 'euler_regge':euler,
            'identity_error':abs(2*pi*(top-middle+bottom)-regge),
            'euler_identity_error':abs(2*pi*(top-middle+bottom)-euler),
            'interior_max_defect':max([abs(r['defect']) for r in rows if not r['boundary']],default=0),
            'hinge_data':rows}


def kuhn_cube(d):
    pts = np.array(list(product((0.,1.),repeat=d)))
    lookup = {tuple(p):i for i,p in enumerate(pts)}
    ss = []
    for perm in permutations(range(d)):
        p = np.zeros(d); s = [lookup[tuple(p)]]
        for a in perm:
            p[a] = 1
            s.append(lookup[tuple(p)])
        ss.append(tuple(s))
    return ss, edge_lengths(pts,ss)


def regular_closed(d):
    # Boundary of a (d+1)-simplex, with intrinsic unit edges: a PL sphere.
    ss = faces(tuple(range(d+2)),d+1)
    return ss, {e:1.0 for s in ss for e in faces(s,2)}


def replica_join(d, sheets=1, sectors=8, hinge_scale=1.0):
    """Join a flat (d-2)-simplex with a cycle of sheets*sectors wedges.

    Each wedge angle is 2pi/sectors. Integer covers have total cone angle
    2pi*sheets. Intrinsic edge lengths, not a self-overlapping embedding, are
    used for the replicated complex. Boundary hinges also lie in this complex.
    """
    hsize = d-1
    hp = np.eye(hsize)*hinge_scale/np.sqrt(2)
    hp -= hp.mean(0)
    m = sheets*sectors
    ss = [tuple(range(hsize))+(hsize+j,hsize+(j+1)%m) for j in range(m)]
    lengths = {}
    for s in ss:
        for a,b in faces(s,2):
            if b < hsize:
                val = np.linalg.norm(hp[a]-hp[b])
            elif a < hsize:
                val = np.sqrt(np.dot(hp[a],hp[a])+1)
            else:
                val = 2*np.sin(pi/sectors)
            lengths[(a,b)] = float(val)
    return ss,lengths,tuple(range(hsize))
