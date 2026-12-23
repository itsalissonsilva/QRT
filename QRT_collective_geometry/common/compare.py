"""Four diagnostics on the occupied, locally dressed BCC acoustic model."""
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent
GAMMA = .5
MASS = 1.
SPRING = .25
STRAINS = (0., .4, np.pi/4, .8, 1.2, np.pi/2)
WILSON = .5
SX = np.array([[0,1],[1,0]])
SY = np.array([[0,-1j],[1j,0]])
SZ = np.diag([1.,-1.])
DIRAC = np.array([np.kron(SX,x) for x in (SX,SY,SZ)]+[np.kron(SZ,np.eye(2))])


def gaussian_moments(order):
    x,w = leggauss(order)
    kx=(x+1)*np.pi/2
    ky=(x+1)*np.pi/4
    c = np.cos(kx[:,None,None])*np.cos(ky[None,:,None])*np.cos(ky[None,None,:])
    omega = np.sqrt(8*SPRING*(1-c)/MASS)
    weights = w[:,None,None]*w[None,:,None]*w[None,None,:]/8
    return float(np.sum(weights/(2*MASS*omega))),float(np.sum(weights*(1-c)/(MASS*omega)))


def rod_data(strain,variance):
    def keep(s):
        return (1+np.cos(2*GAMMA*s)*np.exp(-2*GAMMA**2*variance))/2
    prob=keep(strain)
    # Oscillator matrix element independently evaluates the same physical projection.
    a=np.diag(np.sqrt(np.arange(1,33)),1)
    phase=expm(1j*GAMMA*(strain*np.eye(33)+np.sqrt(variance)*(a+a.T)))
    coherent=(phase+phase.conj().T)/2
    exclusive=float(np.linalg.norm(coherent[:,0])**2)
    inclusive=float(np.linalg.norm(phase[:,0])**2)
    assert abs(exclusive-prob)<1e-12 and abs(inclusive-1)<1e-12
    j=float(np.sqrt(prob/keep(0)))
    return dict(winding=strain,keep_flavor_probability=exclusive,absolute_keep_gain=float(np.sqrt(exclusive)),all_flavors_probability=inclusive,
                relative_gain=j,relative_rod_price=1/j,rod_modular_center_over_actual=1/j)


def verify_spectral_prices(rows,count=300_000):
    dirs=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    rng=np.random.default_rng(147632)
    z=rng.standard_normal((count,4))
    z=z[np.linalg.norm(z,axis=1)<3.]
    threshold_bound=16.
    threshold=rng.uniform(-threshold_bound,threshold_bound,len(z))
    origin=threshold<0
    # One threshold coin and four simultaneous currents precede choice of target.
    # In the homogeneous charts all four ports are equivalent.
    baseline=None
    for row in rows:
        j=row["relative_gain"]
        r=np.full(4,1/j)
        meter=np.diag(r)-np.outer(r,r)/r.sum()
        p=dirs.T@meter
        gram=p@p.T/4
        np.testing.assert_allclose(gram,np.eye(3)/j**2,atol=1e-14)
        heights=4*(z@meter.T)
        assert abs(heights).max()<threshold_bound
        nsplit=int(np.sum((heights[:,0]>threshold)!=origin))
        if baseline is None:
            baseline=nsplit
        row["spectral_price_gram_diagonal"]=gram.diagonal().tolist()
        row["threshold_trials_accepted"]=len(z)
        row["threshold_native_pair_splits"]=nsplit
        row["sampled_relative_cut_price"]=nsplit/baseline
        assert abs(nsplit/baseline-1/j)<.015


def energy(kx,ky,mass=0.):
    c=np.cos(kx)*np.cos(ky)
    return np.sqrt((np.sin(kx)*np.cos(ky))**2+(np.cos(kx)*np.sin(ky))**2+
                   (mass+WILSON*(1-c))**2)


def packet(momenta,center,width):
    v=np.exp(-.25*((momenta-center)/width)**2)
    return v/np.linalg.norm(v)


def shift_rate(initial,phase,time):
    initial=initial.reshape(len(initial),-1)
    v=np.fft.ifft(initial*phase[:,None],axis=0,norm="ortho")
    v0=np.fft.ifft(initial,axis=0,norm="ortho")
    xangle=np.exp(2j*np.pi*np.arange(len(v))/len(v))
    before=xangle@np.sum(abs(v0)**2,axis=1)
    after=xangle@np.sum(abs(v)**2,axis=1)
    return float(len(v)/(2*np.pi*time)*np.angle(after/before))


