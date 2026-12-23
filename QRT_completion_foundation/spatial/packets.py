"""Localized equal-energy preparations and regional completion in the dressed Wilson sea."""
import argparse
import json
from pathlib import Path
import sys
from itertools import product

import numpy as np
from scipy.linalg import svd
from threadpoolctl import threadpool_limits

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/"QRT_statistical_origin"/"infrared"))
from thermal_ball import band,GAMMA

LIFT=np.kron(np.array([[1,1],[1j,-1j]])/np.sqrt(2),np.eye(2))
LR=np.array([(LIFT.conj().T@g@LIFT)[:2,2:] for g in GAMMA])
CHIRAL=LIFT@np.diag([1,1,-1,-1])@LIFT.conj().T
SPIN=np.array([1.,0.,0.,0.])


class Torus:
    def __init__(self,n):
        self.n=n
        f=np.fft.fftfreq(n)*2*np.pi
        k=f+np.pi/n
        h=band(k[:,None,None],k[None,:,None],k[None,None,:])
        self.energy=np.linalg.norm(h,axis=0)
        self.sign=h/self.energy
        self.kernel=np.fft.ifftn(self.sign,axes=(1,2,3))
        self.primitive=(abs(k[None,:,None])<np.pi/2)&(abs(k[None,None,:])<np.pi/2)
        r=np.rint(np.fft.fftfreq(n)*n).astype(int)
        self.r=np.asarray(np.meshgrid(r,r,r,indexing="ij"))
        self.native=(self.r[0]%2==self.r[1]%2)&(self.r[0]%2==self.r[2]%2)
        self.twist=np.exp(1j*np.pi*self.r.sum(axis=0)/n)

    def orbital(self,width,momentum,spin=SPIN):
        phase=np.einsum("a,aijk->ijk",momentum,self.r)
        if width==0:
            g=np.zeros(self.native.shape,dtype=complex)
            g[0,0,0]=1.
        else:
            g=self.native*np.exp(-(self.r**2).sum(axis=0)/(4*width**2)+1j*phase)
        g/=np.linalg.norm(g)
        gh=np.fft.fftn(g*self.twist.conj())*self.primitive/np.sqrt(self.native.sum())
        hg=np.einsum("aijk,as->ijks",self.sign,GAMMA@spin)
        pg=.5*gh[...,None]*(spin+hg)
        vg=.5*gh[...,None]*(spin-hg)
        np.testing.assert_allclose(np.linalg.norm(pg)**2+np.linalg.norm(vg)**2,1.,atol=2e-13)
        return pg,vg

    def position(self,x):
        field=np.fft.ifftn(x,axes=(0,1,2))*(self.n**3/np.sqrt(self.native.sum()))
        return field*self.twist[...,None]


class Ball:
    def __init__(self,box,radius):
        self.radius=radius
        l=int(np.ceil(radius))
        self.sites=np.array([v for v in product(range(-l,l+1),repeat=3)
                             if v[0]%2==v[1]%2==v[2]%2 and sum(i*i for i in v)<radius**2])
        delta=self.sites[:,None,:]-self.sites[None,:,:]
        p=tuple(np.moveaxis(delta%box.n,-1,0))
        coeff=box.kernel[(slice(None),*p)]*np.exp(1j*np.pi*delta.sum(axis=2)/box.n)
        lr=np.einsum("aij,ast->isjt",coeff,LR).reshape(2*len(self.sites),-1)
        self.u,self.s,self.vh=svd(lr,full_matrices=False,lapack_driver="gesdd",overwrite_a=True)
        assert self.s.max()<1+4e-13
        self.c=np.clip(np.r_[(1-self.s)/2,(1+self.s)/2],0.,1.)
        self.logs=self.logarithm(1e-13)
        self.weight=(radius**2-(self.sites**2).sum(axis=1))/(2*radius)

    def logarithm(self,clip):
        c=np.clip(self.c,clip,1-clip)
        return np.log1p(-c)-np.log(c)

    def modes(self,v):
        basis=v@LIFT.conj()
        l=self.u.conj().T@basis[:,:2].ravel()
        r=self.vh@basis[:,2:].ravel()
        return np.r_[l+r,l-r]/np.sqrt(2)

    def ind(self,source):
        return tuple((self.sites-np.array(source)).T)


