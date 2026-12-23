"""Equal-proper-volume BCC balls, Bell cuts, and the complete product-state entropy."""
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.special import xlogy
from scipy.stats import qmc
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "../emergent-geometry/common-state-sector" / "code"))
from affine_modular_ball import rod_distance
from modular_ball import thermal_and_vacuum
from local_tomography import E

R0 = 1.03
SLOPE = 0.12
DILATION = 1.04
# Half the signed amplitude level count minus 1/2 is 250. All affine
# midpoint records used in the anchored native masks are representable.
D = 32 * 501
EDGES = np.vstack((E, -E))
WINDOW = (0.925 * R0, 1.075 * R0)
BRANCHES = ((0., 1.), (SLOPE, 1.), (0., DILATION), (SLOPE, DILATION))
PRIMITIVES = np.array([[1, 1, -1], [1, -1, 1], [-1, 1, 1]])


def flat_equivalent_radius(r, b):
    """Radius at flat density giving the volume of a hyperbolic proper ball."""
    if b == 0:
        return r
    z = b*np.asarray(r)
    return np.cbrt(3*(np.sinh(2*z) - 2*z)/(4*b**3))


def proper_radius(s, b):
    if b == 0:
        return s
    return brentq(lambda r: flat_equivalent_radius(r, b) - s, 0, s, xtol=3e-14)


def coordinate_radius(s, b, j):
    if b == 0:
        return j*s
    return j*np.sinh(b*proper_radius(s,b))/b


def area(s, b):
    return 4*np.pi*coordinate_radius(s, b, 1.)**2


def label(b, j):
    return f"b={b:.2f},j={j:.2f}"


def candidate_sites(a, margin):
    m = int(np.ceil(margin/a))
    return np.array([p for p in product(range(-m,m+1), repeat=3) if p[0]%2 == p[1]%2 == p[2]%2])


def bell_count(sites):
    inside = {tuple(p) for p in sites}
    return sum(tuple(p+step) not in inside for p in sites for step in EDGES)


def entropy(c):
    values = eigvalsh(c, driver="evd", check_finite=False)
    assert values[0] > -1e-12 and values[-1] < 1+1e-12
    values = np.clip(values, 0, 1)
    return float(-np.sum(xlogy(values,values) + xlogy(1-values,1-values)))


def native_volume_radius(b, scaled_spacing, quadrature=10):
    """Unit-speed geodesics and the volume flux of F=(0,u f/2,v f/2).

    x,u,v diagonalize the measured finite-star metric. Angles parametrize
    initial orthonormal directions. The coordinates are rescaled by J(0)
    so the metric coefficients are (J,J+c,J-c)^-2 with J=1+bx.
    """
    if b == 0:
        return R0, 0.
    c = b*scaled_spacing/2
    mu, weights = np.polynomial.legendre.leggauss(quadrature)
    phi = 2*np.pi*np.arange(2*quadrature)/(2*quadrature)
    mu, phi = np.meshgrid(mu, phi, indexing="ij")
    w = np.broadcast_to(weights[:,None]*np.pi/quadrature, mu.shape).ravel()
    mu, phi = mu.ravel(), phi.ravel()
    eps = 1e-5
    def normal(u, v):
        radial = np.sqrt(1-u*u)
        return np.array([u, radial*np.cos(v), radial*np.sin(v)])
    directions = np.hstack([normal(mu+du, phi+dv) for du,dv in
                            ((0,0),(eps,0),(-eps,0),(0,eps),(0,-eps))])
    initial = np.vstack((np.zeros_like(directions), directions/np.array([1,1+c,1-c])[:,None]))
    def rhs(t, y):
        y = y.reshape(initial.shape)
        j = 1 + b*y[0]
        gains = np.array([j, j+c, j-c])
        force = -b*np.sum(gains*y[3:]**2,axis=0)
        return np.vstack((gains**2*y[3:],force,np.zeros((2, len(j))))).ravel()
    sol = solve_ivp(rhs,(0.,R0*1.002),initial.ravel(),method="DOP853",rtol=4e-11,
                    atol=1e-12,dense_output=True)
    assert sol.success
    def volume(r):
        end = sol.sol(r).reshape(initial.shape)[:3]
        pos, mu1, mu0, ph1, ph0 = np.split(end,5,axis=1)
        out = -np.cross(((mu1-mu0)/(2*eps)).T,((ph1-ph0)/(2*eps)).T)
        j = 1+b*pos[0]
        return np.sum(w*(pos[1]*out[:,1]+pos[2]*out[:,2])/(2*j*(j*j-c*c)))
    target = 4*np.pi*R0**3/3
    r = brentq(lambda r: volume(r)-target,R0*.985, R0*1.002,xtol=2e-12)
    return float(r), float(volume(r)-target)


