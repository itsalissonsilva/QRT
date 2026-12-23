"""Normalized stress-prepared real-scalar pair packets; signature (+---), covariant observables."""
from dataclasses import dataclass
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson


ROOT = Path(__file__).resolve().parent
METRIC = np.diag([1., -1., -1., -1.])
DEFAULT_EPS = .06
MATCHED_ENERGY = 1.e-4
PHASES = np.pi*np.array([1., 5.])/6


@dataclass(frozen=True)
class Grid:
    P: np.ndarray       # contravariant four-momenta
    omega: np.ndarray   # invariant mass
    weight: np.ndarray  # invariant two-particle phase-space measure, including identical-particle 1/2
    window: np.ndarray  # real preparation amplitude
    mass: float
    center: float
    width: float
    spatial_width: float
    orders: tuple
    rest: bool


@dataclass(frozen=True)
class Pulse:
    T: np.ndarray       # d<0|T_{mu nu}|Phi> per node, including quadrature
    Q: np.ndarray       # d<0|:partial_mu phi partial_nu phi:|Phi>
    phi2: np.ndarray    # d<0|:phi^2:|Phi>
    energy: float       # <Phi|H-Evac|Phi>
    norm: float         # norm of the source vector before normalizing


def sources():
    x, y, z = np.eye(3)
    B = {name: np.outer(u,u) for name,u in
         (("x",x),("y",y),("z",z),("xy_plus",(x+y)/np.sqrt(2)),
          ("xz_plus",(x+z)/np.sqrt(2)),("yz_plus",(y+z)/np.sqrt(2)))}
    B["trace"] = np.eye(3)/3
    B["xz_shear"] = B["xz_plus"]-(B["x"]+B["z"])/2
    B["mixture"] = .4*B["x"]-.3*B["y"]+.7*B["xz_shear"]+.2*B["yz_plus"]
    return B


def bump(x):
    """Compact, smooth and equal to one at the center. Input nodes lie strictly inside support."""
    return np.exp(1-1/(1-x*x))


def nodes(center, rest=False, width=.24, spatial_width=.24, mass=1.,
          orders=(44,24,4,8)):
    """P integration for a square-normalizable packet. rest=True is a spectral-density benchmark."""
    n_w,n_q,n_z,n_phi=orders
    if center-width<=2*mass or width<=0 or spatial_width<=0:
        raise ValueError("The mass band must lie strictly above the pair threshold.")
    u,wu=leggauss(n_w)
    omegas=center+width*u
    if rest:
        momenta=np.zeros((1,3))
        q_weight=np.ones(1)
        spatial_window=np.ones(1)
    else:
        v,wv=leggauss(n_q)
        q=spatial_width*(1+v)/2
        z,wz=leggauss(n_z)
        az=2*np.pi*np.arange(n_phi)/n_phi
        x,y=np.sqrt(1-z[:,None]**2)*np.array([np.cos(az),np.sin(az)])[:,None,:]
        directions=np.stack(np.broadcast_arrays(x,y,z[:,None]),axis=-1).reshape(-1,3)
        momenta=(q[:,None,None]*directions).reshape(-1,3)
        q_weight=(wv*q**2*spatial_width/2)[:,None]*np.repeat(wz*2*np.pi/n_phi,n_phi)
        q_weight=q_weight.ravel()
        spatial_window=np.repeat(bump(q/spatial_width),len(directions))
    count=len(momenta)
    omega=np.repeat(omegas,count)
    pvec=np.tile(momenta,(n_w,1))
    p0=np.sqrt(omega**2+np.sum(pvec*pvec,axis=1))
    measure=(wu[:,None]*width*q_weight).ravel()*(omega/p0)
    measure*=np.sqrt(1-(2*mass/omega)**2)/(16*np.pi*(2*np.pi)**4)
    profile=(bump(u)[:,None]*spatial_window).ravel()
    return Grid(np.column_stack([p0,pvec]),omega,measure,profile,mass,center,width,
                spatial_width,tuple(orders),rest)


def transitions(grid, B):
    """Angular integration of minimal scalar stress matrix elements against source B^{ij}T_ij."""
    B=np.array(B,dtype=float)
    if B.shape!=(3,3) or not np.allclose(B,B.T):
        raise ValueError("Expected a real symmetric spatial stress preparation.")
    p=grid.P@METRIC
    pp=p[:,:,None]*p[:,None,:]
    s=grid.omega**2
    r2=s/4-grid.mass**2
    transverse=pp/s[:,None,None]-METRIC
    dB=np.einsum("nij,ij->n",transverse[:,1:,1:],B)
    dBd=transverse[:,:,1:]@B@transverse[:,1:,:]
    src=(2*r2/3-s/2)*dB
    ell_pair=((-s*r2/6+2*r2**2/15)*dB)[:,None,None]*transverse
    ell_pair+=(4*r2**2/15)[:,None,None]*dBd
    qform=-.5*src[:,None,None]*pp+2*ell_pair
    stress=qform+(.5*s*src)[:,None,None]*METRIC
    src_sq=np.einsum("nij,ij->n",stress[:,1:,1:],B)
    density=grid.weight*(grid.window**2)*src_sq
    norm_sq=float(density.sum())
    if norm_sq<=0:
        raise ValueError("Source has zero norm.")
    norm=np.sqrt(norm_sq)
    weight=grid.weight*grid.window/norm
    return Pulse(weight[:,None,None]*stress,weight[:,None,None]*qform,
                 weight*2*src,float(density@grid.P[:,0]/norm_sq),float(norm))


