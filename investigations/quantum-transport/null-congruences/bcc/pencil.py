"""A two-transverse-coordinate retarded pencil in a sharp native BCC history."""
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import coo_matrix, diags, kron
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"../gravitation/null-focusing"/"optical"))
from native_kick import PORT, ALPHA, BETA, WILSON, gain


def blocks(x, a, ky, pz, lens):
    forward = np.zeros((4,4),complex)
    for e in PORT:
        hop = (1j*np.einsum("i,ijk->jk",e,ALPHA)-WILSON*BETA)/(8*a)
        hop *= np.exp(1j*a*(e[1]*ky+e[2]*pz))
        forward += hop if e[0]==1 else hop.conj().T
    i = np.arange(len(x))
    def make(weights):
        plus = kron(coo_matrix((weights,(i,(i+1)%len(i))),shape=(len(i),len(i))),forward,format="csr")
        onsite = kron(diags(weights+np.roll(weights,1)),WILSON*BETA/(2*a),format="csr")
        return plus+plus.getH()+onsite
    return make(np.ones(len(x))),make(gain(x+a/2,lens)-1)


def projector(a, kx, ky, pz):
    phase = a*(kx[:,None]*PORT[:,0]+ky*PORT[:,1]+pz*PORT[:,2])
    d = -np.sin(phase)@PORT/(4*a)
    w = WILSON*np.sum(1-np.cos(phase),axis=1)/(4*a)
    h = np.einsum("ki,imn->kmn",d,ALPHA)+w[:,None,None]*BETA
    energy = np.sqrt((d*d).sum(axis=1)+w*w)
    return (np.eye(4)+h/energy[:,None,None])/2


def components(x, a, ky, pz, dy, ywidth, angle):
    kx=2*np.pi*np.fft.fftfreq(len(x),a)
    p=projector(a,kx,ky,pz)
    seed=np.linalg.eigh(projector(a,np.array([0.]),0.,pz)[0])[1][:,-2:]
    # Four input columns of the pencil, each with two independent spin launches.
    centers=((-0.035,0.),(.035,0.),(0.,-dy),(0.,dy))
    vectors=[]
    for cx,cy in centers:
        weight=np.fft.fft(np.exp(-.25*((x-cx)/.125)**2))
        weight*=np.exp(-(ywidth*ky)**2-1j*cy*ky)
        vectors.append(np.fft.ifft((p@seed)*weight[:,None,None],axis=0))
    incident=np.concatenate(vectors,axis=2)
    def occupied(v):
        modes=np.fft.fft(v,axis=0)
        return np.fft.ifft((np.eye(4)-p)@modes,axis=0)
    rem=angle*occupied(angle.conj()*incident)
    return np.concatenate([incident,incident-rem,rem],axis=2).reshape(4*len(x),-1)


def proper_patch(ends, a, phase, lens, y_span):
    # x and y emitter differences form a parallelogram. By translation
    # covariance its y-edge is a pure translation; integrate the area over x.
    xx,ww=leggauss(16)
    lo,hi=ends
    points=.5*((hi+lo)+(hi-lo)*xx)
    area=0.
    for point,w in zip(points,ww):
        j=1+(gain(point+a*PORT[:,0]/2,lens)-1)*np.cos(phase)
        r=1/j
        p=PORT.T@(np.diag(r)-np.outer(r,r)/r.sum())
        h=p@p.T/4
        screen=h[:2,:2]-np.outer(h[:2,2],h[2,:2])/h[2,2]
        area+=w*np.sqrt(np.linalg.det(screen))
    return float(y_span*(hi-lo)*area/2)


def read(frames,x,ly,a,phase,lens):
    channels={}
    for name,amp in frames.items():
        # Shapes are ky, x, spin, launch. Sum over the transverse cell samples.
        nrm=np.sum(abs(amp)**2,axis=(0,1,2))
        mx=((abs(amp)**2 * x[None,:,None,None]).sum(axis=(0,1,2))/nrm).reshape(4,2).mean(axis=1)
        # The first circular position moment is the overlap of neighboring ky
        # harmonics. The packet is much narrower than the transverse circle.
        c1=np.einsum("kxsi,kxsi->i",amp[1:].conj(),amp[:-1])/nrm
        my=(np.angle(c1)*ly/(2*np.pi)).reshape(4,2).mean(axis=1)
        yspan=my[3]-my[2]
        channels[name]=dict(x=mx.tolist(),y=my.tolist(),y_winding_coherence=float(min(abs(c1))),
                            proper_area=proper_patch(mx[:2],a,phase,lens,yspan))
        assert abs(mx[3]-mx[2])<1e-11
    return channels


def run(n,lens):
    lx,ly,pz=6.,3.,32.
    a=lx/n
    dy=2*a
    dt=2*np.pi/50
    ticks=8
    # One allowed global clock offset gives Q+1/2=d/4 on the first tick.
    x=np.arange(n)*a-lx/2
    phase=np.exp(1j*.65*np.maximum(1-(x/.75)**2,0.)[:,None]**3*np.diag(BETA))
    phase=phase[:,:,None]
    result={tick:{key:[] for key in ('direct','retarded','addition')} for tick in (0,ticks)}
    sum_blocked_input=sum_incident=0.
    for ky in 2*np.pi*np.arange(-8,9)/ly:
        h0,dh=blocks(x,a,ky,pz,lens)
        beams=components(x,a,ky,pz,dy,.18,phase)
        direct,_,hole=np.split(beams,3,axis=1)
        sum_incident+=np.linalg.norm(direct)**2
        sum_blocked_input+=np.linalg.norm(hole)**2
        for tick in range(ticks+1):
            if tick in result:
                direct,add,hole=np.split(beams.reshape(n,4,24),3,axis=2)
                for key,v in (('direct',direct),('retarded',add+hole),('addition',add)):
                    result[tick][key].append(v.copy())
            if tick<ticks:
                angle=np.pi/2+tick*dt
                beams=expm_multiply((-1j*dt)*(h0+np.cos(angle)*dh),beams,traceA=0.)
    observations=[]
    for tick,data in result.items():
        frames={k:np.array(v) for k,v in data.items()}
        discrepancy=np.linalg.norm(frames['direct']-frames['retarded'])/np.linalg.norm(frames['direct'])
        assert discrepancy<1e-11
        measurements=read(frames,x,ly,a,np.pi/2+tick*dt,lens)
        assert abs(measurements['retarded']['y'][3]-measurements['retarded']['y'][2]-2*dy)<1e-11
        observations.append(dict(time=tick*dt,fields=measurements,retarded_amplitude_error=discrepancy))
    ratios={k:observations[-1]['fields'][k]['proper_area']/observations[0]['fields'][k]['proper_area']
            for k in observations[0]['fields']}
    return dict(transverse_x_sites=n,conditional_twist_momentum_z=pz,
                transverse_y_length=ly,initial_dy=dy,ky_harmonics=17,ticks=ticks,
                curvature_amplitude=lens,blocked_input_fraction=sum_blocked_input/sum_incident,
                observations=observations,final_area_ratios=ratios)


if __name__=="__main__":
    with threadpool_limits(1):
        rows=[run(256,h) for h in (0.,.37,-.14)]
    assert abs(rows[0]['final_area_ratios']['direct']-1)<1e-6
    assert rows[1]['final_area_ratios']['direct']>1>rows[2]['final_area_ratios']['direct']
    (HERE/"pencil.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    for r in rows:
        print(r['curvature_amplitude'],r['final_area_ratios'])