def native_case(grid, period_multiplier=1):
    a = 8/grid
    period = grid*period_multiplier
    points = candidate_sites(a,1.5)
    rows = {}
    masks = []
    for b, j in BRANCHES:
        r, err = native_volume_radius(b,a/j)
        r_check, _ = native_volume_radius(b,a/j,quadrature=14)
        xyz = points*a/j
        if b:
            smooth = 2*np.arcsinh(b*np.linalg.norm(xyz,axis=1)/(2*np.sqrt(1+b*xyz[:,0])))/b
        else:
            smooth = np.linalg.norm(xyz,axis=1)
        mask = smooth < r
        if b:
            near = np.abs(smooth-r) < (b*a/j)*r/np.exp(-b*(r+.1))
            for i in np.flatnonzero(near):
                mask[i] = rod_distance(xyz[i],a/j,b=b) < r
        continuum_mask = smooth < proper_radius(R0, b)
        chosen = points[mask]
        # Check finite hardware admits this sharp amplitude record at each
        # midpoint on the chosen stars; edges outside the affine patch clip.
        midx = np.unique((chosen[:,0,None]+np.array([-.5,.5]))*a)
        indices = np.clip(4*(j-1+b*midx),-1,1)*250
        np.testing.assert_allclose(indices,np.rint(indices),atol=5e-13)
        cov, _ = thermal_and_vacuum(period, chosen, 1.)
        ncut = int(bell_count(chosen))
        sf = entropy(cov)
        rows[label(b,j)] = dict(proper_radius=r, radius_quadrature_difference=abs(r-r_check),
                volume_integrator_residual=err, native_vs_limiting_mask=int(sum(mask!=continuum_mask)),
                area_continuum=area(R0,b),sites=len(chosen),cut_edges=ncut,dirac_entropy=sf,
                complete_entropy=ncut*np.log(D)+sf)
        masks.append(mask)
    return dict(grid=grid,period=period,spacing=a,rows=rows,
                mask_change_from_flat=[int(sum(m!=masks[0])) for m in masks])


def average_areas():
    z, w = np.polynomial.legendre.leggauss(32)
    lo, hi = WINDOW
    rs = (hi+lo)/2+(hi-lo)*z/2
    return {label(b,j):float(np.dot(w,[area(r,b) for r in rs])/2) for b,j in BRANCHES}


def window_offset(grid, offset, derivatives=False):
    """Exactly integrate each entropy staircase over the predetermined radius window."""
    lo, hi = WINDOW
    a = 8/grid
    all_sites = candidate_sites(a,1.85+2*a)
    distances = np.linalg.norm(all_sites*a-offset*a,axis=1)
    max_radius = max(coordinate_radius(hi,b,j) for b,j in BRANCHES)
    include = distances < max_radius
    sites, dist = all_sites[include], distances[include]
    order = np.argsort(dist,kind="stable")
    sites, dist = sites[order], dist[order]
    cov,_ = thermal_and_vacuum(grid,sites,1.)
    # Each count is an exactly nested material prefix about this registration.
    requested = {}
    for b,j in BRANCHES:
        threshold = flat_equivalent_radius(np.arcsinh(b*dist/j)/b, b) if b else dist/j
        lengths = np.diff(np.clip(np.r_[0.,threshold,hi],lo,hi))/(hi-lo)
        assert np.min(lengths)>=-1e-12 and abs(lengths.sum()-1)<1e-12
        requested[label(b,j)] = lengths
    full = np.vstack(list(requested.values()))
    counts = np.flatnonzero(full.max(axis=0)>1e-13)
    values = np.zeros((len(sites)+1,3))
    inside = set()
    cut = 0
    for n,p in enumerate(sites,1):
        cut += len(EDGES) - 2*sum(tuple(p+d) in inside for d in EDGES)
        inside.add(tuple(p))
        if n in counts:
            values[n] = (n,cut,entropy(cov[:4*n,:4*n]))
    np.testing.assert_equal(bell_count(sites),cut)
    if not derivatives:
        return {key:(weight@values).tolist() for key,weight in requested.items()}
    # Exact derivatives after integrating a staircase over the flat-equivalent
    # proper-radius window. Only sites entering strictly inside this window
    # contribute. Offsets are generic to remove simultaneous shell events.
    increments = np.diff(values,axis=0)
    result = {}
    for b,j in BRANCHES:
        threshold = flat_equivalent_radius(np.arcsinh(b*dist/j)/b, b) if b else dist/j
        active = (lo < threshold) & (threshold < hi)
        s = threshold[active]
        d_over_j = dist[active]/j
        jac = d_over_j**3/(s*s*np.sqrt(1+(b*d_over_j)**2))
        ds_dj = -jac/j
        ds_dq = (jac-s)/(2*b*b) if b else -d_over_j**3/10
        if b:
            distance=dist[active]
            def boundary(q,gain):
                gradient=np.sqrt(q)
                return flat_equivalent_radius(np.arcsinh(gradient*distance/gain)/gradient,gradient)
            step=1e-5
            num_j=(boundary(b*b,j+step)-boundary(b*b,j-step))/(2*step)
            num_q=(boundary(b*b+step,j)-boundary(b*b-step,j))/(2*step)
            np.testing.assert_allclose(ds_dj,num_j,atol=3e-8)
            np.testing.assert_allclose(ds_dq,num_q,atol=3e-8)
        result[label(b,j)] = dict(d_j=(-ds_dj@increments[active]/(hi-lo)).tolist(),
                                  d_b_squared=(-ds_dq@increments[active]/(hi-lo)).tolist())
    return result


