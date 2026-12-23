"""Recover the smooth heat coefficient from priced triangles and a scalar trace."""

import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.optimize import root
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from scipy.spatial import ConvexHull
from threadpoolctl import threadpool_limits


def combinatorial_sphere(m):
    golden = (1+np.sqrt(5))/2
    points = [np.roll([0,a,b*golden], j) for a,b in product([-1,1],repeat=2)
              for j in range(3)]
    base = ConvexHull(points).simplices
    numbers, kinds, tri = {}, [], []
    for cell in base:
        def vertex(a,b):
            counts = (a,b,m-a-b)
            key = tuple(sorted((int(i),v) for i,v in zip(cell,counts) if v))
            if key not in numbers:
                numbers[key] = len(numbers)
                kinds.append(tuple(sorted(counts)))
            return numbers[key]
        for a in range(m):
            for b in range(m-a):
                tri.append([vertex(a,b),vertex(a+1,b),vertex(a,b+1)])
                if a+b < m-1:
                    tri.append([vertex(a+1,b),vertex(a,b+1),vertex(a+1,b+1)])
    _, orbit = np.unique(np.array(kinds),axis=0,return_inverse=True)
    return np.asarray(tri),orbit


def spectrum(m):
    tri, orbit = combinatorial_sphere(m)
    n = len(orbit)
    assert n == 10*m*m+2
    def geometry(params):
        arms = np.exp(np.r_[0.,params])[orbit]
        arms /= arms.min()
        radii = arms[tri]
        left,right = np.roll(radii,1,axis=1),np.roll(radii,-1,axis=1)
        angles = 2*np.arcsin(np.sqrt(left*right/((radii+left)*(radii+right))))
        delta = 2*np.pi-np.bincount(tri.ravel(),angles.ravel())
        areas = np.sqrt(radii.sum(axis=1)*radii.prod(axis=1))
        return arms,angles,delta,areas
    def residual(params):
        delta = geometry(params)[2] - 4*np.pi/n
        return (np.bincount(orbit,delta)/np.bincount(orbit))[1:]
    solution = root(residual,np.zeros(orbit.max()),tol=1e-10)
    arms,angles,delta,areas = geometry(solution.x)
    # All radii are calibrated reciprocal port successes in the same length units.
    assert np.max(np.abs(delta-4*np.pi/n)) < 1e-8
    mass = np.bincount(tri.ravel(),np.repeat(areas/3,3))
    i,j = np.roll(tri,1,axis=1).ravel(),np.roll(tri,-1,axis=1).ravel()
    coeff = 0.5/np.tan(angles.ravel())
    adjacency = coo_matrix((np.r_[coeff,coeff],(np.r_[i,j],np.r_[j,i])),shape=(n,n)).tocsr()
    stiff = diags(np.asarray(adjacency.sum(axis=1)).ravel())-adjacency
    area = areas.sum()
    invmass = diags(1/np.sqrt(mass))
    lap = (invmass@stiff@invmass)*(area/(4*np.pi))
    if n <= 188:
        eig = np.linalg.eigvalsh(lap.toarray())
    else:
        eig = np.sort(eigsh(lap,k=164,sigma=-1.,which='LM',return_eigenvectors=False,
                            v0=np.random.default_rng(173).normal(size=n)))
    ts = np.array([.14,.19,.24,.29])
    residual_heat = [float(np.exp(-t*eig).sum()-1/t) for t in ts]
    tail = (n-len(eig))*np.exp(-min(ts)*eig[-1])
    return dict(m=m, vertices=n, integrated_scalar_curvature=float(2*sum(delta)),
                local_deficit_max=float(delta.max()), minimum_port_success=float(1/arms.max()),
                area=float(area), first_gap_times_area_over_4pi=float(eig[1]),
                diffusion_times_over_area_radius_squared=ts.tolist(),
                trace_minus_volume=residual_heat, trace_truncation_bound=float(tail))


def run():
    rows = []
    for m in [4,8,12,16,20]:
        entry = spectrum(m)
        rows.append(entry)
        print(m,entry["trace_minus_volume"],flush=True)
    def estimate(start,order):
        sizes = [1/r["m"]**2 for r in rows[start:]]
        curves = [r["trace_minus_volume"] for r in rows[start:]]
        limits = np.polynomial.polynomial.polyfit(sizes,curves,order)[0]
        ts = rows[0]["diffusion_times_over_area_radius_squared"]
        return float(np.polynomial.polynomial.polyfit(ts,limits,2)[0])
    estimates = {"quadratic_all":estimate(0,2),"quadratic_last_four":estimate(1,2),
                 "linear_last_two":estimate(3,1)}
    assert abs(estimates["quadratic_last_four"]-1/3)<0.003
    return dict(geometries=rows, heat_constant_after_mesh_and_small_time_extrapolation=estimates,
                minimal_scalar_smooth_prediction=1/3)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        data = run()
    if args.write:
        Path(__file__).with_name("heat.json").write_text(json.dumps(data,indent=2)+"\n",
                                                        encoding="utf-8")
    print(data["heat_constant_after_mesh_and_small_time_extrapolation"])
