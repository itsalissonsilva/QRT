"""Independent bulk state counting and physical aperture readouts of a thermal cone.

Reproduce with Python, NumPy and SciPy. The computations use material wave vectors
and occupation-state swaps. All recorded data are predictions of a fixed protocol.
"""
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import expit, xlogy
from scipy.optimize import brentq


HERE = Path(__file__).resolve().parent
UNIT = np.eye(3)
BONDS = np.array([(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)])/np.sqrt(2)
AXES = np.vstack([UNIT, BONDS])
THERMAL = 7*np.pi**2/720
TRANSPARENCY = .4
T0 = .8


def port_vectors(population):
    # Same spin conjugation as in the native seven-orbital FCC transport test.
    rotations = np.concatenate(([UNIT],2*BONDS[:,:,None]*BONDS[:,None,:]-UNIT))
    return BONDS + TRANSPARENCY*np.einsum("a,aij,bj->bi",population,rotations,BONDS)


def measure_inverse_metric(ports):
    # At six distinct momenta, measure the positive energy squared of the released cone.
    cone = ports.T@BONDS/2
    probes = AXES[[0,1,2,3,5,7]]
    energies = np.linalg.norm(probes@cone.T,axis=1)
    rows = np.array([np.r_[n*n,2*n[0]*n[1],2*n[0]*n[2],2*n[1]*n[2]] for n in probes])
    components = np.linalg.solve(rows,energies**2)
    inv = np.diag(components[:3])
    inv[0,1]=inv[1,0]=components[3]
    inv[0,2]=inv[2,0]=components[4]
    inv[1,2]=inv[2,1]=components[5]
    return inv


def cube_sum(n, ports):
    # Antiperiodic material box. Constant material UV cutoff in all three directions.
    limit = 21*T0
    lattice = 2*limit/n*(np.arange(n)+.5-n/2)
    dk = lattice[1]-lattice[0]
    weight = (dk/(2*np.pi))**3
    ky,kz = np.meshgrid(lattice,lattice,indexing="ij")
    energies_at_unit = ports.T@BONDS/2
    total=np.zeros(3)
    flux=np.zeros(len(AXES))
    for kx in lattice:
        k=np.column_stack((np.full(ky.size,kx),ky.ravel(),kz.ravel()))
        p=k@energies_at_unit.T
        e=np.linalg.norm(p,axis=1)
        velocity=(p/e[:,None])@energies_at_unit
        filling=expit(-e/T0)
        logz=np.logaddexp(0,-e/T0)
        entropy=logz+e*filling/T0
        total += np.array([logz.sum(),e@filling,entropy.sum()])*weight
        flux += (entropy@np.maximum(velocity@AXES.T,0.))*weight
    return total,flux


def test_ensemble():
    populations={
        "flat":[.25]+[.125]*6,
        "loading":[.39,.19,.05,.14,.04,.09,.10],
        "redistribution":[.25,.09,.16,.195,.055,.16,.09],
    }
    rows=[]
    for n in (28,56,112):
        base,flat_flux=cube_sum(n,port_vectors(populations["flat"]))
        for name,pop in populations.items():
            assert np.isclose(sum(pop),1.) and min(pop)>0
            ports=port_vectors(pop)
            inv=measure_inverse_metric(ports)
            v=1/np.sqrt(np.linalg.det(inv))
            area=v*np.sqrt(np.einsum("ai,ij,aj->a",AXES,inv,AXES))
            actual,flux=(base,flat_flux) if name=="flat" else cube_sum(n,ports)
            s=base[2]
            bulk_inferred=(27/256)*actual[2]**4/(THERMAL*actual[1]**3)
            residual=flux/(s/4)-area
            record=dict(n=n,preparation=name,bulk_per_material_volume=actual.tolist(),
                        volume_gram=v,volume_calorimetry=bulk_inferred,
                        flux_per_material_area=flux.tolist(),area_gram=area.tolist(),
                        area_from_one_flat_entropy_density=(4*flux/s).tolist(),
                        worst_relative_area_error=float(np.max(abs(residual/area))),
                        flat_one_way_angular_error=float(np.max(abs(4*flat_flux/s-1))))
            if n==112:
                assert abs(bulk_inferred/v-1)<5.e-5
                assert record["worst_relative_area_error"]<.003
            rows.append(record)
    for name in populations:
        errors=[r["worst_relative_area_error"] for r in rows if r["preparation"]==name]
        assert all(fine<coarse/3 for coarse,fine in zip(errors,errors[1:]))
    return rows


