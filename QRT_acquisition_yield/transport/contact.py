"""Exchange capacity, available sector yield and IR propagation from unchanged contact couplings."""
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
from scipy.special import gammaln
from scipy.stats import binom


HERE = Path(__file__).resolve().parent
EYE = np.eye(3)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
GAMMA = np.array([np.kron(PAULI[0], mat) for mat in PAULI])
LINK = np.array([(1,1,0), (1,-1,0), (1,0,1), (1,0,-1), (0,1,1), (0,1,-1)])/np.sqrt(2)
P, BASE, EXTRA = .30, .20, 1.
G = BASE+EXTRA*P


def entropy(x):
    return -x*np.log(x)-(1-x)*np.log1p(-x)


def pair_capacity():
    result = minimize_scalar(lambda x: -2*np.sqrt(x*(1-x))*np.log(x/(1-x)),
                             bounds=(.50,1.-1e-9),method="bounded",options={"xatol":1e-14})
    x = result.x
    alpha = -result.fun
    # Direct two-end Schrödinger operation and independently measured Schmidt entropy.
    initial = np.array([np.sqrt(x),-1j*np.sqrt(1-x)])
    coupling = np.array([[0.,G],[G,0.]])
    def amount(t):
        state = expm(-1j*t*coupling)@initial
        return entropy(abs(state[0])**2)
    dt = 1e-5
    actual = (amount(dt)-amount(-dt))/(2*dt)
    assert abs(actual-G*alpha)<1e-8
    return dict(optimal_population=x, capacity_nats_per_coupling=alpha,
                capacity_bits_per_coupling=alpha/np.log(2), gate_slope=actual)


def available(k):
    n = np.arange(k+1)
    log_size = gammaln(k+1)-gammaln(n+1)-gammaln(k-n+1)
    weight = binom.pmf(n,k,P)
    score = (n-k*P)/(P*(1-P))
    gains = BASE+EXTRA*n/k
    avail = weight@log_size/k
    derivative = (score*weight)@log_size/k
    price = weight@(1/gains)
    dprice = (score*weight)@(1/gains)
    return dict(contacts=k,yield_nats_per_contact=float(avail),yield_slope=float(derivative),
                mean_conditional_inverse_gain=float(price),inverse_gain_slope=float(dprice),
                slope_over_relative_shortening=float(-derivative*price/dprice))


def priced_gram(g):
    stations = np.vstack([np.zeros(3), LINK[[0,2,4]]])
    squared = np.zeros((4,4))
    for i,j in combinations(range(4),2):
        pair = np.argmax(abs(LINK@(stations[j]-stations[i])))
        squared[i,j] = squared[j,i] = (G/g[pair])**2
    gram = (squared[0,1:,None]+squared[0,None,1:]-squared[1:,1:])/2
    basis_inverse = np.linalg.inv(stations[1:])
    return basis_inverse@gram@basis_inverse.T


def band_energy(k,g,mass=0.):
    h = np.zeros((4,4),complex)
    for b,j in zip(LINK,g):
        h += 2*j*np.sin(k@b)*np.tensordot(b,GAMMA,axes=1)
    h += mass*np.kron(PAULI[2],np.eye(2))
    return np.linalg.eigvalsh(h)[-1]


def band_square(k,g):
    return band_energy(k,g)**2


def pole_gram(g,k):
    inverse = np.diag([band_square(k*e,g)/k**2 for e in EYE])
    for i,j in combinations(range(3),2):
        inverse[i,j] = inverse[j,i] = (band_square(k*(EYE[i]+EYE[j]),g)/k**2
                                       -inverse[i,i]-inverse[j,j])/2
    return (4*G)**2*np.linalg.inv(inverse)


def coords(h):
    return np.r_[np.diag(h),np.sqrt(2)*h[[0,0,1],[1,2,2]]]


