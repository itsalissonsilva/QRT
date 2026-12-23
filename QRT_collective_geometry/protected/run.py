"""Planar information bounds for a half-filled Wilson sea coupled to BCC displacements."""
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import cholesky, eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[1]
sys.path.insert(0, str(WORKSPACE / "QRT_operational_relationship_density" / "bands" / "vacuum"))
from slabs import density as wilson_scaled_half_mi

MASS = 1.0
SPRING = 0.25
GAMMA = 0.5


def quadrature(order, low, high):
    nodes, weights = leggauss(order)
    return (low+high+(high-low)*nodes)/2, weights*(high-low)/2


def gaussian_entropy(x, p):
    lower = cholesky(x,lower=True,check_finite=False)
    nu = np.sqrt(eigvalsh(lower.T @ p @ lower,check_finite=False))
    assert nu.min() > .5-1e-11
    occupation = np.maximum(nu-.5, 0.)
    entropy = np.sum((1+occupation)*np.log1p(occupation)-xlogy(occupation,occupation))
    return entropy, float(np.log(lower.diagonal()).sum())


def node(qy,qz,width,period):
    gap=width
    length=period*gap
    kx=2*np.pi*(np.arange(length)+.5)/length
    omega=np.sqrt(8*SPRING/MASS*(1-np.cos(kx)*np.cos(qy)*np.cos(qz)))
    indices=np.r_[np.arange(width),np.arange(width)+width+gap]
    d=indices[:,None]-indices[None,:]
    def restrict(symbol):
        array=(np.fft.ifft(symbol)[d%length]*np.exp(1j*np.pi*d/length)).real
        return (array+array.T)/2
    x=restrict(.5/(MASS*omega))
    p=restrict(.5*MASS*omega)
    sb,lgb=gaussian_entropy(x,p)
    sa,lga=gaussian_entropy(x[:width,:width],p[:width,:width])
    halfq=sa-.5*sb
    halfpos=lga-.5*lgb
    # A smooth momentum quadrature in each of the two slabs.
    f=np.sin(np.pi*(np.arange(width)+.5)/width)**2
    corr=abs(f@p[:width,width:]@f)/(f@p[:width,:width]@f)
    witness=(2./15)*corr**2.5
    assert halfq+5e-11>=halfpos+witness and halfpos>=-5e-11
    return np.array([halfq,halfpos,witness])


def integrate(width,period=96,orders=(5,23,12)):
    total=np.zeros(3)
    phis,wphi=quadrature(orders[0],0,np.pi/4)
    for phi,wp in zip(phis,wphi):
        top=width*np.pi/(2*np.cos(phi))
        division=min(7,top)
        intervals=[(0.,division,orders[1])]
        if division<top:
            intervals.append((division,top,orders[2]))
        for start,stop,order in intervals:
            points,weights=quadrature(order,start,stop)
            for v,w in zip(points,weights):
                r=v/width
                total+=wp*w*v*node(r*np.cos(phi),r*np.sin(phi),width,period)
    return total*(8/(2*np.pi)**2)


def gain_moments(order, distances):
    xs,wx=quadrature(order,0,np.pi)
    ts,wt=quadrature(order,0,np.pi/2)
    product=np.cos(xs)[:,None,None]*np.cos(ts)[None,:,None]*np.cos(ts)[None,None,:]
    omega=np.sqrt(8*SPRING/MASS*(1-product))
    measure=wx[:,None,None]*wt[None,:,None]*wt[None,None,:]/(np.pi*(np.pi/2)**2)
    x=measure/(2*MASS*omega)
    # Reflection average on the BCC BZ. The separation is along x.
    edge=2*(1-product)*x
    var=float(edge.sum())
    covariance=[float(np.sum(edge*np.cos(r*xs)[:,None,None])) for r in distances]
    return float(x.sum()),var,covariance


def link_readout(strain, variance, cross):
    k=2*GAMMA
    visibility=np.exp(-.5*k*k*variance)
    mean=(1+visibility*np.cos(k*strain))/2
    # Half-angle identity avoids cancellation on remote edges.
    z=k*k*cross
    cov=.25*visibility**2*(np.cos(k*strain)**2*2*np.sinh(z/2)**2+
                           np.sin(k*strain)**2*np.sinh(z))
    return dict(strain=strain, squared_gain=float(mean), rms_gain=float(np.sqrt(mean)),
                equal_orientation_intensity_covariance=float(cov))