def angle_swaps():
    # Exact classical diagonal sector of a physical random-unitary fermion mode SWAP.
    # Eight degenerate modes, a fixed source with Qxz and ordinary independent populations.
    rays=np.array([(x,y,z) for x in (-1,1) for y in (-1,1) for z in (-1,1)])/np.sqrt(3)
    r=len(rays)
    masks=np.arange(2**r)
    occ=((masks[:,None] >> np.arange(r)) & 1)
    f=.28
    rate=.73
    seed=rays[:,0]*rays[:,2]
    reference=np.prod(f**occ*(1-f)**(1-occ),axis=1)
    dp=reference*((occ-f)@seed)/(f*(1-f))
    starts,ends,values=[],[],[]
    for i,j in combinations(range(r),2):
        target=masks^((occ[:,i]^occ[:,j])*((1<<i)|(1<<j)))
        starts.extend(masks)
        ends.extend(target)
        values.extend(np.full(len(masks),rate/r))
        starts.extend(masks)
        ends.extend(masks)
        values.extend(np.full(len(masks),-rate/r))
    generator=coo_matrix((values,(ends,starts)),shape=(len(masks),len(masks))).tocsr()
    assert np.max(abs(generator@reference))<1e-14
    weights=np.maximum(rays@BONDS[[2,3]].T,0)
    score=np.log((1-f)/f)
    initial=score*(seed@weights)
    hessian=np.sum(dp**2/reference)
    out=[]
    for t in (0.,.3,1.,2.6):
        evolved=expm_multiply(t*generator,dp)
        slopes=score*(evolved@occ)@weights
        cost=np.sum(evolved**2/reference)
        assert np.max(abs(slopes-initial*np.exp(-rate*t)))<1e-11
        assert abs(cost/hessian-np.exp(-2*rate*t))<1e-13
        out.append(dict(time=t,flux_tilted=slopes.tolist(),hessian=cost,
                        flux_normalized=float(slopes[0]/initial[0]),hessian_normalized=cost/hessian))
    # Continuum angular quadrupole check via hemispherical quadrature with axis along the detector.
    mu,w=np.polynomial.legendre.leggauss(10)
    polar=(mu+1)/2
    phi=2*np.pi*np.arange(24)/24
    mu,phi=np.broadcast_arrays(polar[:,None],phi[None,:])
    result=[]
    for n in BONDS[[2,3]]:
        t1=UNIT[1]
        t2=np.cross(n,t1)
        direction=mu[:,:,None]*n+np.sqrt(1-mu**2)[:,:,None]*(np.cos(phi)[:,:,None]*t1+np.sin(phi)[:,:,None]*t2)
        mean=(np.pi/24)*np.sum(w[:,None]*mu*direction[:,:,0]*direction[:,:,2])
        angular=mean/np.pi
        assert abs(angular-n[0]*n[2]/4)<1e-13
        result.append(float(angular))
    return dict(nu=rate,population=f,records=out,normalized_continuum_tilted_factors=result)


