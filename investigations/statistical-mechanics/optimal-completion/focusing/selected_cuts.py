"""Selected local-lapse ground states and three independent meters on the existing axial slab."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal, eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

G = .1
VF = 2.0  # undriven half-filled -2 cos(k) band, material clock


def entropy(c):
    p = np.clip(eigvalsh(c),0,1)
    return float(-sum(xlogy(p,p)+xlogy(1-p,1-p)))


def spectrum(n):
    idx = np.arange(-n//2,n//2)
    k = (idx+.5)*2*np.pi/n
    sites = np.arange(n)+.5
    return k, np.exp(1j*np.outer(sites,k))/np.sqrt(n), -2*np.cos(k)


def flat_entropy(n, size):
    k,phi,en = spectrum(n)
    sub = phi[:size,en<0]
    return entropy(sub@sub.conj().T)


def readout(n, length):
    # The vacuum interval covariance and the tridiagonal circle-lapse matrix
    # commute. Project onto occupied AND empty modes for a stable logarithm.
    k,phi,en = spectrum(n)
    kappa=np.pi/n
    xb=np.arange(1,length)
    weight=(np.cos(2*kappa*(xb-length/2))-np.cos(kappa*length))/(2*kappa*np.sin(kappa*length))
    _, modes=eigh_tridiagonal(np.zeros(length),-weight)
    coeff = modes.T @ phi[:length]
    p=(abs(coeff[:,en<0])**2).sum(axis=1)
    h=(abs(coeff[:,en>0])**2).sum(axis=1)
    return (coeff[:,en<0].conj().T*np.log(h/p))@coeff[:,en>0]


def translated_sum(vertices, n, diff):
    coeff = np.zeros(n,complex)
    np.add.at(coeff, diff.ravel()%n, vertices.ravel())
    return 2*np.real(n*np.fft.ifft(coeff))


def field(x,n,profile,width):
    z=(x-.375*n)/width
    if profile=="two_lobes":
        return np.maximum(0,1-((z+.36)/.64)**2)**6-.55*np.maximum(0,1-((z-.40)/.60)**2)**6
    return np.maximum(0,1-z**2)**6


def matrix_hopping(weights):
    n=len(weights)
    h=np.zeros((n,n))
    x=np.arange(n)
    h[x,(x+1)%n]=-weights
    h[-1,0]*=-1
    return h+h.T


def run(n, profile, line_limit=False):
    k,phi,en=spectrum(n)
    occ=en<0
    holes=np.flatnonzero(occ)
    part=np.flatnonzero(~occ)
    width=1.5*np.sqrt(n) if line_limit else n/8
    weights=field(np.arange(n)+1,n,profile,width)
    # Native signed bond energy source; half filling removes the chemical term.
    vmat=matrix_hopping(weights)
    block=phi[:,part].conj().T@vmat@phi[:,holes]
    delta=-block/(en[part,None]-en[None,holes])
    dif=part[:,None]-holes
    ph=phi[:,part]@delta@phi[:,holes].conj().T
    dc=ph+ph.conj().T
    p0=phi[:,holes]@phi[:,holes].conj().T
    assert np.max(abs(np.diag(dc)))<1e-12
    bond=-2*np.r_[np.diag(dc,1).real,-dc[-1,0].real]
    site=(np.roll(bond,1)+bond)/2
    flat=flat_entropy(n,n//2)
    flat_q=flat_entropy(n,n//4)
    eta_long=(flat-flat_q)/np.log(1/np.sin(np.pi/4))
    # Compare two flat states of the same 3x3 tube at the same g, filling,
    # circumference and axial clock. The uniform transverse gain is the
    # independently clamped control. The two fixed-volume apertures contain
    # n/2 and n/4 axial cells, respectively. Both full vacua are unique.
    flat_pair=[]
    mean_b=float(en[occ].sum()/n)
    for gain,length,ent in ((1., n//2,flat),(1/np.sqrt(2.),n//4,flat_q)):
        bare=gain-G*mean_b
        area=9/gain**2
        # ||b_x|| <= 1, L_perp eigenvalues 0,3,6. The nonuniform axial
        # kinetic contributes >= -2 per nonuniform particle, at mu=0.
        transverse_lower=3*(bare-G)-2
        axial_gap=float(np.min(abs(en)))
        assert transverse_lower>0 and axial_gap>1e-12
        assert abs(bare+G*mean_b-gain)<1e-12
        flat_pair.append(dict(axial_length=n,opening_cells=length,transverse_shape=[3,3],
            flat_gain=gain,bare_gain=bare,mean_native_bond_energy=mean_b,
            one_face_area=area,two_face_area=2*area,proper_volume=area*length,
            original_grand_chemical_potential=0.,full_conditional_entropy=-ent,
            axial_particle_gap=axial_gap,nonuniform_particle_cost_lower_bound=transverse_lower,
            full_grand_gap_lower_bound=min(transverse_lower,axial_gap)))
    first,second=flat_pair
    assert abs(first["proper_volume"]-second["proper_volume"])<1e-9
    delta_area=second["two_face_area"]-first["two_face_area"]
    assert abs(delta_area-18)<1e-10 and abs(mean_b+2/(n*np.sin(np.pi/n)))<1e-12
    eta_screen=(second["full_conditional_entropy"]-first["full_conditional_entropy"])/delta_area
    # Keep the original 3x4 comparison in the invariant empty-transverse-band
    # sector as a diagnostic. At half filling its full grand ground state
    # has no corresponding lower-gap certificate.
    n2=3*n//4
    eta_34_sector=(flat-flat_entropy(n2,n2//2))/(2*(12-9))
    modular=translated_sum(delta*readout(n,n//2).T,n,dif)
    # Chord from two parity-allowed nearest endpoint pairs, with no entropy input.
    x=np.arange(n); y=(x+n//2)%n
    logd=-.5*np.real(dc[(x-1)%n,y]/p0[(x-1)%n,y]+dc[x,(y-1)%n]/p0[x,(y-1)%n])
    # Both half-circle cuts are away from the source for the reference start x=0.
    stat=-.5*(modular-modular[0])
    projective=-.5*eta_long*(logd-logd[0])
    # Site coordinates are x=j+.5 and cut coordinates x=j. Interpolate energy.
    ecut=(site+np.roll(site,1))/2
    tnull=(ecut-ecut[0])/(2*VF)
    kappa=np.pi/n
    d2s=np.roll(stat,-1)-2*stat+np.roll(stat,1)+4*kappa*kappa*stat
    # The active end is between n/4 and n/2; its antipode does not cross the source.
    window=np.arange(n//4+2,n//2-1)
    norm=lambda a:np.linalg.norm(a[window])
    focus_error=norm(d2s+2*np.pi*tnull)/norm(2*np.pi*tnull)
    proj_error=norm(projective-stat)/norm(stat)
    profile_error=norm(stat+field(x,n,profile,width)/12)/norm(stat)

    # Sample the two-cut entropy and transverse service on the SAME half-ring.
    # Moving either cut to maintain volume has zero first-order effect on total
    # flat entropy at half circumference and on flat transverse cross-section.
    darea=-18*G*(ecut+np.roll(ecut,-n//2))
    # Fair null-screen comparison also uses a real-time, fixed other characteristic.
    # x=(u0+v)/2 is an actual site at the sampled odd values of v.
    u0=n//8
    vs=np.arange(n//4+1,n//2,2)
    ep,eh=en[part],en[holes]
    pe,he=k[part],k[holes]
    # Site energy vertex from symmetric endpoint assignments of -hopping.
    e_vertex=(-np.cos(pe[:,None])-np.cos(he[None,:]))
    # Lattice continuity current on the adjacent half-bonds, averaged to the
    # same site. The half-bond divided difference is 2 sin((p+h)/2).
    j_vertex=e_vertex*2*np.sin((pe[:,None]+he[None,:])/2)*np.cos((pe[:,None]-he[None,:])/2)
    def flight(v):
        place=(u0+v)/2
        time=(v-u0)/(2*VF)
        phase=np.exp(1j*(pe*place-ep*time))[:,None]*np.exp(-1j*(he*place-eh*time))[None,:]
        val=delta*phase
        return 2*np.real(np.array([np.sum(val*e_vertex),np.sum(val*j_vertex)]))/n
    far_v=n//8+1
    baseline=flight(far_v)
    beam,current=np.array([flight(v)-baseline for v in vs]).T
    stress_flight=(beam-current/VF)/(2*VF)
    area_null=-18*G*beam
    profile_s=stat[vs]
    # One measured area for the whole 3x3 transverse pencil; c is integrated
    # over that pencil. Remove the same constant baseline of both profiles.
    profile_s=profile_s-stat[far_v]
    step=vs[1]-vs[0]
    optical_second=np.diff(area_null,n=2)/step**2
    stat_second=np.diff(profile_s,n=2)/step**2
    flux=2*np.pi*stress_flight[1:-1]
    window_res=lambda a:float(np.linalg.norm(a+flux)/np.linalg.norm(flux))
    flight_focus=dict(statistical_circle_residual=window_res(stat_second+4*kappa**2*profile_s[1:-1]),
                      statistical_line_residual=window_res(stat_second),
                      transverse_line_residual=window_res(eta_screen*optical_second),
                      transverse_over_statistical_second=float(np.linalg.norm(eta_screen*optical_second)/np.linalg.norm(stat_second)))
    mid=int(.375*n)
    entry=int(np.argmin(abs(vs-mid)))
    out=dict(length=n,profile=profile,scaling="line" if line_limit else "fixed_fraction",
             pulse_halfwidth=width,calibration=dict(eta_transverse=eta_screen,flat_entropy_per_logchord=eta_long,
                 full_same_tube_fixed_volume_pair=flat_pair,
                 primary_flat_two_face_secant_area_difference=delta_area,
                 diagnostic_eta_3x4_fixed_empty_transverse_sector=eta_34_sector),
             relative_rms=dict(statistical_focusing=focus_error,longitudinal_prediction=proj_error,
                              continuum_cut_profile=profile_error),
             null_pencil=dict(v=vs.tolist(),statistical=profile_s.tolist(),priced_area=area_null.tolist(),
                              independent_stress=(tnull[vs]).tolist(),real_time_chiral_stress=stress_flight.tolist(),
                              real_time_focus=flight_focus,
                              dimensionless_stat_second=(d2s[vs]*n*n).tolist(),
                              coordinate_stress=n*n*tnull[vs][entry],
                              median_near_peak=int(vs[entry]),stat_near_peak=profile_s[entry],
                              eta_area_near_peak=eta_screen*area_null[entry],
                              price_prediction_rms_over_stat=np.linalg.norm(eta_screen*area_null)/np.linalg.norm(profile_s),
                              normalized_residual=np.linalg.norm(profile_s-eta_screen*area_null)/np.linalg.norm(profile_s)),
             # This centered interval contains the source completely.
             overlapping=[])
    finite=[]
    for start in (0,n//16,n//8):
        out["overlapping"].append(dict(start=start,delta_completion=-modular[start],eta_area_fixed_volume=eta_screen*darea[start],
                                       flat_chord_prediction=-eta_long*logd[start]))
    if n<=384:
        step=1e-4
        full=matrix_hopping(np.ones(n))
        def solve(s):
            e,u=eigh(full+s*vmat)
            filled=u[:,e<0]
            p=filled@filled.T
            return p,float(np.sum(e[e<0])),e[e>0].min()
        pp,eg,gap=solve(step)
        pm,_,_=solve(-step)
        err=np.linalg.norm((pp-pm)/(2*step)-dc)/np.linalg.norm(dc)
        assert err<2e-6
        for start in (0,n//8,mid):
            sel=(np.arange(n//2)+start)%n
            idx=np.ix_(sel,sel)
            fd=(entropy(pp[idx])-entropy(pm[idx]))/(2*step)
            finite.append(dict(start=start,entropy_slope=fd,modular=modular[start],error=abs(fd-modular[start])))
        assert max(z['error'] for z in finite)<1e-6
        out["finite_ground_check"]=dict(s=step,relative_projector_error=err,observed_gap_to_particle=gap,
                                       ground_energy=eg,energy_equality_error=float(abs(np.trace((full+step*vmat)@pp)-eg)),
                                       modular_slopes=finite)
    return out


def main():
    rows=[run(n,f) for n in (192,384,768) for f in ("one_bump","two_lobes")]
    rows.extend(run(n,"one_bump",True) for n in (256,512,1024))
    for row in rows:
        print(row["length"],row["profile"],row["scaling"],row["relative_rms"],row["null_pencil"]["real_time_focus"])
    for profile in ("one_bump","two_lobes"):
        family=[r for r in rows if r["profile"]==profile and r["scaling"]=="fixed_fraction"]
        assert all(b["relative_rms"]["statistical_focusing"]<.3*a["relative_rms"]["statistical_focusing"]
                   for a,b in zip(family,family[1:]))
    assert all(r["calibration"]["eta_transverse"]>0 for r in rows)
    path=Path(__file__).with_name("selected_cuts.json")
    path.write_text(json.dumps(rows, indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(1):
        main()

