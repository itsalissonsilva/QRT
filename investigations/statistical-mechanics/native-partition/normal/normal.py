"""Physical normal vertex, thermal Ward identity and static susceptibility.

One-site and one-bond traces use the native Hilbert space exactly. Cubic
linked-cluster coefficients through order hopping squared come from these
two traces. The hopping-odd terms vanish on a bipartite lattice.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


def tensor(*ops):
    ans = ops[0]
    for op in ops[1:]:
        ans = np.kron(ans, op)
    return ans


def local():
    # Latch frame basis (open bright, open dark, closed). This unitary
    # change retains the entire microscopic open doublet with unit weight.
    eye, feye = np.eye(3), np.eye(2)
    n = np.diag([0., 0., 1.])
    x = np.zeros((3, 3))
    x[0, 2] = x[2, 0] = 1
    z = np.diag([-1., 0., 1.])
    m = np.diag([0., 1.])
    ann = np.array([[0., 1.], [0., 0.]])
    ops = dict(identity=np.eye(18), space=tensor(n, eye, feye),
               clock=tensor(eye, n, feye), x=tensor(eye, x, feye),
               z=tensor(eye, z, feye), occ=tensor(eye, eye, m),
               ann=tensor(eye, eye, ann), gain=tensor(eye + .4*n, eye + .3*n, feye),
               spatial_gain=tensor(eye + .4*n, eye, feye),
               bare=tensor(.7*eye+.4*n, eye, m))
    ops["lapse"] = ops["identity"] + .3 * ops["clock"]
    ops["energy"] = ops["lapse"] @ ops["bare"]
    ops["frames"] = tensor(.35*n-.4*x, eye, feye) + tensor(eye, .55*n-.3*x, feye)
    ops["total"] = ops["energy"] + ops["frames"]
    return ops


class Thermal:
    def __init__(self, ham):
        self.e, self.v = eigh(ham, check_finite=False)
        prob = np.exp(-(self.e - self.e[0]))
        self.p = prob / prob.sum()
        diff = np.abs(self.e[:, None] - self.e[None, :])
        ratio = np.ones_like(diff)
        np.divide(-np.expm1(-diff), diff, out=ratio, where=diff > 0)
        self.k = np.maximum(self.p[:, None], self.p[None, :]) * ratio

    def matrix(self, a):
        return self.v.T @ a @ self.v

    def mean(self, a):
        return float(self.p @ a.diagonal())

    def response(self, a, source):
        # Derivative of <a> under H+s*source. No explicit source in a.
        return float(self.mean(a)*self.mean(source) - np.sum(self.k * a * source.T))


def traces(t, dimer, check_finite=False):
    q = local()
    eye = q["identity"]
    def lift(op, site):
        if not dimer:
            return op
        return tensor(op, eye) if site == 0 else tensor(eye, op)
    sites = 2 if dimer else 1
    loc = [{k:lift(v,i) for k,v in q.items()} for i in range(sites)]
    zero = np.zeros_like(loc[0]["identity"])
    exchange = zero
    if dimer:
        # With a single adjacent edge this tensor product represents
        # c0^dag c1 + h.c. in the number basis (no intervening parity).
        exchange = tensor(q["ann"].T, q["ann"]) + tensor(q["ann"], q["ann"].T)
    bond = -.5*t*sum(o["gain"] for o in loc) @ exchange
    h = sum(o["total"] for o in loc) + bond
    th = Thermal(h)
    for o in loc:
        o["retained"] = o["energy"] + .5*bond
        o["full"] = o["total"] + .5*bond
        o["normal_vertex"] = o["bare"] - .5*t*o["spatial_gain"] @ exchange
        o["normal_energy"] = o["lapse"] @ o["normal_vertex"]
        o["ward_matter"] = .3*o["normal_vertex"] @ o["x"]
        o["ward_frame"] = .55*o["x"] + .6*o["z"]
        o["ward"] = o["ward_matter"] + o["ward_frame"]
        o["contact"] = .3*o["bare"] @ o["x"]
    observable_names = ["space","clock","energy","retained","full","occ","normal_energy",
                        "normal_vertex","ward_matter","ward_frame","ward","contact"]
    ops = [{name:th.matrix(o[name]) for name in observable_names} for o in loc]
    means = {name:th.mean(mat) for name,mat in ops[0].items()}
    responses = {}
    for source in ["energy","retained","occ","clock","space"]:
        responses[source] = {
            name:[th.response(o, neighbor[source]) for neighbor in ops] for name,o in ops[0].items()}
    total_identity = np.max(abs(sum(o["normal_energy"] for o in loc)
                                - sum(o["energy"] for o in loc) - bond))
    assert total_identity < 1e-12 and abs(means["ward"]) < 1e-10
    assert abs(responses["energy"]["ward"][0]+means["contact"]) < 1e-9
    assert abs(responses["energy"]["space"][0]-responses["space"]["energy"][0]) < 1e-10
    ans = dict(t=t, sites=sites, means=means, responses=responses,
               normal_vertex_energy_sum_error=float(total_identity))
    if check_finite:
        step = 1e-4
        def via_source(s):
            pert = Thermal(h+s*loc[-1]["energy"])
            return pert.mean(pert.matrix(loc[0]["space"]))
        ans["finite_neighbor_rod"] = (via_source(step)-via_source(-step))/(2*step)
        assert abs(ans["finite_neighbor_rod"]-responses["energy"]["space"][-1]) < 5e-10
    return ans


def cubic(single, pair, wave, source):
    z = 6
    p = single["means"]["space"] + z*(pair["means"]["space"]-single["means"]["space"])
    cosine = 2*np.cos(wave).sum()
    def native(name):
        single_slope = single["responses"][source][name][0]
        common, neighbor = pair["responses"][source][name]
        return single_slope + z*(common-single_slope) + cosine*neighbor
    j = -native("space")/(2-p)
    energy = native("retained")
    d = float(4*np.sin(np.asarray(wave)/2).dot(np.sin(np.asarray(wave)/2)))
    return dict(k=list(wave), lattice_k2=d, j_slope=j, energy_slope=energy,
                full_energy_slope=native("full"), total_rod_per_energy=j/energy,
                effective_pole_residue=-d*j/energy)


def static_geometry(single, pair):
    """Hessian of the fixed-mean-rod-and-clock free energy, beta=1."""
    names = ("space", "clock")
    def covariance(row, site):
        return -np.array([[row["responses"][a][b][site] for b in names] for a in names])
    onsite = covariance(single, 0)
    neighbor = covariance(pair, 1)
    zero = onsite + 6 * (covariance(pair, 0) - onsite + neighbor)
    means = [single["means"][key] + 6*(pair["means"][key]-single["means"][key]) for key in names]
    transform = np.diag([-1/(2-means[0]), .3/(1+.3*means[1])])
    kernel = np.linalg.inv(transform @ zero @ transform.T)
    gradient = kernel @ transform @ neighbor @ transform.T @ kernel
    return dict(zero_mode=kernel.tolist(), mode_eigenvalues=np.linalg.eigvalsh(kernel).tolist(),
                spatial_gradient_over_t2=(gradient/pair["t"]**2).tolist())


def second_order_static(single, step):
    # Compute the t^2 coefficient of log Z on a bond BEFORE
    # differentiating the two local sources. No two-site eigensolve.
    q = local()
    exchange = tensor(q["ann"].T, q["ann"]) + tensor(q["ann"], q["ann"].T)
    vertex = -.5*(tensor(q["gain"], q["identity"])+tensor(q["identity"],q["gain"])) @ exchange
    def log_z_coefficient(a, b, sa, sb):
        left = Thermal(q["total"] + sa*q[a])
        right = Thermal(q["total"] + sb*q[b])
        energies = (left.e[:,None]+right.e).ravel()
        p = np.outer(left.p,right.p).ravel()
        diff = np.abs(energies[:,None]-energies)
        ratio = np.ones_like(diff)
        np.divide(-np.expm1(-diff), diff, out=ratio, where=diff>0)
        v = tensor(left.v,right.v)
        hop = v.T @ vertex @ v
        return .5 * np.sum(np.maximum(p[:,None],p)*ratio*hop**2)
    names = ("space", "clock")
    cov = -np.array([[single["responses"][a][b][0] for b in names] for a in names])
    mixed = np.array([[sum(sa*sb*log_z_coefficient(a,b,sa*step,sb*step) for sa in (-1,1)
                         for sb in (-1,1))/(4*step**2) for b in names] for a in names])
    transform = np.diag([-1/(2-single["means"]["space"]), .3/(1+.3*single["means"]["clock"])])
    k0 = np.linalg.inv(transform @ cov @ transform.T)
    return (k0 @ transform @ mixed @ transform.T @ k0).tolist()


def run():
    with threadpool_limits(limits=1):
        single = traces(0, False)
        pairs = [traces(t, True, check_finite=(t==.05)) for t in (.001, .0125, .025, .05)]
        native_second_order = {str(s):second_order_static(single,s) for s in (.008,.004)}
    modes = [np.array([k,0.,0.]) for k in (.8,.4,.2,.1,.05,0.)]
    modes += [.4*np.ones(3)/np.sqrt(3)]
    summaries = {str(pair["t"]):{source:[cubic(single,pair,k,source) for k in modes]
                 for source in ("energy","retained","occ")} for pair in pairs}
    bound = float(np.e*(36*np.exp(1.1)*np.expm1(1.82*.001))
                      /(1-36*np.exp(1.1)*np.expm1(1.82*.001)))
    assert bound < 1
    # Nonzero susceptibility to a physical retained-energy source on an
    # explicitly connected specimen. See the double-commutator bound.
    t = .001
    q = local()
    incident_norm = 6*1.82*t
    bare_clock = single["means"]["contact"]/.3
    vertex_clock_floor = bare_clock - 1.1*incident_norm - 6*t*1.4/2
    double_commutator_ceiling = 4*np.linalg.norm(q["total"],2) + 48*1.82*t
    susceptibility_floor = (.3*vertex_clock_floor)**2 / double_commutator_ceiling
    assert susceptibility_floor > 0 and vertex_clock_floor > 0
    return dict(single=single, pairs=pairs, cubic_one_bond=summaries,
                legendre_geometry={str(p["t"]):static_geometry(single,p) for p in pairs},
                two_hop_legendre_gradient=native_second_order,
                uniform_retained_energy_susceptibility_floor=susceptibility_floor,
                root_activity_bound_at_0001=bound)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    data = run()
    if args.write:
        Path(__file__).with_name("results.json").write_text(json.dumps(data, indent=2)+"\n",encoding="utf-8")
    print("t, j'/rho', effective residue at k=0.1")
    for t,entry in data["cubic_one_bond"].items():
        row = entry["energy"][3]
        print(t,row["total_rod_per_energy"],row["effective_pole_residue"])
    print("Polymer activity bound",data["root_activity_bound_at_0001"])
