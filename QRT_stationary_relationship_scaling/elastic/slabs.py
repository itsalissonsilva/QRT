"""Stationary Gaussian entropy, gain-readout information and negativity on BCC links."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import cholesky, eigvalsh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parent
MASS = .2
SPRINGS = (1.072219621216242, 10/14)
SIGNS = np.array([[1,1],[1,-1],[-1,1],[-1,-1]])


def nodes(count, start, stop):
    x,w=leggauss(count)
    return (start+stop)/2+(stop-start)*x/2,(stop-start)*w/2


def symbols(kx, y, z, pinning, spring, full):
    phase = SIGNS @ [y,z]
    v = np.cos((kx[:,None]+phase)/2)
    norm = np.sum(v*v,axis=1)
    if not full:
        # The two omitted optical oscillators are uncorrelated along x.
        v = np.stack((np.linalg.norm(np.cos(phase/2))*np.cos(kx/2),
                      -np.linalg.norm(np.sin(phase/2))*np.sin(kx/2)),axis=1)
    pr = v[:,:,None]*v[:,None,:]/np.maximum(norm[:,None,None],1e-30)
    disp = 8*(1-np.cos(kx)*np.cos(y)*np.cos(z))
    b = np.sqrt(MASS*(pinning + spring*disp))
    opt = np.sqrt(MASS*(pinning+16*spring))
    eye = np.eye(v.shape[1])
    return ((eye/opt+pr*(1/b-1/opt)[:,None,None])/2,
            (eye*opt+pr*(b-opt)[:,None,None])/2)


def restricted(symbol, ix):
    n, d = symbol.shape[:2]
    diff = ix[:,None]-ix[None,:]
    realspace = np.fft.ifft(symbol,axis=0)[diff%n]*np.exp(1j*np.pi*diff/n)[:,:,None,None]
    matrix = realspace.transpose(0,2,1,3).reshape(d*len(ix),d*len(ix))
    return (matrix+matrix.conj().T)/2


def symplectic(lower, mom):
    square = lower.conj().T @ mom @ lower
    return np.sqrt(eigvalsh(square,check_finite=False))


def entropy(nu):
    assert nu.min() > .5-2e-11
    n = np.maximum(nu-.5,0.)
    return float(np.sum((1+n)*np.log1p(n)-xlogy(n,n)))


def slab_mode(y,z,width,gap,length,pinning,spring,full=False):
    kx = 2*np.pi*(np.arange(length)+.5)/length
    ix = np.r_[np.arange(width),width+gap+np.arange(width)]
    pos,mom = [restricted(s,ix) for s in symbols(kx,y,z,pinning,spring,full)]
    half = pos.shape[0]//2
    lower = cholesky(pos,lower=True,check_finite=False)
    single = lower[:half,:half]
    q_half_mi = entropy(symplectic(single,mom[:half,:half])) - .5*entropy(symplectic(lower,mom))
    # Log determinants of Gaussian marginal position distributions.
    diagonal = np.log(lower.diagonal().real)
    classical_half_mi = (np.sum(diagonal[:half])-np.sum(diagonal[half:]))/2
    mom[:half,half:] *= -1
    mom[half:,:half] *= -1
    pt = symplectic(lower,mom)
    negativity = -np.sum(np.log(2*pt[pt < .5-2e-13]))
    assert q_half_mi+3e-10 >= classical_half_mi >= -3e-10
    return np.array([q_half_mi,classical_half_mi,negativity])


def scaled_density(gap,pinning,spring,aspect=1,period=56,orders=(4,17,9)):
    # Integrate over the full transverse BZ using its eight symmetry sectors.
    # t = gap*|k_parallel|; result is gap^2 times each density per material area.
    width = aspect*gap
    length = period*gap
    total=np.zeros(3)
    phis,ws=nodes(orders[0],0,np.pi/4)
    for phi,wphi in zip(phis,ws):
        upper = gap*np.pi/(2*np.cos(phi))
        cut = min(6.,upper)
        intervals = [(0.,cut,orders[1])]
        if cut < upper:
            intervals.append((cut,upper,orders[2]))
        for lo,hi,order in intervals:
            rs,wr=nodes(order,lo,hi)
            for t,w in zip(rs,wr):
                r=t/gap
                total += wphi*w*t*slab_mode(r*np.cos(phi),r*np.sin(phi),width,gap,length,pinning,spring)
    return total*8/(2*np.pi)**2


def gain_variance(spring,order):
    # Average trace per orientation. Actual BCC BZ volume is (2 pi) pi^2.
    x,wx=nodes(order,0,np.pi)
    t,wt=nodes(order,0,np.pi/2)
    c=np.cos(x)[:,None,None]*np.cos(t)[None,:,None]*np.cos(t)[None,None,:]
    w=wx[:,None,None]*wt[None,:,None]*wt[None,None,:]
    vals=(3/np.sqrt(16*MASS*spring)+1/np.sqrt(8*MASS*spring*(1-c)))/8
    return float(np.sum(w*vals)/(np.pi*(np.pi/2)**2))


def record(gap,pinning,spring,**kwargs):
    vals = scaled_density(gap,pinning,spring,**kwargs)
    return dict(material_gap=gap,pinning=pinning,neighbor_spring=spring,
                width_per_gap=kwargs.get("aspect",1),period_per_gap=kwargs.get("period",56),
                orders=list(kwargs.get("orders",(4,17,9))),scaled_quantum_half_mi=float(vals[0]),
                scaled_gain_readout_half_mi=float(vals[1]),scaled_log_negativity=float(vals[2]),
                material_quantum_density=float(vals[0]/gap**2))


def main():
    spring=SPRINGS[0]
    with threadpool_limits(limits=1):
        errors = []
        for pin in (0.,10.):
            for y,z in ((.07,.11),(.28,.19),(1.12,.91)):
                results = [slab_mode(y,z,4,3,112,pin,spring,full) for full in (False,True)]
                errors.append(float(np.max(abs(results[0]-results[1]))))
        assert max(errors) < 2e-10
        unpinned = []
        for u in [2,4,5,6,8,10,12,16,20,24,32]:
            row=record(u,0.,spring)
            unpinned.append(row)
            print("unpinned",u,row["scaled_quantum_half_mi"],row["scaled_log_negativity"],flush=True)
        fixed = [record(u,10.,s) for s in SPRINGS for u in [1,2,3,4]]
        aspect = [record(u,0.,spring,aspect=w) for u in (4,8) for w in (2,4)]
        precision = [record(u,0.,spring,period=p,orders=n) for u in (4,16)
                     for p,n in ((112,(4,17,9)),(56,(7,27,16)))]
        refined_scan = [record(u,0.,spring,period=p,orders=(6,25,13))
                        for p in (112,224) for u in (16,20,24)]
        second_spring = record(8,0.,SPRINGS[1])
        vals = {r["material_gap"]:r for r in unpinned}
        assert abs(second_spring["scaled_quantum_half_mi"]-vals[8]["scaled_quantum_half_mi"])<1e-10
        variance = gain_variance(spring,68)
        assert abs(variance-gain_variance(spring,48)) < 1e-6
        # Boundary mean picked from the short-pulse calibration, independently of all MI data.
        rod_scan=[]
        for eps in (5,10,20):
            ref=vals[eps]["scaled_quantum_half_mi"]
            for gain in (.8,1.,1.2):
                mean = np.sqrt(gain*gain*(1+variance)-variance)
                onset = np.sqrt((mean**2+variance)/(1+variance))
                u = int(round(gain*eps))
                eta = onset**2*vals[u]["material_quantum_density"]
                rod_scan.append(dict(proper_gap=eps,boundary_mean=float(mean),rms_rod_gain=float(onset),
                                     material_gap=u,proper_density=float(eta),proper_over_flat=float(eta*eps**2/ref)))
        assert all(r["scaled_log_negativity"]>1e-6 for r in unpinned)
    out=dict(units="a=1, natural log; scaled quantities include factor material_gap^2",
             mass=MASS,untruncated_four_orientation_check=max(errors),reference_gain_variance=variance,
             unpinned=unpinned,pinned=fixed,other_widths=aspect,precision=precision,
             refined_gain_comparison=refined_scan,
             second_unpinned_spring=second_spring,rod_scan=rod_scan)
    (ROOT/"results.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    for r in fixed:
        print("pinned",r["neighbor_spring"],r["material_gap"],r["scaled_quantum_half_mi"])
    print("rods",rod_scan)


if __name__ == "__main__":
    main()
