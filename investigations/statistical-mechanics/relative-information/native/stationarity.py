"""Native Wilson thermal tangent and curved-shell test of S(M_D) + E."""
import json
import sys
from itertools import product
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, eigvalsh
from scipy.optimize import brentq
from scipy.special import expit, spherical_jn, xlogy
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
SHELLS = HERE.parents[1] / "../emergent-geometry/collective-geometry" / "dirac_shell"
sys.path.insert(0, str(SHELLS))
from radial import plane, sample
from standing import ALPHA, BETA, GAMMA, SPIN_WEIGHT
from waveband_shells import mean_interface_shift


def entropy(values):
    if np.min(values) <= 0 or np.max(values) >= 1:
        raise ValueError("Covariance needs a faithful reference on the active sector")
    return float(-np.sum(xlogy(values, values) + xlogy(1-values, 1-values)))


def coefficients(period, inverse_temperature):
    # Full cube, four identical reciprocal representatives per BCC mode.
    k = (np.arange(period) + .5) * (2*np.pi / period)
    sx,sy,sz = np.meshgrid(*([np.sin(k)]*3), indexing="ij")
    cx,cy,cz = np.meshgrid(*([np.cos(k)]*3), indexing="ij")
    h = np.stack((-sx*cy*cz, -sy*cz*cx, -sz*cx*cy, .5*(1-cx*cy*cz)), axis=-1)
    energy = np.linalg.norm(h, axis=-1)
    factor = np.cos(4*k)[:,None,None]
    base = -.5*np.tanh(inverse_temperature*energy/2)/energy
    return (np.fft.ifftn(h*base[...,None], axes=(0,1,2)),
            np.fft.ifftn(h*factor[...,None], axes=(0,1,2)), energy, factor)


def restrict(field, coords, reference):
    period = len(field)
    differences = coords[:,None,:]-coords[None,:,:]
    blocks = field[tuple(np.moveaxis(differences % period,-1,0))]
    phase = np.exp(1j*np.pi*differences.sum(axis=-1)/period)
    projected = np.einsum("ij,ija,ast->isjt",phase,blocks,[*ALPHA,BETA])
    matrix = projected.reshape(4*len(coords), -1)
    if reference:
        matrix += np.eye(len(matrix))/2
    np.testing.assert_allclose(matrix, matrix.conj().T, atol=1e-14)
    return matrix


def derivative(C, dC):
    e, u = eigh(C, check_finite=False)
    values = np.einsum("ij,ij->j", u.conj(), dC @ u).real
    return float(np.dot(np.log1p(-e)-np.log(e), values))


def gain(C,z):
    weight = (1-SPIN_WEIGHT)/8
    T = np.trace(C).real
    V = np.einsum("ij,ji->",C,C).real
    return np.sqrt((1+GAMMA*weight*z*T)**2 +
                   GAMMA**2*(weight**2*(T-z*z*V)+SPIN_WEIGHT**2/2))


def regions():
    radius, gap = 2.6, 1.
    coords = np.array([r for r in product(range(-5,6),repeat=3) if r[0]%2==r[1]%2==r[2]%2])
    radii = np.linalg.norm(coords, axis=1)
    inball = (radii < radius).sum()
    left = coords[(radius-1.5*gap < radii) & (radii < radius-.5*gap)]
    right = coords[(radius+.5*gap < radii) & (radii < radius+1.5*gap)]
    return radius,gap,inball,left,right


def high_temperature():
    # Integer matrices for 16h and 32T. All integer multiplications and sums
    # below lie well inside the exact range of complex128 Gaussian integers.
    zero = np.zeros((4,4),complex)
    hop = {(0,0,0): 8*BETA}
    for d in product((-1,1), repeat=3):
        hop[d] = -2j*sum(s*g for s,g in zip(d,ALPHA))-BETA
    cube = {}
    for a,b,c in product(hop, repeat=3):
        r = tuple(x+y+z for x,y,z in zip(a,b,c))
        cube[r] = cube.get(r,zero)+hop[a] @ hop[b] @ hop[c]
    _,_,_,left,right = regions()
    weights = []
    for coords in (left,right,np.vstack((left,right))):
        def block(kernel):
            rows = [np.hstack([kernel(tuple(x-y)) for y in coords]) for x in coords]
            return np.vstack(rows)
        h = block(lambda r:hop.get(r,zero))
        h3 = block(lambda r:cube.get(r,zero))
        t = block(lambda r:hop.get((r[0]+4,*r[1:]),zero)+hop.get((r[0]-4,*r[1:]),zero))
        numerator = np.einsum("ij,ji->",h@h@h-h3,t)
        assert numerator.imag==0 and numerator.real==round(numerator.real)
        weights.append(int(numerator.real))
    fraction = Fraction(weights[0]+weights[1]-weights[2],24*16**3*32)
    assert fraction != 0
    checks=[]
    coords=np.vstack((left,right))
    split=4*len(left)
    for beta in (.2,.1,.05):
        base,delta,_,_=coefficients(16,beta)
        C,T=restrict(base,coords,True),restrict(delta,coords,False)
        terms=[derivative(C[cut],T[cut]) for cut in
               (np.s_[:split,:split],np.s_[split:,split:],np.s_[:,:])]
        checks.append(dict(beta=beta,numeric_slope_over_beta_cubed=
                           .5*(terms[0]+terms[1]-terms[2])/beta**3))
    np.testing.assert_allclose(checks[-1]["numeric_slope_over_beta_cubed"],float(fraction),rtol=.001)
    return dict(scaled_inner_outer_union_weights=weights,coefficient_numerator=fraction.numerator,
                coefficient_denominator=fraction.denominator,coefficient=float(fraction),
                direct_high_temperature_checks=checks)


