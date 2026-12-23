"""Bell formation prices and yield on a single icosahedrally symmetric resource network."""
import json
from itertools import combinations, product
from pathlib import Path

import numpy as np
from scipy.sparse.csgraph import shortest_path
from scipy.special import gammaln
from scipy.stats import binom


ROOT = Path(__file__).resolve().parent
REFERENCE = np.array([.56, .29, .15])
LN2 = np.log(2.)
STEP = 2.e-5


def network():
    # These triples label the abstract icosahedral neighbor table. They supply no prices.
    golden = (1+np.sqrt(5))/2
    labels = np.array([np.roll([0, a, b*golden], shift)
                       for shift in range(3) for a, b in product((-1, 1), repeat=2)])
    edges = [(i, j) for i, j in combinations(range(len(labels)), 2)
             if np.isclose(np.linalg.norm(labels[i]-labels[j]), 2)]
    lookup = {edge: i for i, edge in enumerate(edges)}
    faces = [list(triple) for triple in combinations(range(12), 3)
             if all(edge in lookup for edge in combinations(triple, 2))]
    incidence = np.zeros((len(faces), len(edges)), dtype=int)
    for row, face in enumerate(faces):
        for edge in combinations(face, 2):
            incidence[row,lookup[edge]] = 1
    assert len(edges) == 30 and len(faces) == 20 and np.all(incidence.sum(axis=0) == 2)
    return labels, edges, faces, incidence


def entropy(prob):
    return -(prob*np.log(prob)).sum(axis=-1)


def prices(prob, edges):
    return prices_from_yield(entropy(prob),edges)


def prices_from_yield(yield_nats, edges):
    # One middle relay per side, with two independently charged pure-pair sources.
    legs = LN2/yield_nats
    graph = np.zeros((42,42))
    for e, (i,j) in enumerate(edges):
        for k, v in enumerate((i,j)):
            graph[v,12+e] = graph[12+e,v] = legs[e,k]
    distance = shortest_path(graph, directed=False)
    sides = np.array([distance[i,j] for i,j in edges])
    np.testing.assert_allclose(sides, legs.sum(axis=1), rtol=1e-13)
    return sides


def face_areas(sides, incidence):
    abc = np.array([sides[row.astype(bool)] for row in incidence])
    s = abc.sum(axis=1)/2
    return np.sqrt(s*np.prod(s[:,None]-abc, axis=1))


def symmetric_rows(vectors):
    a,b,c = vectors.T
    return np.column_stack((a*a,b*b,c*c,np.sqrt(2)*a*b,np.sqrt(2)*a*c,np.sqrt(2)*b*c))


def type_protocol(n, reference):
    m = np.arange(n+1)
    counts = np.array([binom.pmf(m,n,p) for p in reference])
    y = (gammaln(n+1)-np.sum(counts@gammaln(m+1)))/n
    derivative = -np.array([binom.pmf(m[:-1],n-1,p)@np.log1p(m[:-1]) for p in reference])
    return y, derivative


