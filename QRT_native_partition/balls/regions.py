"""Regional Gibbs first laws, connected hopping coefficients and geometric comparisons."""
import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import logsumexp
from threadpoolctl import threadpool_limits


CENTERS = np.array([[0., 0., 0.], [1.15, 0.35, -0.50], [-1.10, 0.80, 0.45]])
RADII = [2.70, 2.50, 2.85]
SOURCES = np.array([[0.20, 0.10, 0.], [2.50, -0.40, 0.10], [-1.45, 2.05, 0.50]])
WIDTH = 0.80
SHIFTS = np.vstack((np.eye(3), -np.eye(3)))
NODES, WEIGHTS = leggauss(48)


def operators():
    n = np.diag([0., 0., 1.])
    x = np.zeros((3, 3))
    x[2, :2] = x[:2, 2] = 1 / np.sqrt(2)
    a, b = np.kron(n, np.eye(3)), np.kron(np.eye(3), n)
    frame = 0.35*a + 0.55*b - 0.4*np.kron(x, np.eye(3)) - 0.3*np.kron(np.eye(3), x)
    particle = np.diag([0., 1.])
    energy = np.kron((np.eye(9)+0.30*b) @ (0.70*np.eye(9)+0.40*a), particle)
    gain = (np.eye(9)+0.30*b) @ (np.eye(9)+0.40*a)
    destroy = np.kron(np.eye(9), np.array([[0., 1.], [0., 0.]]))
    return (np.kron(frame, np.eye(2))+energy, energy, np.kron(a, np.eye(2)),
            np.kron(np.eye(9), particle), np.kron(gain, np.eye(2)), destroy)


def matrix_log(density):
    levels, vec = eigh(density)
    return (vec*np.log(levels)) @ vec.T


def local_data(t=None, decoder=None):
    """Actual matter marginal and its Kubo derivatives on one connected cluster."""
    h, e, a, m, gain, annihilator = operators()
    dim = len(h)
    if t is None:
        observables = dict(h=h, e=e, a=a, m=m)
        total = h
        sources = dict(self=e, beta=None)
        def restriction(matrix):
            if decoder is not None:
                matrix = decoder @ matrix @ decoder.T
            return [np.einsum("amap->mp", matrix.reshape(9, 2, 9, 2))]
    else:
        identity = np.eye(dim)
        bare_hop = np.kron(annihilator.T, annihilator) + np.kron(annihilator, annihilator.T)
        bond = -t/2 * (np.kron(gain, identity) + np.kron(identity, gain)) @ bare_hop
        total = np.kron(h, identity) + np.kron(identity, h) + bond
        observables = dict(h=np.kron(h, identity)+bond/2, e=np.kron(e, identity)+bond/2,
                           a=np.kron(a, identity), m=np.kron(m, identity))
        sources = dict(self=np.kron(e, identity), other=np.kron(identity, e), beta=None)
        pair_decoder = None if decoder is None else np.kron(decoder, decoder)
        def restriction(matrix):
            if pair_decoder is not None:
                matrix = pair_decoder @ matrix @ pair_decoder.T
            pair = np.einsum("ambnapbq->mnpq", matrix.reshape(9, 2, 9, 2, 9, 2, 9, 2))
            return [np.einsum("mnqn->mq", pair), pair.reshape(4, 4)]
    levels, basis = eigh(total)
    probs = np.exp(-levels-logsumexp(-levels))
    ref = (basis*probs) @ basis.T
    regional = restriction(ref)
    generators = [-matrix_log(region) for region in regional]
    ob_keys = list(observables)
    vals = [float(np.sum(o*ref)) for o in observables.values()]
    svals = [float(np.sum(r*k)) for r, k in zip(regional, generators)]
    labels = ob_keys + ["oneS", "twoS"][:len(svals)]
    result = {"ref": dict(zip(labels, vals+svals))}
    delta = levels[:, None] - levels[None, :]
    kernel = -(probs[:, None]+probs[None, :])/2
    np.divide(probs[:, None]-probs[None, :], delta, out=kernel, where=np.abs(delta)>1e-9)
    for label, source in sources.items():
        if source is None:
            response = (basis*(-probs*(levels-levels@probs))) @ basis.T
        else:
            source_eigen = basis.T @ source @ basis
            d = kernel*source_eigen
            d[np.diag_indices_from(d)] += probs*(probs @ np.diag(source_eigen))
            response = basis @ d @ basis.T
        dvals = [float(np.sum(o*response)) for o in observables.values()]
        ds = [float(np.sum(k*r)) for k, r in zip(generators, restriction(response))]
        result[label] = dict(zip(labels, dvals+ds))
    if t is not None:
        result["odd_check"] = float(generators[1][1, 2])
    return result