def native(period, beta):
    base, tangent, energy, factor = coefficients(period,beta)
    radius,gap,inball,left,right = regions()
    sites = np.vstack((left,right))
    C, dC = restrict(base,sites,True), restrict(tangent,sites,False)
    n = 4*len(left)
    cuts = (np.s_[:n,:n], np.s_[n:,n:], np.s_[:,:])
    slopes = [derivative(C[cut],dC[cut]) for cut in cuts]
    half_slope = .5*(slopes[0]+slopes[1]-slopes[2])

    def E(t):
        corr = C+t*dC
        ent = [entropy(eigvalsh(corr[cut],check_finite=False)) for cut in cuts]
        return .5*(ent[0]+ent[1]-ent[2])

    plus = expit(-beta*energy)
    occupation_slope = factor*energy
    steps = []
    for t in (.004,.002):
        # The opposite Wilson branch has occupation 1-p and derivative -dp.
        # Two spins and two conjugate branches contribute equally to entropy.
        for sign in (-1,1):
            p = plus+sign*t*occupation_slope
            assert np.all((p>0)&(p<1))
        minus, center, upper = E(-t), E(0), E(t)
        slope = (upper-minus)/(2*t)
        np.testing.assert_allclose(slope,half_slope,rtol=.002)
        steps.append(dict(step=t,E_minus=minus,E_zero=center,E_plus=upper,
                          central_slope=slope,global_entropy_loss_per_site_plus=
                          4*(entropy(plus)-entropy(plus+t*occupation_slope))/plus.size))

    charge_current_slope = 0.  # tr Gamma_a = 0 for every band momentum.
    energy_slope = 4*np.mean(factor*energy**2)
    conserved_charge_slope = 4*np.mean((factor*energy)**2)
    np.testing.assert_allclose(energy_slope,0,atol=3e-15)
    directions = [[1,y,z] for y,z in product((1,-1),repeat=2)]
    edges = [np.array([[0,0,0],d]) for d in directions]
    bare = [restrict(base,e,True) for e in edges]
    variations = [restrict(tangent,e,False) for e in edges]
    z = brentq(lambda z:gain(bare[0],z)-1,-1.,1.)
    measured_gains = [[float(gain(c+t*v,z)) for c,v in zip(bare,variations)] for t in (-.004,0,.004)]
    np.testing.assert_allclose(measured_gains,1,atol=2e-14)
    return dict(period=period,beta=beta,radius=radius,gap=gap,
                central_stations=int(inball),shell_stations=[len(left),len(right)],
                matter_ball_entropy=inball*np.log(2),matter_entropy_slope=0,
                proper_volume=4*np.pi*radius**3/3,proper_volume_slope=0,area_slope=0,
                energy_slope_per_station=energy_slope,number_slope_per_station=charge_current_slope,
                selected_conserved_charge_slope_per_station=conserved_charge_slope,
                global_entropy_slope_per_station=beta*energy_slope,flavor_polarization=z,
                max_two_station_tangent=max(float(np.max(abs(v))) for v in variations),
                gains_by_angle_and_direction=measured_gains,
                dS_inner_outer_union=slopes,relational_functional_slope=half_slope,
                finite_differences=steps)


def curved():
    # Marker lengths in the radial shell solver are in units of reference R.
    band = json.loads((SHELLS/"waveband.json").read_text(encoding="utf-8"))
    q = np.asarray(band["momenta"])*band["radius"]
    amplitudes = np.asarray(band["amplitudes"])
    shift, boundary_mean = mean_interface_shift(band)
    W = 3*spherical_jn(1,q)/q
    spherical_j = lambda r: np.dot(amplitudes,spherical_jn(0,q*r)-W)
    rel_volume = -9*quad(lambda r:r*r*spherical_j(r),0,1)[0]  # zero mean central boundary velocity
    np.testing.assert_allclose(rel_volume,0,atol=2e-15)
    np.testing.assert_allclose(spherical_j(1),boundary_mean,rtol=2e-14)
    rows = []
    b = 4
    slopes = [(8,.0125),(12,.0125),(12,.00625)]
    calibrations = {n:plane(n) for n in sorted({n for n,_ in slopes})}
    for n,z in slopes:
        s = sample(b,n,z,calibrations[n],profile="waveband",interface_shift=shift)
        angle_scale = boundary_mean/.4
        obs = s["entropy_slope"] * angle_scale
        area_slope = s["area_slope"] * angle_scale
        eta_prediction = s["flat_eta"] * area_slope
        # Direct flat lapse curvature integral in material-radius units.
        geometry = 8*np.pi*quad(lambda r:r*r*(1-r*r)/2*
                                np.dot(q*q*amplitudes,spherical_jn(0,q*r)),0,1)[0]
        np.testing.assert_allclose(geometry,area_slope,rtol=1e-11)
        rows.append(dict(cells_per_gap=n,step=z,R_over_gap=b,scaled_planar_eta=calibrations[n],
                         measured_E_slope_per_angle=obs,eta_area_slope_per_angle=eta_prediction,
                         residual_slope=obs-eta_prediction,conditional_matter_slope=0.,
                         ratio=obs/eta_prediction,dimless_area_slope=area_slope,
                         dimless_area_from_lapse=geometry,relative_proper_volume_slope=rel_volume))
    return rows


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        data = dict(native=[native(L,b) for L,b in ((16,2.),(24,2.),(24,3.))],
                    exact_high_temperature=high_temperature(),curved=curved())
    (HERE/"results.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for row in data["native"]:
        print("BCC",row["period"],row["beta"],row["relational_functional_slope"])
    for row in data["curved"]:
        print("Curved",row)
