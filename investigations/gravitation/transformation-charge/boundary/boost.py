"""Independent native boost pulses, vacuum seam response and angular statistics."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.special import expit, xlogy
from threadpoolctl import threadpool_limits


def ring(n, r, hopping):
    # Bond j is centered at j. Sites are centered at 1/2,...,N-1/2.
    sites = np.arange(n) + .5
    bonds = np.arange(n)
    wave = 2*np.pi*(np.arange(n) + .5)/n
    modes = np.exp(1j*sites[:, None]*wave)/np.sqrt(n)
    energy = -2*hopping*np.cos(wave)
    v = 2*hopping
    def jacobi(f):
        h = np.zeros((n,n))
        h[bonds-1,bonds] = -hopping*f
        h[-1,0] *= -1                  # antiperiodic at the marked seam
        return h+h.T
    weight = n/np.pi*np.sin(np.pi*bonds/n)*np.sin(np.pi*(r-bonds)/n)/np.sin(np.pi*r/n)
    right = jacobi(np.where((0 < bonds) & (bonds < r), weight/v, 0))
    left = jacobi(np.where(bonds > r, -weight/v, 0))
    h = jacobi(np.ones(n))
    occ = energy < 0
    plus, minus = modes[:,~occ], modes[:,occ]
    cov = np.real_if_close(minus @ minus.conj().T).real
    return h, right, left, cov, plus, minus, energy[~occ], energy[occ], jacobi, weight


def entropy(eig):
    p = np.clip(eig, 0., 1.)
    return float(-np.sum(xlogy(p,p) + xlogy(1-p,1-p)))


def equilibrium(n, r, mode=2, hopping=.5, direct=False):
    h, right, left, cov, plus, minus, ep, em, jacobi, w = ring(n,r,hopping)
    f = np.cos(2*np.pi*mode*np.arange(n)/n)
    perturbation = jacobi(f)
    delta = plus @ (-(plus.conj().T@perturbation@minus)/(ep[:,None]-em)) @ minus.conj().T
    delta = (delta + delta.conj().T).real
    native = np.sum(right*delta)
    exterior = -np.sum(left*delta)
    cross = plus.conj().T@(right-left)@minus
    p, u = eigh(cov[:r,:r])
    tangent = np.diag(u.T@delta[:r,:r]@u)
    def modular(tol):
        prob = np.clip(p,tol,1-tol)
        return float(tangent @ (np.log1p(-prob)-np.log(prob)))
    reading = modular(1e-12)
    b, ub=eigh(left[r:,r:])
    cl=np.diag(ub.T@cov[r:,r:]@ub)
    dl=np.diag(ub.T@delta[r:,r:]@ub)
    # Real-time characteristic function of exp(+i theta B_L), continued at
    # the unperturbed reference. The source acts on the state in both readings.
    def euclidean_slope(tau):
        pos=b>=0
        weight=np.empty_like(b)
        diff=np.expm1(-tau*b[pos])
        weight[pos]=diff/(1+cl[pos]*diff)
        diff=np.expm1(tau*b[~pos])
        weight[~pos]=-diff/(1+(1-cl[~pos])*diff)
        return float(dl@weight)
    replicas=[]
    for order in (2,3):
        swap=-order*np.sum(tangent*(p**(order-1)-(1-p)**(order-1))/(p**order+(1-p)**order))
        cyclic=-order*euclidean_slope(2*np.pi*(order-1))
        control=-order*euclidean_slope(np.pi*(order-1))
        replicas.append(dict(order=order, conditional_log_swap_slope=swap,
                             native_angular_prediction=cyclic, half_angle_control=control))
    # The pure ground state is the unique extension at exact original ground energy.
    record = dict(N=n, width=r, mode=mode, hopping=hopping,
                  physical_boost_off_band=np.linalg.norm(cross),
                  vacuum_purity=float(np.prod(p**2+(1-p)**2)),
                  flat_completion=-entropy(p), modular_slope=reading,
                  positive_bank_slope=native, oriented_exterior_slope=exterior,
                  physical_charge_sum=native+exterior,
                  ratio_modular_per_native=reading/native if abs(native)>1e-12 else None,
                  native_angular_entropy=entropy(expit(-2*np.pi*b)), replicas=replicas,
                  endpoint_log_cutoff_change=abs(modular(1e-10)-reading))
    if direct:
        def read(s):
            _, u = eigh(h+s*perturbation)
            ur = u[:r,:n//2]
            return entropy(np.linalg.eigvalsh(ur@ur.T))
        step = 1e-4
        record['entropy_finite_difference'] = (read(step)-read(-step))/(2*step)
        assert abs(reading-record['entropy_finite_difference']) < 2e-6
    assert np.linalg.norm(cross) < 1.e-9 and abs(native+exterior)<1e-10
    return record


def pulse(n):
    r=n//2
    h, right, left, cov, *_ = ring(n,r,.5)
    # The per-bank Jacobi pulse leaves vacuum marginals invariant, while the seam
    # compares their phase-coherent references. Use the full initial covariance.
    mag = -left[r:,r:]
    e,u=eigh_tridiagonal(np.diag(mag),np.diag(mag,1))
    theta=.38
    rot=(u*np.exp(-1j*theta*e)) @ u.T
    c=cov[r:, :r]
    unmarked=float(np.linalg.norm(rot@cov[r:,r:]@rot.conj().T-cov[r:,r:]))
    edge=c[-2,0]
    after=(rot@c)[-2,0]
    # Packet on the exterior bank is indexed by distance y from seam at 0.
    y=r-np.arange(r)-.5
    w=np.log(np.tan(np.pi*y/n))
    packet=np.exp(-.5*((w+.8)/.16)**2 + 1j*np.pi*y/2)
    packet/=np.linalg.norm(packet)
    moved=rot@packet
    angle=float((abs(moved)**2-abs(packet)**2) @ w)
    # Independent bulk elapsed-time velocity of that packet.
    distance=-np.arange(r,dtype=float)
    flight=1j*(h[r:,r:]*distance[None,:]-distance[:,None]*h[r:,r:])
    speed=float(np.real(packet.conj() @ flight @ packet))
    return dict(N=n, prescribed_rapidity=theta, measured_exterior_log_shift=angle,
                outward_packet_speed=speed, marginal_frobenius_change=unmarked,
                seam_before_real=float(np.real(edge)), seam_after_real=float(after.real),
                seam_after_imag=float(after.imag))


def clifford():
    x=np.array([[0.,1.],[1.,0.]])
    y=np.array([[0.,-1j],[1j,0.]])
    z=np.diag([1.,-1.])
    return np.array([np.kron(x,a) for a in (x,y,z)]+[np.kron(z,np.eye(2))])


def band_witness():
    # Compare the two sides of [B,P] on a concrete 3D Wilson band. A scalar
    # perturbation of the dispersion preserves the exact eigenvectors and vacuum.
    alpha=clifford()
    normal=np.array([1.,-2.,3.])/np.sqrt(14)
    momenta=np.linspace(-2.65,2.65,7)+.037
    def symbol(p,mass,r,tilt):
        vec=np.r_[np.sin(p),mass+r*np.sum(1-np.cos(p))]
        e=np.linalg.norm(vec)
        t=np.einsum('a,aij->ij',vec,alpha)
        scalar=tilt*r*np.sum(1-np.cos(p))
        return t+scalar*np.eye(4),.5*(np.eye(4)-t/e),scalar
    rows=[]
    for mass,r,tilt in ((0.,.5,0.),(.16,.5,0.),(0.,.25,0.),(0.,.5,.35)):
        max_res=norm2=square=0.
        step=2e-5
        for p in np.array(np.meshgrid(*([momenta]*3))).reshape(3,-1).T:
            h, proj, scalar=symbol(p,mass,r,tilt)
            hp,pp,_=symbol(p+step*normal,mass,r,tilt)
            hm,pm,_=symbol(p-step*normal,mass,r,tilt)
            dh=(hp-hm)/(2*step)
            dp=(pp-pm)/(2*step)
            bracket=h@dp+.5*(dh@proj-proj@dh)
            norm2+=np.linalg.norm(bracket)**2
            square+=np.linalg.norm(scalar*dp)**2
            max_res=max(max_res,np.linalg.norm(bracket-scalar*dp))
        rows.append(dict(mass=mass,wilson=r,scalar_dispersion=tilt,
                         rms_native_commutator=np.sqrt(norm2/len(momenta)**3),
                         predicted_rms=np.sqrt(square/len(momenta)**3),
                         max_difference_from_analytic=max_res))
    return rows


def collar(n, depth):
    r=n//2
    _, right, _, cov, *_ = ring(n,r,.5)
    off=(np.eye(n)-cov)@right@cov
    variance=np.sum(off**2)
    ids=np.unique(np.r_[np.arange(-depth,depth)%n, r+np.arange(-depth,depth)])
    mask=np.ix_(ids,ids)
    p,u=eigh(cov[mask])
    mix=(off+off.T)[mask]/2
    matrix=u.T@mix@u
    metric=(p[:,None]*(1-p)+(1-p[:,None])*p)/2
    assert metric.min()>1e-12
    image=np.sum(matrix**2/metric)
    return dict(N=n, collar_each_side=depth, active_sites=len(ids), variance=variance,
                minimal_residual_variance=variance-image,
                unexplained_fraction=(variance-image)/variance)


def flat_slab(width, transverse, wilson):
    """Two actual planar cuts in the finite half-filled 3D Dirac sea."""
    size=2*width
    alpha=clifford()
    x=2*np.pi*(np.arange(size)+.5)/size
    plane=2*np.pi*(np.arange(transverse)+.5)/transverse
    separation=np.arange(width)[:,None]-np.arange(width)[None,:]
    phase=np.exp(1j*np.pi*separation/size)
    total=0.
    for y in plane:
        for z in plane:
            vec=np.column_stack([np.sin(x), np.full(size,np.sin(y)), np.full(size,np.sin(z)),
                                 wilson*(3-np.cos(x)-np.cos(y)-np.cos(z))])
            unit=vec/np.linalg.norm(vec,axis=1)[:,None]
            p=(np.eye(4)-np.einsum('ka,aij->kij',unit,alpha))/2
            kernel=np.fft.ifft(p,axis=0)
            block=kernel[separation%size]*phase[:,:,None,None]
            block=block.transpose(0,2,1,3).reshape(4*width,4*width)
            total+=entropy(np.linalg.eigvalsh(block))
    return dict(slab_width=width, transverse_period=transverse, wilson=wilson,
                two_cut_completion=-total, completion_per_transverse_cell=-total/(2*transverse**2))


def ordinary_source(n=128):
    # The second derivative of the ordinary grand potential for a physical
    # first-harmonic time source, conjugate to the signed boost at half-circle.
    h,right,left,_,plus,minus,ep,em,*_=ring(n,n//2,.5)
    energy=np.r_[em,ep]
    u=np.column_stack([minus,plus])
    charge=u.conj().T@(right-left)@u
    difference=energy[:,None]-energy
    rows=[]
    for ratio in (.25,.5,1.,2.,4.,8.):
        beta=ratio*n
        occupation=expit(-beta*energy)
        weight=np.broadcast_to(np.zeros(n),(n,n)).copy()
        distinct=abs(difference)>1e-11
        np.divide(occupation[None,:]-occupation[:,None],difference,out=weight,where=distinct)
        weight+=np.where(distinct,0.,beta*occupation[:,None]*(1-occupation[:,None]))
        result=-2*np.pi/n*np.sum(weight*abs(charge)**2)
        rows.append(dict(beta_v_over_circumference=ratio, signed_charge_source_slope=float(result)))
    return rows


def run():
    sizes=(32,64,128,256,384)
    half=[equilibrium(n,n//2,direct=(n==64)) for n in sizes]
    others=[equilibrium(n,3*n//8,m) for n in (64,128,256) for m in (2,3)]
    rates=[equilibrium(64,32,hopping=t) for t in (.3,.9)]
    motion=[pulse(n) for n in (128,256,512,1024)]
    collars=[collar(n,d) for n in (32,64,128,256) for d in (1,2,3,4)]
    flat=[flat_slab(w,l,r) for w,l,r in ((6,8,.5),(10,12,.5),(16,16,.5),
                                         (16,16,.3),(16,16,.8))]
    return dict(half=half,other_cuts=others,uniform_rate_controls=rates,
                relative_pulses=motion,planar_clifford=band_witness(),collar_test=collars,
                three_dimensional_flat_completion=flat, ordinary_trace_control=ordinary_source())


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    with threadpool_limits(limits=1):
        result=json.dumps(run(),indent=2,allow_nan=False)
    if parser.parse_args().write:
        Path(__file__).with_suffix('.json').write_text(result+'\n', encoding='utf-8')
    print(result)