def ramsey(kind,kappa,size=65536):
    # P is total longitudinal momentum. The neutral pair has momenta
    # (P/2,+kappa,0),(P/2,-kappa,0) for the excitation and hole.
    p=2*np.pi*np.fft.fftfreq(size)
    if kind=="neutral_pair":
        def e(p,scale):
            return 2*energy(p/2,scale)
        center=1.5*kappa
    else:
        def e(p,scale):
            return energy(p,0.,mass=scale)
        center=.75*kappa
    width=.006*kappa
    time=18/kappa
    clock=[]
    for pp in (0.,center):
        v=packet(p,pp,width)
        e0=e(p,kappa)
        first=e(p,kappa*(1-.001))
        second=e(p,kappa*(1+.001))
        # The interference visibility and beat frequency are measured on evolved packets.
        beat=np.vdot(v*np.exp(-1j*time*first),v*np.exp(-1j*time*second))
        clock.append(dict(speed=shift_rate(v,np.exp(-1j*time*e0),time),
                          rate=float(-np.angle(beat)/time),visibility=float(abs(beat))))
    ratio=clock[1]["rate"]/clock[0]["rate"]
    v=clock[1]["speed"]
    return dict(kind=kind,mass_or_transverse_momentum=kappa,rest=clock[0],moving=clock[1],
                measured_ratio=ratio,from_flat_metric=float(np.sqrt(1-v*v)))


def massless_pulse(k,size=32768):
    p=2*np.pi*np.fft.fftfreq(size)
    e=energy(p,0)
    # Project a rest-orbital seed onto the native four-component positive band.
    kinetic=np.sin(p)[:,None]*DIRAC[0][:,0]
    mass=WILSON*(1-np.cos(p))[:,None]*DIRAC[3][:,0]
    spin=np.eye(4)[:,0]+(kinetic+mass)/np.where(e>1e-14,e,1.)[:,None]
    spin/=np.linalg.norm(spin,axis=1)[:,None]
    v=packet(p,k,.035*k)[:,None]*spin
    return shift_rate(v,np.exp(-1j*e*24),24)