def wedge_slice(grid,B,n,full_pulse=None):
    """Integrate the actual 3-D pulse over the entire physical transverse plane at v=0 origin.

    Returns the one-dimensional momentum slice and transition form factors with the ORIGINAL
    three-dimensional ket normalization, multiplied by (2pi)^2 delta^2(P_perp).
    """
    if grid.rest:
        raise ValueError("Full-plane wedge is defined for the 3D packet, not a uniform rest mode.")
    n=np.array(n,dtype=float)
    if n.shape!=(3,) or not np.isclose(n@n,1):
        raise ValueError("Expected a unit normal.")
    if full_pulse is None:
        full_pulse=transitions(grid,B)
    u,wu=leggauss(grid.orders[0])
    # Split at q=0 so that radial quadrature has the same accuracy as in the full 3D packet.
    v,wv=leggauss(grid.orders[1])
    qr=grid.spatial_width*(1+v)/2
    q=np.r_[-qr,qr]
    dq=np.tile(wv*grid.spatial_width/2,2)
    omega=np.repeat(grid.center+grid.width*u,len(q))
    qv=np.tile(q,len(u))
    p0=np.sqrt(omega**2+qv**2)
    measure=(wu[:,None]*grid.width*dq).ravel()*(omega/p0)
    measure*=np.sqrt(1-(2*grid.mass/omega)**2)/(16*np.pi*(2*np.pi)**2)
    window=(bump(u)[:,None]*bump(q/grid.spatial_width)).ravel()
    g=Grid(np.column_stack([p0,qv[:,None]*n]),omega,measure,window,grid.mass,
           grid.center,grid.width,grid.spatial_width,grid.orders,False)
    projected=transitions(g,B)
    ratio=projected.norm/full_pulse.norm
    return g,Pulse(projected.T*ratio,projected.Q*ratio,projected.phi2*ratio,
                   full_pulse.energy,full_pulse.norm)


def target_amplitude(energy,epsilon=DEFAULT_EPS):
    """Positive mean excitation energy for this normalized two-branch state."""
    return epsilon**2*energy/(1+epsilon**2)


def matched_epsilon(pair_energy, target=MATCHED_ENERGY):
    """Fix the laboratory source energy, independently of every detector and area result."""
    if not 0<target<pair_energy:
        raise ValueError("Target must lie between the vacuum and normalized excitation means.")
    return np.sqrt(target/(pair_energy-target))


def half_ray(pulse,grid,n,phase):
    k=np.r_[1.,n]
    D=grid.P[:,0]-grid.P[:,1:]@n
    signal=np.einsum("i,nij,j->n",k,pulse.T,k)
    # Slopes at eps=0. A finite vacuum-pair interference uses eps/(1+eps**2).
    return np.array([2*np.sin(phase)*np.sum(signal/D),
                     -2*np.cos(phase)*np.sum(signal/D**2)])


def time_integration():
    # Azimuthal degeneracy for k along z reduces the total number of unequal frequencies.
    center=3.2
    nphi=8
    grid=nodes(center,orders=(90,8,8,nphi))
    pulse=transitions(grid,sources()["z"])
    k=np.array([1.,0.,0.,1.])
    amplitudes=np.einsum("i,nij,j->n",k,pulse.T,k).reshape(-1,nphi).sum(1)
    frequency=(grid.P[:,0]-grid.P[:,3]).reshape(-1,nphi)[:,0]
    time=np.linspace(0,220,5501)
    signal=np.zeros(len(time),dtype=complex)
    for first in range(0,len(time),64):
        section=slice(first,first+64)
        signal[section]=np.exp(-1j*np.outer(time[section],frequency))@amplitudes
    estimates=[]
    # A smooth cutoff avoids endpoint oscillations in numerical time integration.
    for cutoff in (60.,100.,180.,220.):
        wtime=np.clip(2-2*time/cutoff,0,1)
        taper=wtime**5*(126-420*wtime+540*wtime**2-315*wtime**3+70*wtime**4)
        row=[]
        for phase in PHASES:
            trace=2*np.real(np.exp(1j*phase)*signal)
            measured=np.array([simpson(taper*trace,x=time),simpson(taper*time*trace,x=time)])
            expected=half_ray(pulse,grid,k[1:],phase)
            row.append(dict(phase=float(phase),time_integral=measured.tolist(),
                            frequency_integral=expected.tolist(),
                            max_relative_error=float(np.max(abs(measured/expected-1)))))
        estimates.append(dict(time_cutoff=cutoff,results=row))
    assert max(r["max_relative_error"] for r in estimates[-1]["results"])<5e-5
    return estimates