def relative_entropy_balance():
    # Exact finite-state balance with a changed accessible one-particle spectrum,
    # a particle-conserving mode rotation and beta held by the same thermometer.
    e=np.array([.31,.43,.49,.86,1.14])
    f=expit(-e/T0)
    def entropy(p):
        return float(-sum(xlogy(p,p)+xlogy(1-p,1-p)))
    records=[]
    for step in (.15,.075,.0375):
        ep=e+step*np.array([.2,-.9,.4,.3,-.1])
        n=f.copy()
        n[1]=(np.cos(step)**2)*f[1]+(np.sin(step)**2)*f[3]
        n[3]=(np.sin(step)**2)*f[1]+(np.cos(step)**2)*f[3]
        fp=expit(-ep/T0)
        # State is a unitary rotation: eigenvalues (and entropy) are unchanged.
        energy=ep@n-e@f
        dlogz=float(np.sum(np.logaddexp(0,-ep/T0)-np.logaddexp(0,-e/T0)))
        divergence=-entropy(f)-np.sum(n*np.log(fp)+(1-n)*np.log(1-fp))
        assert abs(dlogz-divergence+energy/T0)<1e-14 and divergence>0
        records.append(dict(step=step,delta_energy=energy,delta_logz=dlogz,relative_entropy=divergence))
    return records


def curved_ball():
    # Semiclassical phase-space test, finite aperture, zero receiver backreaction.
    # The geometric control is a Gaussian chemical loading of a transparent orbital.
    radius, length = 60., 47.
    nodes, w = np.polynomial.legendre.leggauss(80)
    k = 40*T0*(nodes+1)/2
    measure = 40*T0*w*k*k/(4*np.pi**2)
    def gain(r,source):
        bias=source*np.exp(-r**2/(2*length**2))
        transparent=1/(1+3*np.exp(-bias))
        return 1+TRANSPARENCY*(transparent-(1-transparent)/3)
    def densities(r,source):
        velocity=gain(np.atleast_1d(r),source)
        energies=velocity[:,None]*k
        fill=expit(-energies/T0)
        entropy=np.logaddexp(0,-energies/T0)+energies*fill/T0
        return entropy@measure,(energies*fill)@measure,(entropy@measure)*velocity/4
    def contents(rim, source):
        r = rim*(nodes+1)/2
        s,e,_ = densities(r,source)
        volumes=2*np.pi*rim*w*r*r
        return volumes@s,volumes@e
    s0,e0=contents(radius,0.)
    calibration=densities(0.,0.)[0][0]/4
    x=radius*(nodes+1)/2
    radial_lapse=(radius**2-x**2)/(2*radius)
    dj=TRANSPARENCY*.25*np.exp(-x*x/(2*length**2))
    scalar=4*dj*(x*x/length**4-3/length**2)
    geometric_prediction=-.5*np.sum(2*np.pi*radius*w*x*x*radial_lapse*scalar)
    out=[]
    for step in (.08,.04,.02,.01):
        states=[]
        for source in (-step,step):
            rim=brentq(lambda rr: contents(rr,source)[0]-s0,.95*radius,1.05*radius,
                       xtol=1.e-12)
            _,energy=contents(rim,source)
            _,_,inflow=densities(rim,source)
            area=4*np.pi*rim*rim/gain(rim,source)**2
            area_from_entropy=4*np.pi*rim*rim*inflow[0]/calibration
            states.append([rim,energy/e0-1,area,area_from_entropy])
        d=(np.array(states[1])-states[0])/(2*step)
        assert max(abs(st[1]) for st in states)<1e-11
        assert abs(d[2]-d[3])<1e-7
        out.append(dict(step=step,minus=states[0],plus=states[1],area_slope=d[2],
                        area_from_flux_slope=d[3],relative_curvature_error=abs(d[3]/geometric_prediction-1)))
    assert out[-1]["relative_curvature_error"]<1e-5
    return dict(flat_radius=radius,source_width=length,flat_entropy=s0,flat_energy=e0,
                area_from_curvature_prediction=geometric_prediction,flat_flux_calibration=calibration,records=out)


if __name__=="__main__":
    output=dict(thermal_constant_per_helicity=THERMAL,temperature=T0,unit_speed=True,
                ensemble=test_ensemble(),redistribution=angle_swaps(),balance=relative_entropy_balance(),
                curved=curved_ball())
    (HERE/"aperture.json").write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print([(r["n"],r["preparation"],r["worst_relative_area_error"]) for r in output["ensemble"]])