def tensor_tests():
    eps = 2e-5
    pure = np.array([0.,0.,1.,-1.,0.,0.])
    records=[]
    for wave in (.03,.01,.003,.001):
        h_price, h_pole = [],[]
        for source in [*np.eye(6),pure,np.ones(6)]:
            jp,jm = G*(1+eps*source),G*(1-eps*source)
            h_price.append((priced_gram(jp)-priced_gram(jm))/(2*eps))
            h_pole.append((pole_gram(jp,wave)-pole_gram(jm,wave))/(2*eps))
        price_basis = np.array([coords(h) for h in h_price[:6]]).T
        pole_basis = np.array([coords(h) for h in h_pole[:6]]).T
        transfer = pole_basis@np.linalg.inv(price_basis)
        eig = np.sort(np.linalg.eigvals(transfer).real)
        pure_tilts=[]
        for tilt in (LINK[2],LINK[3],EYE[1]):
            pure_tilts.append(dict(normal=tilt.tolist(),
                                   price_area_slope=float((np.trace(h_price[6])-tilt@h_price[6]@tilt)/2),
                                   pole_area_slope=float((np.trace(h_pole[6])-tilt@h_pole[6]@tilt)/2)))
        records.append(dict(wave_number=wave,transfer_eigenvalues=eig.tolist(),
                            price_rank=int(np.linalg.matrix_rank(price_basis)),
                            pole_rank=int(np.linalg.matrix_rank(pole_basis)),
                            relative_price_inputs=np.eye(6).tolist(),
                            price_strains=[h.tolist() for h in h_price[:6]],
                            pole_strains=[h.tolist() for h in h_pole[:6]],
                            pure_shear_tilts=pure_tilts))
    assert max(abs(eig-[.25,.25,.5,.5,.5,1.]))<2e-6
    return records


def chain():
    # Measure independent Fourier phases of physical single-particle propagation.
    t=.7
    rows=[]
    for p in (.2,.3,.5):
        g=BASE+EXTRA*p
        for count in (64,256,1024):
            k=2*np.pi*np.arange(count)/count
            kernel=np.fft.ifft(np.exp(-2j*g*t*np.cos(k)))
            phase=np.angle(np.fft.fft(kernel))
            q=2*np.pi/count
            i=count//4
            speed=(phase[i+1]-phase[i-1])/(2*t*q)
            rows.append(dict(fraction=p,size=count,phase_velocity=float(speed),
                             expected_velocity=2*g,normalized_price_velocity=float(speed/g)))
    assert abs(rows[-1]["normalized_price_velocity"]-2)<2e-5
    return rows


def clock():
    # Distinct on-site gaps, measured rest phases, same oblique source-released dispersion.
    source=np.array([0.,0.,1.,-1.,0.,0.])
    gain=G*(1+.15*source)
    cone=pole_gram(gain,1e-5)/(4*G)**2
    rods=priced_gram(gain)/(4*G)**2
    records=[]
    for mass in (.03,.06):
        for sign in (-1,1):
            k=mass*np.array([.3,0.,sign*.3])
            step=1e-6
            velocity=np.array([(band_energy(k+step*e,gain,mass)-band_energy(k-step*e,gain,mass))/(2*step)
                               for e in EYE])
            rest=band_energy(np.zeros(3),gain,mass)
            rate=(band_energy(k,gain,mass)-k@velocity)/rest
            from_cone=float(np.sqrt(1-velocity@cone@velocity))
            from_price=float(np.sqrt(1-velocity@rods@velocity))
            assert abs(rate-from_cone)<.0003 and abs(rate-from_price)>.01
            records.append(dict(rest_frequency=mass,tilt_sign=sign,velocity=velocity.tolist(),
                                phase_rate_ratio=rate,from_pole_metric=from_cone,from_price_metric=from_price))
    return records


if __name__=="__main__":
    data=dict(parameters=dict(p=P,baseline=BASE,extra=EXTRA),capacity=pair_capacity(),
              exact_slope_ratio=G/EXTRA*np.log((1-P)/P),
              finite_banks=[available(k) for k in (16,64,256,1024,4096)],
              chain=chain(),tensor=tensor_tests(),moving_clocks=clock())
    (HERE/"contact.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(data["capacity"],data["exact_slope_ratio"],data["finite_banks"][-1])
    print(data["chain"][-1],data["tensor"][-1]["transfer_eigenvalues"],
          data["tensor"][-1]["pure_shear_tilts"])
    print(data["moving_clocks"])