def tangent_check():
    offsets = qmc.Sobol(3,scramble=True,seed=8107).random_base2(3)@PRIMITIVES
    samples = [window_offset(32,off,derivatives=True) for off in offsets]
    return dict(grid=32,offsets=offsets.tolist(), paired_samples=samples,
                means={k:{name:np.mean([s[k][name] for s in samples],axis=0).tolist()
                          for name in ("d_j","d_b_squared")} for k in samples[0]})


def averaged_case(grid, count):
    # Two independently scrambled uniform blocks, each in a BCC primitive cell.
    # The two half-sample means provide a deterministic numerical sensitivity check.
    offsets = np.vstack([qmc.Sobol(3,scramble=True,seed=k).random_base2(int(np.log2(count//2)))
                         for k in (8107,4139)])@PRIMITIVES
    samples = [window_offset(grid,off) for off in offsets]
    areas = average_areas()
    rows = {}
    for b,j in BRANCHES:
        key = label(b,j)
        data = np.array([s[key] for s in samples])
        n,cut,sf = data.mean(axis=0)
        rows[key] = dict(sites=n,cut_edges=cut,dirac_entropy=sf,complete_entropy=cut*np.log(D)+sf,
                         mean_proper_area=areas[key])
    base = rows[label(0,1)]
    eta_edge = np.sqrt(3)/(2*(8/grid)**2)
    eta_matter = base["dirac_entropy"]/base["mean_proper_area"]
    for key,row in rows.items():
        da = row["mean_proper_area"]-base["mean_proper_area"]
        delta = np.array([np.asarray(s[key])-s[label(0,1)] for s in samples])
        half = np.array_split(delta,2)
        row.update(delta_cut_edges=row["cut_edges"]-base["cut_edges"],
                   delta_dirac_entropy=row["dirac_entropy"]-base["dirac_entropy"],
                   delta_complete_entropy=row["complete_entropy"]-base["complete_entropy"],
                   predicted_delta_cut_edges=eta_edge*da,predicted_delta_matter_flat_ratio=eta_matter*da,
                   paired_half_block_means=[v.mean(axis=0).tolist() for v in half])
    return dict(grid=grid,offsets=offsets.tolist(), paired_radius_averages=samples,
                flat_cut_coefficient_per_logD=eta_edge, flat_matter_entropy_over_area=eta_matter,rows=rows)


def main():
    target=ROOT/"results"/"moving_cut.json"
    target.parent.mkdir(exist_ok=True,parents=True)
    record = dict(flat_radius=R0,volume=4*np.pi*R0**3/3,slope=SLOPE,central_gain_control=DILATION,
                  endpoint_dimension=D, radius_window=WINDOW,raw=[],window=[])
    with threadpool_limits(limits=1):
        for grid,mult in ((24,1),(32,1),(40,1),(48,1),(32,2)):
            result = native_case(grid,mult)
            record["raw"].append(result)
            print("anchored",grid,mult,[(v["sites"],v["cut_edges"],round(v["dirac_entropy"],4))
                                        for v in result["rows"].values()],flush=True)
        for grid,n in ((24,16),(32,16),(40,8)):
            result=averaged_case(grid,n)
            record["window"].append(result)
            print("averaged",grid,[(round(v["delta_cut_edges"],4),round(v["delta_dirac_entropy"],4))
                                   for v in result["rows"].values()],flush=True)
        tangents=tangent_check()
        (target.parent/"moving_cut_tangents.json").write_text(
            json.dumps(tangents,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    target.write_text(json.dumps(record,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
