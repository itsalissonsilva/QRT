"""Autonomous volume-preserving readout event in the original advancing-rotor law."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.special import entr
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent
R = 1.
B = .1
PHI = np.pi/4
SPACING = .08
GAP = .05


def rotor(inertia, mixing):
    half = int(np.ceil(7*np.sqrt(inertia)))
    k = inertia + np.arange(-half,half+1)
    f = np.exp(-(k-inertia)**2/(4*inertia))
    f /= np.linalg.norm(f)
    wave = f*np.exp(-1j*k*PHI)
    pair = (1-mixing)*np.outer(wave,wave.conj())+mixing*np.diag(f*f)
    cos = (np.eye(len(k),k=1)+np.eye(len(k),k=-1))/2
    kinetic = k*k/(2*inertia)
    def evolve(v):
        return -1j*((kinetic[:,None]-kinetic)*pair + v*(cos@pair-pair@cos))
    # Arbitrary nonzero mean interaction tests the same first-order formulas
    # valid for each actual edge expectation <h_e> times its amplitude.
    change = evolve(.273)
    trace = lambda matrix: float(np.trace(matrix).real)
    moments = [trace(pair@cos),trace(pair@cos@cos),trace(change@cos),trace(change@cos@cos)]
    weights = np.abs(f)**2
    eig = np.linalg.eigvalsh(pair)
    half_entropy = entr(weights).sum()
    pair_entropy = entr(np.maximum(eig,0.)).sum()
    diagonal_rate = np.diag(change).real
    half_slope = -diagonal_rate@np.log(weights)
    np.testing.assert_allclose(half_slope,0,atol=4e-13)
    np.testing.assert_allclose(diagonal_rate,-diagonal_rate[::-1],atol=5e-14)
    assert np.linalg.norm(diagonal_rate) > 1e-6
    # For a complete pair the tangent is a commutator with its own state.
    return moments, dict(inertia=inertia,mixing=mixing,momentum_window=half,
                         pair_dimension=len(k),single_end_entropy=half_entropy,pair_entropy=pair_entropy,
                         half_pair_mutual_information=half_entropy-pair_entropy/2,
                         test_single_end_entropy_slope=half_slope,
                         test_probability_current_norm=np.linalg.norm(diagonal_rate))


def run_case(inertia,mixing):
    (mu,nu,dmu,dnu),row = rotor(inertia,mixing)
    x,w=leggauss(96)
    # Cartesian x integrals over the material sphere and its surface.
    dv=np.pi*(1-x*x)*w
    ds=2*np.pi*w
    def amplitude(j):
        return (j*j-1)/(mu+np.sqrt(mu*mu+nu*(j*j-1)))
    def rate(j):
        v=amplitude(j)
        return (v*dmu+.5*v*v*dnu)/j
    def volume_rate(bias):
        j=1+B*(bias+x)
        return -3*np.sum(dv*rate(j)/j**4)
    bias=brentq(volume_rate,-.4,.4,xtol=1e-14)
    offset=1+B*bias
    j=offset+B*x
    a_rate=-2*np.sum(ds*rate(j)/j**3)
    # Independent curvature variation, R3=4 J J_xx - 6 J_x^2.
    # Complex-step for j'; centered difference on the first derivative for j''.
    def angular_rate(s):
        return rate(offset+B*s)
    def dx(s):
        return angular_rate(s+1e-15j).imag/1e-15
    d2x=(dx(x+1e-4)-dx(x-1e-4))/(2e-4)
    scalar_rate=4*j*d2x-12*B*dx(x)
    lapse_integral=-.5*np.sum(w*np.pi*(1-x*x)**2/(4*j**4)*scalar_rate)
    np.testing.assert_allclose(a_rate,lapse_integral,rtol=3e-9)
    assert np.max(abs(amplitude(j))) < .25 and abs(volume_rate(bias))<3e-14
    d=np.sqrt(3)*SPACING
    # Flat inner-ball/exterior spanning pairs, averaged over lattice registration.
    def flat_count(radius):
        return 2*np.pi*(d-GAP)**2*(12*radius**2-d*(d+2*GAP))/(12*d*SPACING**3)
    eta_per_pair=(flat_count(1.25)-flat_count(1))/(4*np.pi*(1.25**2-1))
    eta=eta_per_pair*row["half_pair_mutual_information"]
    # Select one translated BCC specimen and verify genuine positive clearance
    # to all three geodesic surfaces at the readout event.
    span=np.arange(-18,19)
    coords=np.array(np.meshgrid(span,span,span,indexing="ij")).reshape(3,-1).T
    coords=coords[(coords[:,0]%2==coords[:,1]%2)&(coords[:,1]%2==coords[:,2]%2)]
    coords=SPACING*(coords+np.array([.314,.237,.437]))
    center=-B/(offset+np.sqrt(offset**2-B**2))
    ell=np.arctanh(B/offset)/B
    jcenter=offset+B*center
    def boundary(s):
        l=ell+s
        return center+jcenter*(2*np.sinh(B*l/2)**2)/B,jcenter*np.sinh(B*l)/B
    def signs(s,coords):
        c,r=boundary(s)
        return np.linalg.norm(coords-[c,0.,0.],axis=1)-r
    clearances=[float(np.min(abs(signs(s,coords)))) for s in [-GAP/2,0.,GAP/2]]
    assert min(clearances)>1e-8
    inner=coords[signs(-GAP/2,coords)<0]
    offsets=np.array(np.meshgrid(*[[-1,1]]*3)).reshape(3,-1).T
    bridges=sum(np.count_nonzero(signs(GAP/2,inner+SPACING*step)>0) for step in offsets)
    row.update(bias=bias,proper_volume=np.sum(dv/j**3),volume_rate=volume_rate(bias),
               proper_area=np.sum(ds/j**2),area_rate=a_rate,area_rate_from_lapse=lapse_integral,
               central_scalar_rate=float(4*offset*(dx(1e-4)-dx(-1e-4))/(2e-4)-12*B*dx(0.)),
               curved_reference_sectional_curvature=-B*B,eta_per_pair=eta_per_pair,eta=eta,
               registered_bridge_count=int(bridges),clearances=clearances,
               fixed_event_J=0.,fixed_event_half_L=0.,fixed_event_E_rate=0.,
               fixed_event_R=-eta*a_rate,fixed_event_defect=eta*a_rate,
               largest_mean_vs_rms_gain_difference=np.max(abs(1+mu*amplitude(j)-j)))
    return row


if __name__=="__main__":
    with threadpool_limits(limits=1):
        samples=[run_case(i,1/i) for i in [16,64,256,1024]]
    for sample in samples:
        print(sample["inertia"],sample["bias"],sample["area_rate"],sample["eta"],
              sample["fixed_event_defect"])
    (ROOT/"results.json").write_text(json.dumps(dict(radius=R,b=B,phase=PHI,spacing=SPACING,
                 gap=GAP,cases=samples),indent=2,allow_nan=False)+"\n",encoding="utf-8")