def conditional_channel_check():
    # A finite density-matrix check of the subtraction inequality, with two
    # fermionic sites sharing one mobile particle and a two-level controller on each.
    from scipy.linalg import expm
    def reduction(rho,keep):
        state=rho.reshape([2]*8)
        n=4
        for axis in sorted(set(range(4))-set(keep),reverse=True):
            state=np.trace(state,axis1=axis,axis2=axis+n)
            n-=1
        return state.reshape(2**len(keep),-1)
    def entropy(rho):
        weight=np.maximum(0,np.linalg.eigvalsh(rho))
        return float(-xlogy(weight,weight).sum())
    def mi(rho,a,b):
        return entropy(reduction(rho,a))+entropy(reduction(rho,b))-entropy(reduction(rho,sorted(a+b)))
    q=np.array([.7,.1,-.35,.85]); q/=np.linalg.norm(q)
    matter=np.array([0.,1.,1j,0.])/np.sqrt(2)
    psi=np.kron(q,matter).reshape(2,2,2,2).transpose(0,2,1,3).ravel()
    initial=np.outer(psi,psi.conj())
    generator=np.diag([0.,-1.,0.,1.])
    u=expm(1j*.64*generator)
    U=np.kron(u,u)
    dressed=U@initial@U.conj().T
    exact=.5*(mi(dressed,[0,1],[2,3])-mi(dressed,[1],[3]))
    dephased=np.diag(abs(q)**2)
    read_q=.5*(entropy(np.diag(dephased).reshape(2,2).sum(axis=0)*np.eye(2))+
               entropy(np.diag(dephased).reshape(2,2).sum(axis=1)*np.eye(2))-entropy(dephased))
    iq=.5*mi(initial,[0],[2])
    up=iq+.5*mi(initial,[1],[3])
    assert iq-read_q<=exact+1e-12 and exact<=up+1e-12
    return dict(lower=iq-read_q, exact=exact, upper=up)


def main():
    with threadpool_limits(limits=1):
        widths=(4,8,10,12,16,20,24,32,48)
        rows=[]
        for width in widths:
            quantum,pos,witness=integrate(width)
            wilson=wilson_scaled_half_mi(width)
            rows.append(dict(gap=width,scaled_scalar_half_MI=quantum,
                             scaled_classical_position_half_MI=pos,
                             scaled_momentum_witness=witness,scaled_one_Wilson_half_MI=wilson,
                             scaled_ground_lower=quantum-pos,scaled_ground_upper=quantum+2*wilson))
            print(width,quantum-pos,quantum+2*wilson,flush=True)
        check=integrate(16,period=192,orders=(8,35,22))
        distances=[2,4,8,16,32]
        q0,var,cross=gain_moments(136,distances)
        q2,var2,cross2=gain_moments(172,distances)
        assert abs(q0-q2)<2e-7 and abs(var-var2)<1e-10
        assert max(abs(np.asarray(cross2)-cross))<1e-11
        table=[dict(spacing_x=r, bond_difference_covariance=c, readings=
                    [link_readout(s,var,c) for s in (0.,np.pi/4,np.pi/2)])
               for r,c in zip(distances,cross)]
        # An exactly subtractable stationary comparison for the same H: acoustic
        # vacuum times tracial, mean-half-filled matter before the dressing.
        # Its physical matter marginal remains tracial after the on-site phases.
        indexed={r["gap"]:r for r in rows}
        mixed_scan=[]
        ref=link_readout(np.pi/(4*GAMMA),var,0.)["rms_gain"]
        visibility=np.exp(-2*GAMMA**2*var)
        for eps in (10,20):
            for j in (.8,1.,1.2):
                s=np.arccos((2*(j*ref)**2-1)/visibility)/(2*GAMMA)
                read=link_readout(s,var,0.)["rms_gain"]/ref
                u=int(round(read*eps))
                assert np.isclose(read*eps,u)
                low=indexed[u]["scaled_ground_lower"]/eps**2
                high=indexed[u]["scaled_ground_upper"]/eps**2
                mixed_scan.append(dict(proper_gap=eps,normalized_rod=read,strain=s,
                    true_ground_proper_bounds=[low,high],
                    mixed_state_proper_density=indexed[u]["scaled_scalar_half_MI"]/eps**2,
                    mixed_state_over_flat=indexed[u]["scaled_scalar_half_MI"]/indexed[eps]["scaled_scalar_half_MI"]))
        data=dict(model=dict(spring=SPRING, mass=MASS, gamma=GAMMA, two_Wilson_flavors=True,
                             c_acoustic=float(2*np.sqrt(SPRING/MASS))),slabs=rows,
                  refined_16=dict(period=192, orders=[8,35,22],quantum=float(check[0]),
                                  position=float(check[1]),momentum_witness=float(check[2])),
                  variance_q=q0,variance_delta_q=var,readouts=table,
                  exact_stationary_mixed_scan=mixed_scan,channel_test=conditional_channel_check())
    (HERE/'results.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