def bond_table(h, decoder=None):
    base = local_data(0., decoder)
    full, half = local_data(h, decoder), local_data(h/2, decoder)
    linked, errors = {}, []
    for src in ("ref", "self", "other", "beta"):
        linked[src] = {}
        for key in full[src]:
            coarse = (full[src][key]-base[src][key])/h**2
            fine = (half[src][key]-base[src][key])/(h/2)**2
            linked[src][key] = float((4*fine-coarse)/3)
            errors.append(abs(fine-coarse)/3)
    return linked, max(errors), float(half["odd_check"]/(h/2))


def local_coeff(mono, linked, t):
    coefficients = {}
    for key in ("h", "e", "a", "m"):
        coefficients[key] = dict(
            ref=mono["ref"][key] + 6*t*t*linked["ref"][key],
            own=mono["self"][key] + 6*t*t*linked["self"][key],
            nearby=t*t*linked["other"][key],
            temp=mono["beta"][key] + 6*t*t*linked["beta"][key])
    return coefficients


def gaussian(points, source, width):
    return np.exp(-np.sum((points-source)**2, axis=-1)/(2*width**2))/(np.sqrt(2*np.pi)*width)**3


def gaussian_faces(radius, displacement, width):
    """Surface value, ball value, lapse and lapse times Laplacian of one bump."""
    r = radius*(1+NODES)/2
    factors = radius*WEIGHTS/2
    def surface(rr):
        u2 = rr[:, None]**2+displacement**2-2*rr[:, None]*displacement*NODES
        g = np.exp(-u2/(2*width**2))/(np.sqrt(2*np.pi)*width)**3
        w = 2*np.pi*rr**2
        return w*(g@WEIGHTS), w*((g*(u2/width**4 - 3/width**2))@WEIGHTS)
    surface_at_r, lap = surface(r)
    boundary = surface(np.array([radius]))[0][0]
    kernel = (radius**2-r**2)/(2*radius)
    return np.array([boundary, factors@surface_at_r, (factors*kernel)@surface_at_r, (factors*kernel)@lap])


