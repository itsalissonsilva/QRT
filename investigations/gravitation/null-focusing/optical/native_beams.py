"""Evolve native BCC packets in a sharp Bell-clock strip through finite times."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix, diags, kron
from scipy.sparse.linalg import expm_multiply

from native_kick import ALPHA, BETA, PORT, WILSON, L, gain, native, PZ


def price_split(positions,a,h,phase):
    nodes,weights=leggauss(12)
    lo,hi=positions
    stations=(lo+hi)/2+nodes*(hi-lo)/2
    lengths=[]
    for x in stations:
        r=1/(1+(gain(x+a*PORT[:,0]/2,h)-1)*np.cos(phase))
        covectors=PORT.T@(np.diag(r)-np.outer(r,r)/sum(r))
        lengths.append(np.linalg.norm(covectors[0])/2)
    return (hi-lo)/2*(weights@lengths)


def matrices(x,pz,h):
    n=len(x); a=L/n
    plus=np.zeros((4,4),complex)
    for e in PORT.astype(int):
        block=(1j*np.einsum('i,ijk->jk',e,ALPHA)-WILSON*BETA)/(8*a)
        plus+=block*np.exp(1j*a*e[2]*pz) if e[0]==1 else block.conj().T*np.exp(-1j*a*e[2]*pz)
    rows=np.arange(n)
    def compose(arm):
        hop=kron(coo_matrix((arm,(rows,(rows+1)%n)),shape=(n,n)),plus,format='csr')
        diag=kron(diags(arm+np.roll(arm,1)),WILSON*BETA/(2*a),format='csr')
        return hop+hop.getH()+diag
    return compose(np.ones(n)),compose(gain(x+a/2,h)-1)


def packets(x,pz,width,shift):
    a=L/len(x)
    k=2*np.pi*np.fft.fftfreq(len(x),a)
    phases=a*(k[:,None]*PORT[:,0]+pz*PORT[:,2])
    d=-np.sin(phases)@PORT/(4*a)
    w=WILSON*np.sum(2*np.sin(phases/2)**2,axis=1)/(4*a)
    ham=np.einsum('ni,ijk->njk',d,ALPHA)+w[:,None,None]*BETA
    en=np.sqrt(np.sum(d*d,axis=1)+w*w)
    proj=(np.eye(4)+ham/en[:,None,None])/2
    seed=np.linalg.eigh(ham[0])[1][:,2:]
    columns=[]
    for center in (-shift,shift):
        base=np.fft.fft(np.exp(-.25*((x-center)/width)**2))
        for s in seed.T:
            ps=np.fft.ifft((proj@s)*base[:,None],axis=0).ravel()
            columns.append(ps/np.linalg.norm(ps))
    return np.stack(columns,axis=1)


def run(n,pz,width,h,ticks):
    a=L/n; x=np.arange(n)*a-L/2
    base,delta=matrices(x,pz,h)
    psi=packets(x,pz,width,.018)
    density=lambda:np.sum(np.abs(psi.reshape(n,4,4))**2,axis=1)
    check=0.
    if pz==PZ:
        direct=native(psi[:,0].reshape(n,4),x,a,h).ravel()
        check=np.linalg.norm((base+delta)@psi[:,0]-direct)
        assert check<1.e-11
    read=[]
    # Native clock ticks divide 2pi exactly. At each tick J=1+f cos(t_mid).
    dt=2*np.pi/ticks
    num=ticks//12
    for it in range(num+1):
        if it in (0,num//2,num):
            prob=density(); loc=x@prob
            mean=loc.reshape(2,2).mean(axis=1)
            var=np.mean((x*x)@prob-loc**2)
            proper=price_split(mean,a,h,(it+.5)*dt)
            read.append(dict(time=it*dt,means=mean.tolist(),split=mean[1]-mean[0],proper_split=proper,
                             rms_width=np.sqrt(var),max_norm_error=max(abs(prob.sum(axis=0)-1))))
        if it<num:
            mat=(-1j*dt)*(base+np.cos((it+.5)*dt)*delta)
            psi=expm_multiply(mat,psi,traceA=0)
    assert max(row['max_norm_error'] for row in read)<1.e-11
    for row in read:
        row['separation_ratio']=row['split']/read[0]['split']
        row['price_ratio']=row['proper_split']/read[0]['proper_split']
    final=read[-1]['time']
    geom=solve_ivp(lambda t,y:[y[1],-h*np.cos(t)*y[0]],(0.,final),[1.,0.],
                   rtol=1e-12,atol=1e-14).y[0,-1]
    return dict(n=n,a=a,pz=pz,width=width,h=h,ticks_per_period=ticks,
                observations=read,axial_native_matrix_error=check,
                geometry_ratio=geom,ratio_residual=read[-1]['separation_ratio']-geom)


if __name__=='__main__':
    rows=[run(n,p,w,h,t) for n,p,w,h,t in
          [(384,32.,.125,.37,48),(768,32.,.125,.37,48),
           (1536,64.,.09,.37,48),(3072,96.,.07,.37,48),
           (1536,64.,.09,.37,96),(1536,64.,.09,-.14,48),(768,32.,.125,0.,48),
           (6144,96.,.07,.37,48)]]
    Path(__file__).with_name('native_beam_data.json').write_text(json.dumps(rows,indent=2)+'\n')
    for row in rows:
        print(row['n'],row['h'],row['geometry_ratio'],row['observations'][-1]['separation_ratio'])
    assert abs(next(row['ratio_residual'] for row in rows if row['h']==0))<1.e-11
