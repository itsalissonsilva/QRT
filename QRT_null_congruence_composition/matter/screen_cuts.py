"""Matter receiver on the caustic-free null sheet of the original BCC clock texture."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from patches import ALPHA, LENGTH, STEP, drive, information, native, normalized_receiver, prepare


AFFINE = np.arange(5)*.40
Z0 = -1.2
X_CENTERS = (-.5,.5)
Y_CENTERS = (-.55,.55)
SMEAR = .45
SOURCE_RADIUS = 1.65


def gain(t,x):
    k=2*np.pi/LENGTH
    q=.37*(2/k**2)*(1-np.cos(k*x))/.36
    amp=.18*np.tanh(q)
    grad=.18*(1-np.tanh(q)**2)*(.37/.36)*2*np.sin(k*x)/k
    return 1+amp*np.cos(t),grad*np.cos(t)


def rays(x0):
    # ds² = −dt² + J^−2(dx²+dy²+dz²); -p_t=J |p|, initial k^t=1.
    pz=1/gain(0.,x0)[0]
    def flow(lam,v):
        t,x,z,px=v
        clock,dx=gain(t,x)
        return [clock*np.hypot(px,pz),clock**2*px,clock**2*pz,-clock*dx*(px**2+pz**2)]
    sol=solve_ivp(flow,(AFFINE[0],AFFINE[-1]),[0.,x0,Z0,0.],t_eval=AFFINE,
                  method="DOP853",rtol=3e-13,atol=2e-14)
    assert sol.success
    t,x,z,px=sol.y
    return dict(t=t,x=x,z=z,px=px,pz=pz,nx=px/np.hypot(px,pz),nz=pz/np.hypot(px,pz))


def area_density(x0):
    central=rays(x0)
    eps=2e-5
    a,b=rays(x0-eps),rays(x0+eps)
    dt,dx,dz=[(b[k]-a[k])/(2*eps) for k in ("t","x","z")]
    j=gain(central['t'],central['x'])[0]
    kt=j*np.hypot(central['px'],central['pz'])
    orth=-kt*dt+central['px']*dx+central['pz']*dz
    assert np.max(abs(orth))<1e-7
    induced=(dx**2+dz**2)/j**2-dt**2
    assert np.min(induced)>0
    return np.sqrt(induced)/j,np.max(abs(orth))


def proper_area():
    # Each data aperture measures one side of x0=0, over y0 in [-1.1,1.1].
    nodes,weights=np.polynomial.legendre.leggauss(8)
    areas={}
    max_error=0.
    for label,center in zip(("left","right"),X_CENTERS):
        result=np.zeros(len(AFFINE))
        for node,w in zip(nodes,weights):
            density,err=area_density(center+.5*node)
            max_error=max(max_error,err)
            result+=density*w*.5*2.2
        areas[label]=result.tolist()
    return areas,float(max_error)


def wave_inputs(coords, xyz, nx, nz):
    # Compact aperture radius, fixed in physical material units on both grids.
    # C² smooth finite support, all four components of each spinor sampled.
    d2=np.sum((coords-xyz)**2,axis=1)
    envelope=np.maximum(1-d2/(3*SMEAR)**2,0)**3
    envelope/=np.linalg.norm(envelope)
    good=eigh(nx*ALPHA[0]+nz*ALPHA[2])[1][:,2:]
    return (envelope[:,None,None]*good[None,:,:]).reshape(-1,2)


def run(n):
    coords,uniform,texture=native(n)
    physical=coords*LENGTH/n
    weights=np.maximum(1-np.sum(physical**2,axis=1)/SOURCE_RADIUS**2,0)**4
    en,u,slope,biased,slacks=prepare((uniform+texture).toarray(),coords,weights=weights)
    times=[]
    rows=[]
    for i,lam in enumerate(AFFINE):
        group=[]
        tags=[]
        for x0 in X_CENTERS:
            ray=rays(x0)
            times.append(ray['t'][i])
            for y0 in Y_CENTERS:
                xyz=np.array([ray['x'][i],y0,ray['z'][i]])
                group.append(wave_inputs(physical,xyz,ray['nx'][i],ray['nz'][i]))
                tags.extend([int(x0>0)]*2)
        # Reflection symmetry makes the two sampled x0 travel times identical.
        assert abs(times[-1]-times[-2])<1e-11
        inputs=np.column_stack(group)
        data=drive(inputs,times[-1],uniform,texture,reverse=True).conj().T
        rows.append((data,tags))
    area,ortho=proper_area()
    samples=[]
    for end in range(1,len(AFFINE)):
        w=np.vstack([r[0] for r in rows[:end+1]])
        tags=np.array(sum([r[1] for r in rows[:end+1]],[]))
        results={}
        results['union']=information(w,u,slope,biased)
        for label,tag in zip(('left','right'),(0,1)):
            results[label]=information(w[tags==tag],u,slope,biased)
        joint,_=normalized_receiver(w)
        c_left=information(joint[tags==0],u,slope,biased,True)['completion_slope']
        c_right=information(joint[tags==1],u,slope,biased,True)['completion_slope']
        c_union=results['union']['completion_slope']
        ql,_=normalized_receiver(w[tags==0])
        qr,_=normalized_receiver(w[tags==1])
        samples.append(dict(affine_cap=float(AFFINE[end]),t_at_centers=float(times[2*end]),
                            selected=results,
                            normalized_cross_car=float(np.linalg.norm(ql@qr.conj().T,2)),
                            joined_interpatch_information_slope=float(c_union-c_left-c_right),
                            center_x_right=float(rays(.5)['x'][end]),
                            center_z=float(rays(.5)['z'][end]),
                            integration_proper_area=float(area['left'][end]+area['right'][end])))
    cvec=[v['selected']['union']['completion_slope'] for v in samples]
    max_error=max(abs(v['completion_slope']-v['finite_step']) for cut in samples
                  for v in cut['selected'].values())
    assert max_error<2e-6
    return dict(n=n,coordinate_levels_per_axis=n,microscopic_sites=len(coords),
                aperture_radius=3*SMEAR,source_radius=SOURCE_RADIUS,
                source_sites=int(np.count_nonzero(weights)),original_energy_slacks=slacks,
                affine_parameters=AFFINE.tolist(),proper_areas=area,max_congruence_orthogonality_error=ortho,
                max_entropy_finite_step_error=max_error,outgoing_plane_velocity="-alpha",
                samples=samples,joined_second_difference=np.diff(cvec,2).tolist())


if __name__=='__main__':
    with threadpool_limits(1):
        data=[run(n) for n in (8,12)]
    out=Path(__file__).with_name('screen_cuts.json')
    out.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    for r in data:
        print(r['n'],[(v['affine_cap'], v['integration_proper_area'],v['selected']['union']['completion_slope'])
                      for v in r['samples']],r['joined_second_difference'],r['max_entropy_finite_step_error'])
