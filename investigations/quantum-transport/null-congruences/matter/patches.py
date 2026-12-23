"""Neighboring spacelike apertures in the three-dimensional Lorentzian BCC model."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


# investigations/gravitation/null-focusing/optical/native_kick.py and run_optics.py conventions.
PORT = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
SIGMA = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ALPHA = np.array([np.kron(SIGMA[0],s) for s in SIGMA])
BETA = np.kron(SIGMA[2],np.eye(2))
WILSON, LENGTH = .5, 6.
CLOCK_TICK = 2*np.pi/96
STEP = .001


def native(n):
    coords = np.array([(x,y,z) for x in range(-n//2,n//2)
                       for y in range(-n//2,n//2) for z in range(-n//2,n//2)
                       if (x-y)%2 == 0 and (x-z)%2 == 0])
    index = {tuple(k):i for i,k in enumerate(coords)}
    a = LENGTH/n
    base = np.zeros((4*len(coords),4*len(coords)),complex)
    texture = np.zeros_like(base)
    for i, position in enumerate(coords):
        ii = slice(4*i,4*i+4)
        for port in PORT:
            end = position+port
            image = (end+n//2)%n-n//2
            winding_z = (end[2]-image[2])//n
            j = index[tuple(image)]
            jj = slice(4*j,4*j+4)
            midpoint = a*(position[0]+port[0]/2)
            x2 = 2*(LENGTH/(2*np.pi))**2*(1-np.cos(2*np.pi*midpoint/LENGTH))
            delta_j = .18*np.tanh(.37*x2/.36)
            t = (1j*np.einsum('i,ijk->jk',port,ALPHA)-WILSON*BETA)/(8*a)
            t *= (-1.)**int(winding_z)
            for matrix,weight in ((base,1.),(texture,delta_j)):
                matrix[ii,jj] += weight*t
                matrix[jj,ii] += weight*t.conj().T
                matrix[ii,ii] += weight*WILSON*BETA/(8*a)
                matrix[jj,jj] += weight*WILSON*BETA/(8*a)
    assert np.linalg.norm(base-base.conj().T) < 1e-12
    return coords,csr_matrix(base),csr_matrix(texture)


def clock_schedule(time):
    """Native discrete clock; split the last tick without changing its gain."""
    count = int(np.ceil(time/CLOCK_TICK))
    return [(min(CLOCK_TICK, time-i*CLOCK_TICK), np.cos((i+.5)*CLOCK_TICK))
            for i in range(count) if time>i*CLOCK_TICK]


def drive(v,time,uniform,texture,reverse=False):
    schedule = clock_schedule(time)
    if reverse:
        schedule.reverse()
    for dt, factor in schedule:
        h = uniform + factor*texture
        v = expm_multiply(((1j if reverse else -1j)*dt)*h, v, traceA=0.)
    return v


def prepare(h, coords, weights=None):
    en,u = eigh(h)
    half=len(en)//2
    assert en[half]>0>en[half-1]
    # B = h_site at the original unperturbed center. This includes all native
    # bond endpoints incident on that site. It is a number-conserving matter source.
    if weights is None:
        weights=np.all(coords==0,axis=1)
    central=np.repeat(weights,4)
    source=.5*(h*central[:,None]+h*central[None,:])
    cross=u[:,half:].conj().T@source@u[:,:half]
    slope=cross/(en[half:,None]-en[None,:half])
    biased=[]
    energies=[]
    for s in (-STEP,STEP):
        es,v=eigh(h-s*source)
        assert es[half]>0>es[half-1]
        occ=v[:,:half]
        biased.append(occ)
        e=np.sum(np.real(np.conj(occ)*(h@occ)))
        energies.append(float(e-en[:half].sum()))
    return en,u,slope,biased,energies


def normalized_receiver(w):
    values,vec=eigh(w@w.conj().T)
    assert values[0] > 1e-6
    return (vec/np.sqrt(values))@vec.conj().T@w,float(values[0])


def information(w, u, slope, biased, normalized=False):
    if normalized:
        gram_min=1.
    else:
        w,gram_min=normalized_receiver(w)
    half=len(u)//2
    r=w@u
    vac=r[:,:half]
    pop,modes=eigh(vac@vac.conj().T)
    # Independent projections onto occupied and empty spectral spaces for logit stability.
    p=np.sum(abs(modes.conj().T@vac)**2,axis=1)
    q=np.sum(abs(modes.conj().T@r[:,half:])**2,axis=1)
    assert min(p.min(),q.min()) > 0
    x=r[:,half:]@slope@vac.conj().T
    delta=x+x.conj().T
    ent_slope=np.log(q/p)@np.diag(modes.conj().T@delta@modes).real
    def entropy(occ):
        proj=w@occ
        vals=np.clip(eigh(proj@proj.conj().T,eigvals_only=True),0,1)
        return -np.sum(xlogy(vals,vals)+xlogy(1-vals,1-vals))
    ent_finite=(entropy(biased[1])-entropy(biased[0]))/(2*STEP)
    return dict(modes=len(w),gram_min=gram_min,
                completion_slope=float(-ent_slope),finite_step=float(-ent_finite),
                covariance_slope_norm=float(np.linalg.norm(delta)))


def read_patches(n,coords,uniform,texture,u,slope,biased,beta):
    a=LENGTH/n
    # Contiguous physical cells, with one fixed past cap and three upper caps.
    x,y,z=coords.T
    start=-n//4
    radius=n//4
    maximum=radius
    included=(x>=-radius)&(x<radius)&(abs(y)<=radius)&(z>=start)&(z<=maximum)
    subset=np.flatnonzero(included)
    w=np.zeros((4*len(subset),uniform.shape[0]),complex)
    for layer in sorted(set(z[subset])):
        group=np.where(z[subset]==layer)[0]
        sites=subset[group]
        modes=(4*sites[:,None]+np.arange(4)).ravel()
        inputs=np.eye(uniform.shape[0],dtype=complex)[:,modes]
        t=beta*(layer-start)*a
        # U(t,0) row from backwards propagation of the receiver basis vector.
        w[(4*group[:,None]+np.arange(4)).ravel()] = drive(inputs,t,uniform,texture,reverse=True).conj().T
    rows=[]
    for end in (0,1,radius):
        if rows and rows[-1]['end_layer']==end:
            continue
        use=z[subset]<=end
        pieces={}
        masks={'left':use&(x[subset]<0),'right':use&(x[subset]>=0),'union':use}
        for name,mask in masks.items():
            layer=w[np.repeat(mask,4)]
            pieces[name]=information(layer,u,slope,biased)
        c=[pieces[name]['completion_slope'] for name in ('left','right','union')]
        # Unequal-time CAR subspaces need not be orthogonal across the seam.
        # Also measure a commuting partition defined by first normalizing the
        # complete joined receiver, then assigning canonical modes by their labels.
        union=w[np.repeat(use,4)]
        q_union,_=normalized_receiver(union)
        left=np.repeat(x[subset[use]]<0,4)
        q_left,_=normalized_receiver(union[left])
        q_right,_=normalized_receiver(union[~left])
        cross_overlap=float(np.linalg.norm(q_left@q_right.conj().T,ord=2))
        cl=information(q_union[left],u,slope,biased,True)['completion_slope']
        cr=information(q_union[~left],u,slope,biased,True)['completion_slope']
        rows.append(dict(end_layer=int(end),end_time=float(beta*(end-start)*a),pieces=pieces,
                         separate_patch_join_residual=float(c[2]-c[1]-c[0]),
                         separate_patch_car_overlap=cross_overlap,
                         joined_canonical_left_slope=cl,joined_canonical_right_slope=cr,
                         joined_canonical_mutual_information_slope=float(c[2]-cl-cr)))
    return rows


def optical_readout(coords,uniform,texture,u,biased,time):
    """Four calibrated test packets, using the addition-plus-removal (retarded) probe."""
    size=len(np.unique(coords[:,0]))
    a=LENGTH/size
    pos=coords*a
    spin=eigh(-ALPHA[2])[1][:,-1]
    points=np.array([[-.9,0],[.9,0],[0,-.9],[0,.9]])
    packets=[]
    for x0,y0 in points:
        envelope=np.exp(-((pos[:,0]-x0)**2+(pos[:,1]-y0)**2+(pos[:,2]+.6)**2)/(4*.65**2))
        seed=(envelope*np.exp(1j*np.pi*pos[:,2]/(3*a)))[:,None]*spin
        posm=u[:,len(u)//2:]
        v=posm@(posm.conj().T@seed.ravel())
        packets.append(v/np.linalg.norm(v))
    beams=np.stack(packets,axis=1)
    def area(v,phase):
        dens=(abs(v.reshape(len(pos),4,4))**2).sum(axis=1)
        xy=pos[:,:2].T@dens
        arms=np.column_stack([xy[:,1]-xy[:,0],xy[:,3]-xy[:,2]])
        coordinate=float(np.linalg.det(arms))
        if not texture.nnz:
            return coordinate,coordinate
        center=np.mean(xy,axis=1)
        nodes,weights=np.polynomial.legendre.leggauss(8)
        density=0.
        for i,wi in zip(nodes,weights):
            for j,wj in zip(nodes,weights):
                x=(center+arms@np.array([i,j])/2)[0]
                mid=x+a*PORT[:,0]/2
                x2=2*(LENGTH/(2*np.pi))**2*(1-np.cos(2*np.pi*mid/LENGTH))
                rods=1/(1+.18*np.tanh(.37*x2/.36)*np.cos(phase))
                cov=PORT.T@(np.diag(rods)-np.outer(rods,rods)/rods.sum())/2
                density+=wi*wj*np.sqrt(np.linalg.det((cov@cov.T)[:2,:2]))/4
        return coordinate,coordinate*density
    area0,proper0=area(beams,0.)
    bare=drive(beams,time,uniform,texture)
    ratios=[]
    proper_ratios=[]
    forbidden=[]
    split_error=[]
    for occ in biased:
        holes=occ@(occ.conj().T@beams)
        empty=beams-holes
        forbidden.append(float(np.linalg.norm(holes)))
        # Independently propagate the occupied and unoccupied Green amplitudes.
        both=drive(np.column_stack([empty,holes]),time,uniform,texture)
        response=both[:,:4]+both[:,4:]
        split_error.append(float(np.max(abs(response-bare))))
        coordinate,proper=area(response,time)
        ratios.append(coordinate/area0)
        proper_ratios.append(proper/proper0)
    return dict(lattice_axial_time=time,coordinate_area0=area0,
                proper_area0=proper0,relative_center_area_flat_or_tex=area(bare,time)[0]/area0,
                relative_center_area_biased=ratios,
                relative_priced_area_biased=proper_ratios,
                area_slope=float((ratios[1]-ratios[0])/(2*STEP)),
                proper_area_slope=float((proper_ratios[1]-proper_ratios[0])/(2*STEP)),
                occupied_amplitudes=forbidden,retarded_identity_error=max(split_error))


def run(n,curved):
    coords,uniform,texture=native(n)
    if not curved:
        texture=csr_matrix(texture.shape,dtype=complex)
    # Clock is held at phase zero during the ground-state preparation.
    en,u,slope,biased,energies=prepare((uniform+texture).toarray(),coords)
    rows=[]
    for beta in (0.,.8):
        rows.append(dict(beta=beta,cuts=read_patches(n,coords,uniform,texture,u,slope,biased,beta)))
    errs=[abs(piece['completion_slope']-piece['finite_step']) for group in rows
          for cut in group['cuts'] for piece in cut['pieces'].values()]
    assert max(errs)<2e-5
    optical=optical_readout(coords,uniform,texture,u,biased,np.pi/6)
    common_time=rows[1]['cuts'][0]['end_time']
    same_time=optical_readout(coords,uniform,texture,u,biased,common_time)
    assert optical['retarded_identity_error']<1e-10
    return dict(n=n,sites=len(coords),spacing=LENGTH/n,curved_clock=curved,
                gap_to_fermi=float(en[len(en)//2]),original_energy_slacks=energies,
                max_entropy_slope_check=max(errs),receivers=rows,retarded_optics=optical,
                retarded_optics_at_middle_cap_time=same_time)


if __name__=='__main__':
    with threadpool_limits(1):
        rows=[]
        for n,curve in ((8,False),(8,True),(12,True)):
            r=run(n,curve)
            print(n,curve,r['max_entropy_slope_check'],r['retarded_optics'],flush=True)
            rows.append(r)
        Path(__file__).with_name('patches.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
