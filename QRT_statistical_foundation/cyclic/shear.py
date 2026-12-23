"""A signed directional matter perturbation and an actual tilted BCC regional algebra."""
import json
from itertools import product
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits
from geometry import momenta, band
from locked import PORT,ALPHA,BETA

CLIFF=np.array([*ALPHA,BETA])
IDENT=np.eye(4)


def symbol(a):
    return np.einsum("...a,aij->...ij",a,CLIFF)


def read(L,R,speed,sign,energy_filter):
    # Flat uniform gain is absorbed into laboratory proper clock/space units.
    n=np.array([1.,0.,float(sign)])/np.sqrt(2)
    gamma=1/np.sqrt(1-speed**2)
    bounds=int(np.ceil(R*gamma))
    sites=np.array([r for r in product(range(-bounds,bounds+1),repeat=3)
                    if r[0]%2==r[1]%2==r[2]%2 and np.dot(r,r)-(speed*np.dot(r,n))**2<R*R])
    time=speed*(sites@n)
    k=momenta(L)
    dim=4*len(sites)
    G=np.zeros((dim,dim),complex); cov=np.zeros_like(G); vacant=np.zeros_like(G); tangent=np.zeros_like(G)
    summed_stress=0.; energy_slope=0.
    for start in range(0,len(k),128):
        kk=k[start:start+128]
        vec=band(kk)
        omega=np.linalg.norm(vec,axis=1)
        h=symbol(vec)
        proj=(IDENT-h/omega[:,None,None])/2
        phase=kk@PORT.T
        weights=PORT[:,0]*PORT[:,2]
        vv=np.column_stack((-(np.sin(phase)*weights)@PORT/4,
                            .5*((1-np.cos(phase))*weights).mean(axis=1)))
        strain=symbol(vv)
        A=h@strain-strain@h
        if energy_filter is not None:
            A*=np.exp(-(omega/energy_filter)**2)[:,None,None]
        dp=A@proj-proj@A
        summed_stress+=np.einsum('kij,kji->',strain,dp).real
        energy_slope+=np.einsum('kij,kji->',h,dp).real
        e=np.exp(1j*sites@kk.T)[:,:,None,None]/np.sqrt(len(k))
        theta=time[:,None]*omega
        F=e*(np.cos(theta)[:,:,None,None]*IDENT-1j*np.sin(theta)[:,:,None,None]*h[None,:,:,:]/omega[None,:,None,None])
        pack=lambda f:f.transpose(0,2,1,3).reshape(dim,-1)
        f=pack(F); occ=pack(F@proj); vac=pack(F@(IDENT-proj))
        G+=f@f.conj().T
        cov+=occ@occ.conj().T; vacant+=vac@vac.conj().T
        tangent+=pack(F@dp)@f.conj().T
    z,V=eigh(G)
    assert z.min()>1e-6
    inv=(V*z**-.5)@V.conj().T
    c=inv@cov@inv; p=inv@vacant@inv; d=inv@tangent@inv
    assert np.linalg.norm(c+p-np.eye(dim))<1e-9
    # Compute logs on occupied and empty Gram matrices separately to avoid cancellation.
    uc,Qc=eigh(c); up,Qp=eigh(p)
    def logtrace(values,vectors,clip):
        return np.log(np.maximum(clip,values))@np.diag(vectors.conj().T@d@vectors).real
    slopes=[float(logtrace(up,Qp,clip)-logtrace(uc,Qc,clip)) for clip in [1e-10,1e-12,1e-14]]
    return dict(L=L,R=R,speed=speed,tilt_xz=sign,energy_window=energy_filter,sites=len(sites),
                gram_min=z.min(),gram_max=z.max(),delta_total_energy_per_site=energy_slope/len(k),
                delta_native_shear_per_site=summed_stress/len(k),delta_K_by_log_cut=slopes,
                delta_Smax_leading=-slopes[1],delta_price_area_leading=0.)


def main():
    cases=[(L,R,speed,sign,window) for L,R,window in [(16,1.95,None),(24,1.95,.5),(32,2.6,.5)]
           for speed,sign in [(0.,1),(.25,1),(.25,-1),(.45,1),(.45,-1)]]
    rows=[read(*case) for case in cases]
    for group in (rows[:5],rows[5:10],rows[10:15]):
        assert abs(group[0]["delta_K_by_log_cut"][1])<1e-8
        for a,b in [(1,2),(3,4)]:
            assert abs(group[a]["delta_K_by_log_cut"][1]+group[b]["delta_K_by_log_cut"][1])<1e-8
            assert abs(group[a]["delta_K_by_log_cut"][1])>1e-6
    Path(__file__).with_name('shear.json').write_text(json.dumps(rows,indent=2)+'\n')
    for r in rows:
        print(r['L'],r['speed'],r['tilt_xz'],r['sites'],r['delta_Smax_leading'])


if __name__=='__main__':
    with threadpool_limits(1):
        main()

