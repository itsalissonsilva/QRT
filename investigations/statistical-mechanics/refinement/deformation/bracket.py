"""Order of two energy evolutions in the half-filled cubic pi-flux band."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


class Cube:
    """Exact two-layer magnetic Bloch sector for sources independent of z."""
    def __init__(self, length):
        self.length=length
        self.shape=(length,length,2)
        self.x,self.y,self.z=np.indices(self.shape)
        self.signs=(1.,(-1.)**self.x,(-1.)**(self.x+self.y))
        self.qz=np.pi/2+np.pi/length
        self.wrap=(-1.,-1.,np.exp(2j*self.qz))

    def shift(self,a,axis,n):
        rolled=np.roll(a,-n,axis=axis)
        selection=[slice(None)]*3
        selection[axis]=slice(-n,None) if n>0 else slice(None,-n)
        rolled[tuple(selection)]*=self.wrap[axis] if n>0 else self.wrap[axis].conjugate()
        return rolled

    def hop(self,a):
        return -sum(s*(self.shift(a,j,1)+self.shift(a,j,-1)) for j,s in enumerate(self.signs))

    def normal(self,f,a):
        return .5*(f*self.hop(a)+self.hop(f*a))

    def alpha(self,j,a):
        return -.5j*self.signs[j]*(self.shift(a,j,1)-self.shift(a,j,-1))

    def momentum(self,j,a):
        # Logarithm of the independently identified slow translation -T_(2e_j).
        length=self.length
        coords=self.x if j==0 else self.y
        phase=np.exp(1j*np.pi*coords/length)
        k=np.pi/length+2*np.pi*np.fft.fftfreq(length)
        shape=[1,1,1]
        shape[j]=length
        eigen=(.5*np.angle(-np.exp(2j*k))).reshape(shape)
        return phase*np.fft.ifft(eigen*np.fft.fft(a/phase,axis=j),axis=j)

    def packet(self,fast):
        L=self.length
        x,y,z=self.x,self.y,self.z
        parity=4*(x%2)+2*(y%2)+(z%2)
        rng=np.random.default_rng(39947)
        spinor=(rng.normal(size=8)+1j*rng.normal(size=8))[parity]
        envelope=np.exp(.9*(np.cos(2*np.pi*(x/L-.4))+np.cos(2*np.pi*(y/L-.37))-2))
        mx=L//8 if fast else 1
        phase=np.pi/2*(x+y)+self.qz*z+np.pi/L*((2*mx+1)*x-y)
        a=np.exp(1j*phase)*spinor*envelope
        return a/np.linalg.norm(a)

    def above_sea(self,a):
        # h^2 is diagonal in ordinary Fourier modes in this magnetic gauge.
        L=self.length
        phase=np.exp(1j*np.pi*(self.x+self.y)/L)
        k=np.pi/L+2*np.pi*np.fft.fftfreq(L)
        energy=2*np.sqrt(np.cos(k[:,None])**2+np.cos(k[None,:])**2+np.cos(self.qz)**2)
        def inverse_energy(v):
            modes=np.fft.fftn(v/phase,axes=(0,1))
            return phase*np.fft.ifftn(modes/energy[:,:,None],axes=(0,1))
        a=(a+self.hop(inverse_energy(a)))/2
        a=a/np.linalg.norm(a)
        negative_weight=np.linalg.norm(a-self.hop(inverse_energy(a)))**2/4
        return a,float(negative_weight)

    def profiles(self,mixed):
        L=self.length
        a=2*np.pi*(self.x/L-.33)
        b=2*np.pi*((self.y if mixed else self.x)/L-.59)
        envf=np.exp(1.2*(np.cos(a)-1))
        envg=np.exp(1.5*(np.cos(b)-1))
        f=.12+envf
        g=.08+envg
        df=-1.2*np.sin(a)*envf*(2*np.pi/L)
        dg=-1.5*np.sin(b)*envg*(2*np.pi/L)
        w=(-g*df,f*dg) if mixed else (f*dg-g*df,0)
        return f,g,w,df*dg


def compare(length,mixed,fast=False,above_sea=False):
    cube=Cube(length)
    a=cube.packet(fast)
    negative_weight=None
    if above_sea:
        a,negative_weight=cube.above_sea(a)
    f,g,w,spin_weight=cube.profiles(mixed)
    native=cube.normal(f,cube.normal(g,a))-cube.normal(g,cube.normal(f,a))
    orbital=-2j*sum(weight*cube.momentum(j,a)+cube.momentum(j,weight*a)
                     for j,weight in enumerate(w) if np.any(weight))
    def spin_comm(v):
        return cube.alpha(0,cube.alpha(1,v))-cube.alpha(1,cube.alpha(0,v))
    spin=-.5*(spin_weight*spin_comm(a)+spin_comm(spin_weight*a)) if mixed else 0
    source_norm=np.linalg.norm(native)
    return dict(length=length, crossed=mixed, fixed_microscopic_momentum=fast,
                above_half_filled_sea=above_sea, initial_negative_weight=negative_weight,
                accumulated_bracket_norm=float(length**2*source_norm),
                predicted_norm=float(length**2*np.linalg.norm(orbital+spin)),
                translational_relative_error=float(np.linalg.norm(native-orbital)/source_norm),
                full_relative_error=float(np.linalg.norm(native-orbital-spin)/source_norm))


def finite_pulses():
    cube=Cube(12)
    a=cube.packet(False)
    f,g,_,_=cube.profiles(True)
    dim=a.size
    basis=np.eye(dim,dtype=complex)
    h=np.stack([cube.hop(col.reshape(cube.shape)).ravel() for col in basis],axis=1)
    def spectral(v):
        v=v.ravel()
        return eigh((v[:,None]*h+h*v[None,:])/2)
    hf,hg=spectral(f),spectral(g)
    def evolve(spec,time,vector):
        e,u=spec
        return u@(np.exp(-1j*time*e)*(u.conj().T@vector))
    bracket=(cube.normal(f,cube.normal(g,a))-cube.normal(g,cube.normal(f,a))).ravel()
    rows=[]
    for time in (.08,.04,.02):
        first=evolve(hf,time,evolve(hg,time,a.ravel()))
        second=evolve(hg,time,evolve(hf,time,a.ravel()))
        difference=(second-first)/time**2
        rows.append(dict(time=time, measured_norm=float(np.linalg.norm(difference)),
                         error_relative_to_commutator=float(np.linalg.norm(difference-bracket)/np.linalg.norm(bracket))))
    return dict(dimension=dim, hermiticity_error=float(np.linalg.norm(h-h.conj().T)),
                bracket_norm=float(np.linalg.norm(bracket)),rows=rows)


def varying_speed(length):
    cube=Cube(length)
    coordinate=cube.x/length
    gain=1+.30*np.cos(2*np.pi*(coordinate-.16))+.08*np.sin(4*np.pi*coordinate)
    a=cube.packet(False)
    f,g,w,_=cube.profiles(False)
    def normal(source,v):
        return .5*(source*cube.normal(gain,v)+cube.normal(gain,source*v))
    native=normal(f,normal(g,a))-normal(g,normal(f,a))
    norm=np.linalg.norm(native)
    def predicted(weight):
        return -2j*(weight*cube.momentum(0,a)+cube.momentum(0,weight*a))
    return dict(length=length, minimum_gain=float(np.min(gain)), maximum_gain=float(np.max(gain)),
                accumulated_bracket_norm=float(length**2*norm),
                frozen_local_cone_relative_error=float(np.linalg.norm(native-predicted(gain**2*w[0]))/norm),
                reference_flat_cone_relative_error=float(np.linalg.norm(native-predicted(w[0]))/norm))


def run():
    rows=[compare(L,m) for L in (16,32,64,128,256) for m in (False,True)]
    high=[compare(L,False,True) for L in (32,64,128,256)]
    positive=[compare(L,m,above_sea=True) for L in (64,128,256) for m in (False,True)]
    varying=[varying_speed(L) for L in (32,64,128,256)]
    pulse=finite_pulses()
    assert max(r["full_relative_error"] for r in rows[-2:])<.01
    assert max(r["initial_negative_weight"] for r in positive)<1.e-20
    return dict(low_energy=rows, high_momentum=high, particles_above_sea=positive,
                prescribed_inhomogeneous_hopping=varying,
                order_of_finite_pulses=pulse)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        data=run()
    out=json.dumps(data,indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_suffix(".json").write_text(out+"\n",encoding="utf-8")
    print(out)