def main():
    xyz, edges, faces, incidence = network()
    prob = np.broadcast_to(REFERENCE,(30,2,3))
    y0 = entropy(REFERENCE)
    sides0 = prices(prob, edges)
    areas0 = face_areas(sides0, incidence)
    a0 = float(areas0[0])
    eta = 3*y0/(2*a0)
    unit = np.array([(xyz[i]-xyz[j])/2 for i,j in edges])
    normals = np.array([xyz[f].mean(axis=0) for f in faces])
    normals /= np.linalg.norm(normals,axis=1)[:,None]
    angular = symmetric_rows(unit)
    # Dimensionless reference frame of the regular convex realization, scaled by priced sides.
    projectors = symmetric_rows(normals)
    assert np.linalg.matrix_rank(projectors) == 6
    unit_transfers = np.array([[1.,-1.,0.],[0.,1.,-1.]])
    axes = np.array([[1.,0.,0.],[0.,1.,0.],[0.,0.,1.],[1.,1.,0.],[1.,0.,1.],[0.,1.,1.]])
    axes /= np.linalg.norm(axes,axis=1)[:,None]
    knobs = [np.broadcast_to(((unit@axis)**2)[:,None,None]*unit_transfers[0],prob.shape)
             for axis in axes]
    knobs.append(knobs[4]-(knobs[0]+knobs[2])/2)
    rng = np.random.default_rng(919)
    random_knob = rng.normal(0,.2,(30,2,3))
    knobs.append(random_knob-random_knob.mean(axis=-1,keepdims=True))
    max_local_error = 0.
    max_closed_error = 0.
    max_bulk_error = 0.
    rotations = []
    def calculate(dx):
        plus, minus = prob+STEP*dx, prob-STEP*dx
        dlegs = (entropy(plus)-entropy(minus))/(2*STEP)
        ds = (prices(plus,edges)-prices(minus,edges))/(2*STEP)
        da = (face_areas(prices(plus,edges),incidence)-face_areas(prices(minus,edges),incidence))/(2*STEP)
        dy = dlegs.sum(axis=1)
        return dy, ds, da
    def audit(dx):
        nonlocal max_local_error, max_closed_error, max_bulk_error
        dy, ds, da = calculate(dx)
        local = np.max(abs(incidence@dy + 2*eta*da))
        closed = abs(dy.sum()+eta*da.sum())
        # Actual connected patch of faces (a vertex cap), unique physical modes counted once.
        mask = np.array([0 in f for f in faces])
        multiplicity = incidence[mask].sum(axis=0)
        border = dy[multiplicity==1].sum()/2
        bulk = abs(dy[multiplicity>0].sum()+eta*da[mask].sum()-border)
        max_local_error = max(max_local_error,local)
        max_closed_error = max(max_closed_error,closed)
        max_bulk_error = max(max_bulk_error,bulk)
        return dy, ds, da
    # Two independent probability tangents at each of sixty emitters.
    for e,k,j in product(range(30),range(2),range(2)):
        dx = np.zeros_like(prob)
        dx[e,k] = unit_transfers[j]
        audit(dx)
    for index, dx in enumerate(knobs):
        dy, ds, da = audit(dx)
        strain, *_ = np.linalg.lstsq(angular, 2*ds/sides0,rcond=None)
        rotations.append(dict(case=index, priced_strain=strain.tolist(),
                              affine_residual=float(np.max(abs(angular@strain-2*ds/sides0))),
                              modular_by_face=(-incidence@dy).tolist(),
                              area_fractions=(da/areas0).tolist()))
    assert max(max_local_error,max_closed_error,max_bulk_error) < 3e-7
    assert np.linalg.matrix_rank([r["priced_strain"] for r in rotations[:6]]) == 6
    pure = np.array(rotations[6]["priced_strain"])
    assert np.max(abs(np.delete(pure,4))) < 2e-8 and abs(pure[4]) > .01
    assert min(rotations[6]["area_fractions"]) < 0 < max(rotations[6]["area_fractions"])

    # Distinct finite type experiment. Its output shared ranks set achievable prices.
    # Compare the finite-block prices with the original limiting calibration.
    true_yield, _, _ = calculate(knobs[4])
    blocks = []
    for n in (16,64,256,1024,4096):
        y, deriv = type_protocol(n,REFERENCE)
        readings = []
        for sign in (-1,1):
            varied = prob+sign*STEP*knobs[4]
            distinct, ids = np.unique(varied.reshape(-1,3),axis=0,return_inverse=True)
            yields = np.array([type_protocol(n,row)[0] for row in distinct])[ids].reshape(30,2)
            readings.append(face_areas(prices_from_yield(yields,edges),incidence))
        da_n = (readings[1]-readings[0])/(2*STEP)
        blocks.append(dict(copies=n, type_yield_nats=float(y), price_per_leg=float(LN2/y),
                           measured_yield_slope=float(deriv@unit_transfers[0]),
                           maximum_face_residual_unadjusted_eta=float(np.max(abs(2*eta*da_n+incidence@true_yield)))))
    assert blocks[-1]["maximum_face_residual_unadjusted_eta"] < blocks[0]["maximum_face_residual_unadjusted_eta"]
    result = dict(reference=REFERENCE.tolist(), entropy_per_leg=float(y0), reference_area=a0,
                  eta_closed_surface=float(eta), eta_one_isolated_face=float(2*eta),
                  unit_price=float(LN2/y0), number_of_independent_program_drives=120,
                  reference_total_yield=float(60*y0), reference_total_area=float(sum(areas0)),
                  max_face_error=max_local_error,max_closed_surface_error=max_closed_error,
                  max_boundary_corrected_error=max_bulk_error, normal_rank=int(np.linalg.matrix_rank(projectors)),
                  face_normals=normals.tolist(), source_axes=axes.tolist(), rotations=rotations,
                  finite_type_price_checks=blocks)
    (ROOT/"surface.json").write_text(json.dumps(result, indent=2)+"\n",encoding="utf-8")
    print("Reference density",eta,"residuals",max_local_error,max_closed_error,max_bulk_error)
    print("Pure xz",pure,"finite-block residuals",[(b["copies"],b["maximum_face_residual_unadjusted_eta"]) for b in blocks])


if __name__ == "__main__":
    main()