def compare_region(scale, ball, source_id, t, mono, linked, coeff):
    center, radius = CENTERS[ball]*scale, RADII[ball]*scale
    width, source, length = WIDTH*scale, SOURCES[source_id]*scale, 16*scale
    a_ref = coeff["a"]["ref"]
    ell = (2-mono["ref"]["a"])/(2-a_ref)
    eta = (1-a_ref)*np.log(2)/ell**2
    beta = -(coeff["h"]["own"]+6*coeff["h"]["nearby"])/(length**3*coeff["h"]["temp"])
    # Lattice Gaussian normalization over the material torus. Image tails are
    # below 1e-20 for these apertures. Normalization is shared by both integrals.
    ax = np.arange(-length//2, length//2)
    norm = np.prod([np.sum(np.exp(-((ax-x+length/2)%length-length/2)**2/(2*width**2))
                              /(np.sqrt(2*np.pi)*width)) for x in source])
    lower, upper = np.floor(center-radius).astype(int), np.ceil(center+radius).astype(int)
    sites = np.stack(np.meshgrid(*[np.arange(lo, hi+1) for lo, hi in zip(lower,upper)], indexing="ij"), axis=-1).reshape(-1,3)
    def inside(points):
        return np.sum((points-center)**2,axis=1)<=radius**2
    sites = sites[inside(sites)]
    f = gaussian(sites, source, width)/norm
    modular = mono["self"]["oneS"]*f.sum()+mono["beta"]["oneS"]*beta*len(sites)
    for direction in SHIFTS:
        other_sites = sites+direction
        both = inside(other_sites)
        f_other = gaussian(other_sites,source,width)/norm
        modular += t*t*(linked["self"]["twoS"]*f[both].sum() + 0.5*linked["beta"]["twoS"]*beta*both.sum()
                     + linked["self"]["oneS"]*f[~both].sum()+linked["other"]["oneS"]*f_other[~both].sum()
                     + linked["beta"]["oneS"]*beta*(~both).sum())
    integrals = gaussian_faces(radius,np.linalg.norm(center-source),width)/norm
    nearby = sum(gaussian_faces(radius,np.linalg.norm(center-source-shift),width)/norm for shift in SHIFTS)
    volume = 4*np.pi*radius**3/3
    constant = np.array([4*np.pi*radius**2, volume, 4*np.pi*radius**4/15, 0.])
    def integrate(key):
        c=coeff[key]
        return c["own"]*integrals+c["nearby"]*nearby+c["temp"]*beta*constant
    boundary, interior, _, lapse_lap = integrate("a")/(2-a_ref)
    area = ell**2*(2*boundary-6*interior/radius)
    curvature_measure = ell**2*(-2*lapse_lap) # 1/2 integral of w R' dV
    retained_stress = 2*np.pi*ell*integrate("e")[2]
    total_stress = 2*np.pi*ell*integrate("h")[2]
    return dict(scale=scale, ball=ball+1, source=source_id+1, t=t, number_of_sites=len(sites),
                thermostat_slope=beta, flat_eta_port=eta, flat_rod=ell, modular=float(modular),
                optimized_conditional=float(-modular), fixed_volume_area=float(area),
                half_lapse_curvature=float(curvature_measure), eta_area=float(eta*area),
                absolute_first_order_defect=float(modular+eta*area),
                magnitude=float(abs(modular+eta*area)), retained_energy_with_lapse=float(retained_stress),
                total_energy_with_lapse=float(total_stress), material_volume_motion=float(-3*interior),
                raw_matter_entropy_motion_t0=float(-3*mono["ref"]["oneS"]*interior) if t==0 else None)


def plateau_replica(mono):
    """Rebuild conditional traces on 4096 thermal cells for a compact physical source."""
    h, e, *_ = operators()
    ax = np.arange(-8,8)
    points = np.stack(np.meshgrid(ax, ax, ax,indexing="ij"),axis=-1).reshape(-1,3)
    on = np.sum((points-np.array([1,0,0]))**2,axis=1)<=2.1**2
    count, size = int(on.sum()), len(points)
    # A normalized top-hat gives an independent exact finite-source lift.
    def prepare(s):
        ens = [eigh(h), eigh(h+s*e/count)]
        energies = [np.diag(v.T@h@v) for _,v in ens]
        def native_energy(beta):
            return sum(n*(en@np.exp(-beta*lev-logsumexp(-beta*lev))) for (lev,_),en,n in zip(ens,energies,[size-count,count]))
        beta = brentq(lambda b: native_energy(b)-size*mono["ref"]["h"],0.8,1.2,xtol=2e-14)
        spectra = []
        for lev,v in ens:
            w=np.exp(-beta*lev-logsumexp(-beta*lev))
            rho=(v*w)@v.T
            reduced=np.einsum("amap->mp",rho.reshape(9,2,9,2))
            spectra.append((w, np.linalg.eigvalsh(reduced)))
        return spectra,beta,native_energy(beta)
    rows=[]
    for amplitude in (0.08,0.04):
        neg,beta_minus,_=prepare(-amplitude)
        pos,beta_plus,_=prepare(amplitude)
        for b in range(3):
            mask=np.sum((points-CENTERS[b])**2,axis=1)<=RADII[b]**2
            marginal_counts=[np.sum(mask&~on),np.sum(mask&on)]
            def logratio(n,spectra):
                return sum(nj*logsumexp(n*np.log(w))-mb*logsumexp(n*np.log(pm))
                           for (w,pm),nj,mb in zip(spectra,[size-count,count],marginal_counts))
            step=0.0005
            def entropy(spectra):
                return -(logratio(1+step,spectra)-logratio(1-step,spectra))/(2*step)
            measured=(entropy(pos)-entropy(neg))/(2*amplitude)
            beta0=-mono["self"]["h"]/(size*mono["beta"]["h"])
            expected=-(mono["self"]["oneS"]*marginal_counts[1]/count+mono["beta"]["oneS"]*beta0*mask.sum())
            rows.append(dict(ball=b+1,amplitude=amplitude,extrinsic_replica_step=step,
                             source_sites=count,beta_minus=beta_minus,beta_plus=beta_plus,
                             direct_conditional_replica=float(measured),predicted_optimum_slope=float(expected)))
    return rows


def fixed_record_profiles(mono):
    """Hold each pair of local dark-frame sector probabilities at its native value."""
    h, e, a, m, *_ = operators()
    dark = np.array([1., -1., 0.])/np.sqrt(2)
    projector = np.outer(dark, dark)
    frame_sectors = [projector, np.eye(3)-projector]
    blocks = [np.kron(np.kron(p,q),np.eye(2)) for p,q in product(frame_sectors,repeat=2)]
    def state(s):
        levels,vec = eigh(h+s*e)
        return (vec*np.exp(-levels-logsumexp(-levels)))@vec.T
    ref = state(0.)
    weights = [float(np.trace(P@ref)) for P in blocks]
    def frozen(s):
        rho = state(s)
        return sum(w*(P@rho@P)/np.trace(P@rho) for w,P in zip(weights,blocks))
    step=0.0001
    drho=(frozen(step)-frozen(-step))/(2*step)
    resp_a,resp_m=[float(np.sum(op*drho)) for op in (a,m)]
    modular_per_density=resp_m*np.log((1-mono["ref"]["m"])/mono["ref"]["m"])
    eta=(1-mono["ref"]["a"])*np.log(2)
    rows=[]
    for b in range(3):
        vals=[gaussian_faces(RADII[b],np.linalg.norm(CENTERS[b]-s),WIDTH) for s in SOURCES[:2]]
        boundary,vol,*_=vals[0]-vals[1]
        area=resp_a/(2-mono["ref"]["a"])*(2*boundary-6*vol/RADII[b])
        rows.append(dict(ball=b+1,modular_homothetic_limit=float(modular_per_density*vol),
                         eta_area_times_length_scale=float(eta*area)))
    return dict(open_dark_weights=weights,held_record_derivative_max=float(max(abs(np.trace(p@drho)) for p in blocks)),
                matter_derivative=resp_m,space_latch_derivative=resp_a,
                normalized_bump_difference="source 1 minus source 2",results=rows)


def run():
    with threadpool_limits(limits=1):
        mono=local_data()
        linked,err,odd = bond_table(0.04)
        finer,_,_ = bond_table(0.02)
        difference=max(abs(linked[src][key]-finer[src][key]) for src in linked for key in linked[src])
        rows=[]
        for t in (0.,0.05):
            coeff=local_coeff(mono,linked,t)
            for scale in (1,3,6,12):
                for b,source in product(range(3),repeat=2):
                    rows.append(compare_region(scale,b,source,t,mono,linked,coeff))
        result=dict(monomer=mono,single_bond_t2=linked,coarse_to_richardson_estimate=err,
                    t2_richardson_step_halving_difference=difference,
                    matter_modular_offdiag_over_t=odd,baseline_centers=CENTERS.tolist(),
                    baseline_radii=RADII,baseline_sources=SOURCES.tolist(),baseline_source_width=WIDTH,
                    fixed_energy_replica=plateau_replica(mono),frozen_dark_records=fixed_record_profiles(mono),regions=rows)
        assert difference<1e-5
        assert max(abs(row["fixed_volume_area"]+row["half_lapse_curvature"]) for row in rows)<2e-8
        assert max(abs(row["direct_conditional_replica"]-row["predicted_optimum_slope"]) for row in result["fixed_energy_replica"])<1e-5
        return result


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    data=run()
    out=json.dumps(data,indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_name("regions.json").write_text(out+"\n",encoding="utf-8")
    print(json.dumps({"port":data["regions"][0]["flat_eta_port"],"last":data["regions"][-1],
                      "step_control":data["t2_richardson_step_halving_difference"]},indent=2))