def aperture_test():
    """Independent large Gaussian aperture limit at fixed 3-D source normalization."""
    grid=nodes(3.2,orders=(18,24,90,1))
    n=np.array([0.,0.,1.])
    B=sources()["z"]
    wave=transitions(grid,B)
    k=np.r_[1.,n]
    D=grid.P[:,0]-grid.P[:,3]
    A=np.einsum("i,nij,j->n",k,wave.T,k)
    g,w=wedge_slice(grid,B,n,wave)
    plane=half_ray(w,g,n,PHASES[0])
    widths=[]
    q2=np.sum(grid.P[:,1:3]**2,axis=1)
    for R in (15.,35.,70.,120.):
        aperture=2*np.pi*R**2*np.exp(-.5*R**2*q2)
        response=np.array([2*np.sin(PHASES[0])*np.sum(aperture*A/D),
                           -2*np.cos(PHASES[0])*np.sum(aperture*A/D**2)])
        widths.append(dict(width=R,window=response.tolist(),whole_plane=plane.tolist(),
                           max_relative_error=float(max(abs(response/plane-1)))))
    errors=[row["max_relative_error"] for row in widths]
    assert all(a>b for a,b in zip(errors,errors[1:])) and errors[-1]<.02
    return widths


def normalization_convergence():
    # Angular polynomials in the invariant norm have degree at most four.
    # l=0 and l=2 cover all source norms by rotational invariance.
    rows=[]
    for center in (2.6,3.2,3.6):
        for name in ("trace","xz_shear"):
            B=sources()[name]
            estimates=[]
            for nw,nq in ((24,6),(36,16),(44,24),(64,36),(80,48)):
                g=nodes(center,orders=(nw,nq,3,5))
                wave=transitions(g,B)
                estimates.append(dict(orders=[nw,nq],source_norm=wave.norm,
                                      normalized_pair_energy=wave.energy))
            for row in estimates:
                row["relative_norm_error"]=abs(row["source_norm"]/estimates[-1]["source_norm"]-1)
            assert estimates[2]["relative_norm_error"]<1e-7
            rows.append(dict(center=center,source=name,quadratures=estimates))
    return rows


def main():
    normals=list(sources().values())[:6]
    x,y,z=np.eye(3)
    rays=np.array([x,y,z,(x+y)/np.sqrt(2),(x+z)/np.sqrt(2),(y+z)/np.sqrt(2),(x-z)/np.sqrt(2)])
    record=[]
    for center in (2.6,3.2,3.6):
        grid=nodes(center)
        rows=[]
        tensor_columns=[]
        for name,B in sources().items():
            wave=transitions(grid,B)
            ward=np.einsum("ni,nij->nj",grid.P,wave.T)
            error=float(np.max(abs(ward))/np.max(abs(wave.T)))
            assert error<1.e-12
            a=wave.T.sum(axis=0)[1:,1:]
            tensor_columns.append([np.sum(h*a) for h in normals])
            responses=np.array([[half_ray(wave,grid,n,phi) for n in rays] for phi in PHASES])
            np.testing.assert_allclose(responses[0,:,0],responses[1,:,0],rtol=1e-13,atol=1e-15)
            np.testing.assert_allclose(responses[0,:,1],-responses[1,:,1],rtol=1e-13,atol=1e-15)
            plane=[]
            for n in rays:
                g,wa=wedge_slice(grid,B,n,wave)
                plane.append([half_ray(wa,g,n,phi).tolist() for phi in PHASES])
            eps=matched_epsilon(wave.energy)
            rows.append(dict(source=name,pair_energy=wave.energy,
                             fixed_epsilon_energy=target_amplitude(wave.energy),pair_norm=wave.norm,
                             matched_epsilon=eps,energy_above_vacuum=target_amplitude(wave.energy,eps),
                             stress_spatial=a.tolist(),half_flux_and_moment=responses.tolist(),
                             full_plane_flux_and_moment_by_ray=plane,
                             max_relative_ward_error=error))
        rot=np.array([r["pair_energy"] for r in rows[:6]])
        np.testing.assert_allclose(rot,rot[0],rtol=1e-12)
        singular=np.linalg.svd(np.array(tensor_columns[:6]),compute_uv=False)
        assert singular[-1]/singular[0]>1e-3
        record.append(dict(center=center,rotation_energy_spread=float(np.ptp(rot)),
                           stress_singular_values=singular.tolist(),sources=rows))
    result=dict(mass=1.,half_width=.24,spatial_cutoff=.24,orders=list(grid.orders),reference_epsilon=DEFAULT_EPS,
                common_energy_above_vacuum=MATCHED_ENERGY,
                phases=PHASES.tolist(),ray_order=["x","y","z","xy+","xz+","yz+","xz-"],
                bands=record,time_domain=time_integration(),gaussian_apertures=aperture_test(),
                norm_refinements=normalization_convergence())
    (ROOT/"packets.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    for band in record:
        print(band["center"],band["sources"][2]["energy_above_vacuum"],
              np.array(band["sources"][2]["half_flux_and_moment"])[:,2,:].tolist(),
              band["stress_singular_values"][-1])
    print("direct time integral",result["time_domain"][-1]["results"])


if __name__=="__main__":
    main()