def particle(box,ball,gh,source):
    energy=box.energy
    ph=gh/np.linalg.norm(gh)
    p=box.position(ph)
    hp=box.position(ph*energy[...,None])
    prob=np.sum(abs(p)**2,axis=-1)
    density=2*np.einsum("...s,...s->...",p.conj(),hp).real
    total=float(2*np.sum(energy[...,None]*abs(ph)**2))
    np.testing.assert_allclose(density[box.native].sum(),total,atol=2e-13)
    np.testing.assert_allclose(prob[box.native].sum(),1.,atol=2e-13)
    index=ball.ind(source)
    a=ball.modes(p[index])
    b=ball.modes(p[index]@CHIRAL.T)
    change=abs(a)**2-abs(b)**2
    cost=float(ball.logs@change)
    # Two-copy overlap ratio Tr(sigma rho_exc)/Tr(sigma^2). The reference
    # and the pure particle-hole Slater determinant have Gaussian reductions.
    uv=np.stack([a,b],axis=1)
    c=ball.c
    contrast=(2*c-1)/(c*c+(1-c)**2)
    reduced=np.eye(2)+(uv.conj().T@(contrast[:,None]*uv))@np.diag([1.,-1.])
    ratio=np.linalg.det(reduced).real
    predicted=float(2*np.pi*ball.weight@density[index])
    return dict(relative_source=list(source),excitation_energy=total,
                particle_probability_in_ball=prob[index].sum(),
                contained_excitation_energy=density[index].sum(),
                measured_modular_cost=cost,energy_weight_prediction=predicted,
                normalized_cost=cost/(2*np.pi*ball.radius*total),
                normalized_prediction=predicted/(2*np.pi*ball.radius*total),
                centered_log_weight_of_completions=-cost,
                reference_excited_swap_over_reference_purity=ratio,
                purity_effective_count_log_rate=2*(1-ratio),
                occupation_log_floor_check=float(ball.logarithm(1e-11)@change),
                intrinsic_rms_radius=np.sqrt(((box.r**2).sum(axis=0)*prob)[box.native].sum()))


def scan(n,scale,radii,orientation_checks=True):
    box=Torus(n)
    width=.245*scale
    carrier=1.75/scale
    g,_=box.orbital(width,[carrier,0,0])
    result=[]
    for radius in radii:
        ball=Ball(box,radius)
        # The same packet at the origin can be retained throughout and the
        # measuring balls translated by the negative of each displacement.
        shifts=[(0,0,0),(2,0,0),(4,0,0),(6,0,0)]
        rows=[particle(box,ball,g,s) for s in shifts]
        orientation=None
        if orientation_checks:
            # Rotate the spin along with the spatial carrier, and change flavor.
            rotated_spin=np.exp(-1j*np.pi/4)*SPIN
            other,_=box.orbital(width,[0,carrier,0],rotated_spin)
            orientation=particle(box,ball,other,(0,2,0))
            np.testing.assert_allclose(orientation["excitation_energy"],rows[1]["excitation_energy"],rtol=1e-12)
            np.testing.assert_allclose(orientation["measured_modular_cost"],rows[1]["measured_modular_cost"],rtol=2e-7)
        result.append(dict(period=n,reference_scale=scale,radius=radius,sites=len(ball.sites),
                           packet_width=width,carrier=carrier,central_min_occupation=ball.c.min(),
                           preparations=rows,rotated_second_flavor=orientation))
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--quick",action="store_true")
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        scans=[]
        specs=[(48,5.5,[3.5,5.5])] if args.quick else [
              (48,5.5,[3.5,5.5]),(64,5.5,[5.5]),(64,7.5,[5.5,7.5]),(64,8.5,[8.5])]
        for n,r,balls in specs:
            runs=scan(n,r,balls)
            scans.extend(runs)
            print([(z["period"],z["radius"],[(round(t["measured_modular_cost"],4),
                  round(t["energy_weight_prediction"],4)) for t in z["preparations"]]) for z in runs],flush=True)
            if not args.quick:
                (HERE/"packets.json").write_text(json.dumps(scans,indent=2,allow_nan=False)+"\n",encoding="utf-8")
        if args.quick:
            stored=json.loads((HERE/"packets.json").read_text(encoding="utf-8"))
            for row,reference in zip(scans,stored):
                for actual,prior in zip(row["preparations"],reference["preparations"]):
                    np.testing.assert_allclose(actual["measured_modular_cost"],prior["measured_modular_cost"],atol=2e-8)


if __name__=="__main__":
    main()