def free_covariance(pts,side):
    # A primitive-cell transform also includes the y,z offsets of odd x layers.
    k1=2*np.pi*(np.arange(side)+.5)/side
    k2=2*np.pi*np.fft.fftfreq(side//2)
    y,z=np.meshgrid(k2/2,k2/2,indexing="ij")
    x=k1[:,None,None]-y-z
    signs=[np.sin(x)*np.cos(y)*np.cos(z),np.cos(x)*np.sin(y)*np.cos(z),
           np.cos(x)*np.cos(y)*np.sin(z),WILSON*(1-np.cos(x)*np.cos(y)*np.cos(z))]
    h=np.einsum("axyz,aij->xyzij",signs,DIRAC)
    ek=np.sqrt(sum(t*t for t in signs))
    occ=(np.eye(4)-h/ek[...,None,None])/2
    fft=np.fft.ifftn(occ,axes=(0,1,2))
    delta=pts[:,None,:]-pts[None,:,:]
    dx,dy,dz=np.moveaxis(delta,-1,0)
    sub=fft[dx%side,((dy-dx)//2)%(side//2),((dz-dx)//2)%(side//2)]*np.exp(1j*np.pi*dx/side)[...,None,None]
    c=sub.transpose(0,2,1,3).reshape(4*len(pts),-1)
    assert np.linalg.norm(c-c.conj().T)<2e-12
    return c


def modular_spectrum(side=48,radius=4.2):
    coords=np.arange(-int(radius),int(radius)+1)
    pts=np.stack(np.meshgrid(coords,coords,coords,indexing="ij"),axis=-1).reshape(-1,3)
    pts=pts[(np.sum(pts**2,axis=1)<radius*radius)&(pts[:,0]%2==pts[:,1]%2)&(pts[:,1]%2==pts[:,2]%2)]
    c=free_covariance(pts,side)
    vals,v=np.linalg.eigh(c)
    # O is the flavor-resolved matter charge smeared around the center. It commutes
    # with dressing and with the unitary changing the winding at each station.
    smear=np.repeat(np.exp(-np.sum(pts*pts,axis=1)/4),4)
    op=v.conj().T@(smear[:,None]*v)
    def correl(sigma,clip):
        f=np.clip(vals,clip,1-clip)
        spec=np.log1p(-f)-np.log(f)
        w=np.sqrt(f*(1-f))
        # Real, normalized connected KMS half-strip two-point function.
        w=w[:,None]*w[None,:]*abs(op)**2
        return float(np.sum(w*np.cos(sigma*(spec[:,None]-spec[None,:])))/w.sum())
    return len(pts),correl


def two_station_matter(variance,strains,sigma):
    # Full four-spinor one-flavor CAR at two BCC neighbours. The other occupied
    # flavor and the geometry are traced in the bare-matter experiment.
    c=free_covariance(np.array([[0,0,0],[1,1,1]]),48)
    precision=c@np.linalg.inv(np.eye(8)-c)
    weight=float(np.linalg.det(np.eye(8)-c).real)
    offdiag=abs(c[:4,4:])**2
    i,j=np.unravel_index(np.argmax(offdiag),offdiag.shape)
    i,j=int(i),int(j)
    original=-float(offdiag[i,j])
    wick=np.exp(-GAMMA**2*variance)*original
    assert abs(wick-original)>1e-6
    data=[]
    for amp,strain in [(0.,0.)]+[(GAMMA,s) for s in strains]:
        total,zero,measured,mean=0.,0.,0.,0.
        for n in range(9):
            ix=np.asarray(list(combinations(range(8),n)),dtype=int)
            if n:
                block=weight*np.linalg.det(precision[ix[:,None,:,None],ix[None,:,None,:]])
            else:
                block=np.full((1,1),weight,dtype=complex)
            nr=np.sum(ix>=4,axis=1)
            op=2*nr-n
            delta=nr[:,None]-nr[None,:]
            block*=np.exp(1j*amp*strain*delta-.5*amp**2*variance*delta**2)
            lam,v=np.linalg.eigh(block)
            assert lam.min()>0
            total+=lam.sum()
            mean+=np.trace(block@np.diag(op)).real
            ob=v.conj().T@(op[:,None]*v)
            w=np.sqrt(lam[:,None]*lam[None,:])*abs(ob)**2
            loglam=np.log(lam)
            zero+=w.sum()
            measured+=np.sum(w*np.cos(sigma*(loglam[:,None]-loglam[None,:])))
        assert abs(total-1)<3e-13 and abs(mean)<3e-13
        data.append(dict(gamma=amp,winding=strain,normalized_charge_modular_correlation=float(measured/zero)))
    assert max(abs(v["normalized_charge_modular_correlation"]-data[1]["normalized_charge_modular_correlation"])
               for v in data[1:]) < 1e-12
    assert abs(data[0]["normalized_charge_modular_correlation"]-data[1]["normalized_charge_modular_correlation"])>1e-4
    return dict(two_spinor_components=[i,j],exact_connected_density_correlation=original,
                gaussian_guess_from_physical_covariance=float(wick),modular_comparisons=data)


def main():
    var_q,var_link=gaussian_moments(72)
    low=gaussian_moments(46)
    assert max(abs(var_q-low[0]),abs(var_link-low[1]))<2e-6
    z=float(np.exp(-GAMMA**2*var_q))
    a=np.diag(np.sqrt(np.arange(1,33)),1)
    bare=abs(expm(1j*GAMMA*np.sqrt(var_q)*(a+a.T))[0,0])**2
    assert abs(bare-z)<2e-14
    with threadpool_limits(limits=1):
        clocks=[ramsey(kind,k) for kind in ("neutral_pair","diagnostic_mass")
                for k in (.16,.08,.04,.02)]
        pulse=[dict(momentum=k,speed=massless_pulse(k)) for k in (.16,.08,.04,.02)]
        sites,correl=modular_spectrum()
        rows=[rod_data(s,var_link) for s in STRAINS]
        verify_spectral_prices(rows)
        sigma=.18
        actual=correl(sigma,1e-13)
        bare_modular=two_station_matter(var_link,STRAINS,sigma)
        grid_shift=abs(correl(sigma,1e-11)-actual)
        for row in rows:
            j=row["relative_gain"]
            row["charge_pole_momentum_shift"]=GAMMA*row["winding"]
            row["clock_ratio_from_projected_rod_at_v_0p6"]=float(np.sqrt(1-(.6/j)**2))
            row["joint_charge_modular_correlation"]=actual
            row["flat_calibrated_clock_rescaling_trial"]=correl(sigma/j,1e-13)
    assert abs(pulse[-1]["speed"]-1)<3e-4
    assert abs(clocks[3]["measured_ratio"]-.8)<3e-4
    assert grid_shift<2e-5 and abs(rows[-1]["flat_calibrated_clock_rescaling_trial"]-actual)>.0001
    result=dict(M=MASS,kappa=SPRING,gamma=GAMMA,onsite_variance=var_q,link_variance=var_link,
                bare_single_fermion_pole_weight=z,scalar_speed=2*np.sqrt(SPRING/MASS),
                massless_density_threshold_speed=1.,wave_packets=pulse,clocks=clocks,
                material_ball_sites=sites,modular_parameter=sigma,clip_control=grid_shift,
                strains=rows,two_station_physical_matter=bare_modular)
    (ROOT/"results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print("variances, bare pole",var_q,var_link,z)
    print("infrared clocks and pulse",clocks[3],clocks[-1],pulse[-1])
    print("modular ball",sites,"cutoff change",grid_shift)
    for r in rows:
        print(r)


if __name__=="__main__":
    main()
