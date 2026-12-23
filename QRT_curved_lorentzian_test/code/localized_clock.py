"""A localized, coherently summed transverse Wilson packet and a local Ramsey detector."""
from concurrent.futures import ThreadPoolExecutor
from math import comb
from pathlib import Path
import argparse
import json

import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits

import curved_packet as slab


ROOT = Path(__file__).resolve().parents[1]
BOX = np.pi * slab.L
CENTER_YZ = np.array([-10., 4.])
MODES_YZ = np.array([12, -4])
P0 = np.r_[slab.PMOVE[0], 2*np.pi*MODES_YZ/BOX]
TIMES = np.linspace(0, slab.T, 17)


def assemble(n, radius, amp, backend):
    a = 2*np.pi*slab.L/n
    x = a*(np.arange(n)-n//2)
    ids = np.array([(i,j) for i in range(-radius,radius+1) for j in range(-radius,radius+1)])
    envelope = np.array([comb(2*radius,i+radius)*comb(2*radius,j+radius) for i,j in ids],float)
    envelope /= np.linalg.norm(envelope)
    envelope = envelope*np.exp(-2j*np.pi/BOX*(ids@CENTER_YZ))
    modes_x = np.arange(-144,145)
    stored_n = n if backend == 'direct' else len(modes_x)
    psi = np.empty((2,len(TIMES),len(ids),stored_n,4),complex)
    diagnostics = []

    def fibre(q):
        p = P0.copy()
        p[1:] += 2*np.pi*ids[q]/BOX
        if backend == 'direct':
            zero,beta,_ = slab.operators(x,a,p,amp)
        for branch,m in enumerate((slab.MASS-slab.SPLIT/2,slab.MASS+slab.SPLIT/2)):
            if backend == 'continuum':
                import localized_continuum as continuum
                initial = continuum.initial_state(x,p,m,amp,3.5)
                coeff,diag = continuum.evolve(x,p,amp,m,initial,TIMES,cutoff=144)
                diagnostics.append(diag)
                psi[branch,:,q] = envelope[q]*coeff
                continue
            initial = slab.initial(x,a,p,m,amp,3.5)
            if backend == 'direct':
                op = -1j*(zero+m*beta)
                out = expm_multiply(op,initial,start=0,stop=slab.T,num=len(TIMES),traceA=0.)
            else:
                from packet_fourier import evolve
                out,diag = evolve(x,a,p,amp,m,initial,TIMES,cutoff=144)
                diagnostics.append(diag)
            field = out.reshape(len(TIMES),n,4)
            if backend == 'fourier':
                field = np.fft.fft(field,axis=1,norm='ortho')[:,modes_x%n]
            psi[branch,:,q] = envelope[q]*field

    with ThreadPoolExecutor(max_workers=1 if n>16384 else 3) as pool:
        list(pool.map(fibre,range(len(ids))))
    return x,a,ids,psi,diagnostics


def on_sites(w,n):
    if w.shape[2]==n:
        return w
    cutoff = (w.shape[2]-1)//2
    buf = np.zeros((2,w.shape[1],n,4),complex)
    buf[:,:,np.arange(-cutoff,cutoff+1)%n] = w
    return np.fft.ifft(buf,axis=2,norm='ortho')


def gram(w, weights):
    rows = [(branch * weights[None,:,None]).reshape(len(branch),-1) for branch in w]
    return (rows[0].conj()@rows[0].T+rows[1].conj()@rows[1].T)/2,rows[0].conj()@rows[1].T


def transverse_marginal(c, ids, axis, nodes):
    diffs = ids[None,:,axis]-ids[:,None,axis]
    same = ids[None,:,1-axis] == ids[:,None,1-axis]
    marginal = np.zeros(len(nodes),dtype=complex)
    for d in np.unique(diffs):
        marginal += c[same & (diffs==d)].sum()*np.exp(2j*np.pi*d*nodes/BOX)
    np.testing.assert_allclose(marginal.imag,0,atol=3e-13)
    return marginal.real/len(nodes)


def gate_matrix(ids, grids, center, degree):
    g = np.ones((len(ids),len(ids)),dtype=complex)
    for axis in range(2):
        nodes = grids[axis]
        weights = np.cos(np.pi*(nodes-center[axis])/BOX)**(2*degree)
        phase = np.exp(2j*np.pi*np.outer(nodes,ids[:,axis])/BOX)
        g *= (phase.conj().T@(weights[:,None]*phase))/len(nodes)
    return g


def check_site_sum():
    rng = np.random.default_rng(510)
    ids = np.array([(i,j) for i in range(-2,3) for j in range(-2,3)])
    nodes = (np.arange(32)-15.5)*BOX/32
    w = rng.normal(size=(2,len(ids),1,4))+1j*rng.normal(size=(2,len(ids),1,4))
    density,cross = gram(w,np.ones(1))
    gate = gate_matrix(ids,[nodes,nodes],CENTER_YZ,4)
    points = np.stack(np.meshgrid(nodes,nodes,indexing='ij'),axis=-1)
    basis = np.exp(2j*np.pi*(points@ids.T)/BOX)/len(nodes)
    fields = np.einsum('ijm,bms->bijs',basis,w[:,:,0,:])
    brute_density = np.sum(np.abs(fields)**2,axis=(0,3))/2
    brute_cross = np.sum(fields[0].conj()*fields[1],axis=-1)
    aperture = np.prod(np.cos(np.pi*(points-CENTER_YZ)/BOX)**8,axis=-1)
    np.testing.assert_allclose(brute_density.sum(axis=1),transverse_marginal(density,ids,0,nodes))
    np.testing.assert_allclose(np.sum(brute_cross*aperture),np.sum(cross*gate))


def observe(w, x, a, ids, detect):
    # All native BCC sites have x,y,z of equal integer parity.
    # The x ring has n stations. Every transverse parity plane has n/4 stations per side.
    n = len(x)
    transverse_n = n//4
    marginal_x = (np.abs(w)**2).sum(axis=(0,1,3))/2
    np.testing.assert_allclose(marginal_x.sum(),1.,atol=2e-10)
    cx = x@marginal_x
    rms_x = np.sqrt((x-cx)**2@marginal_x)
    transverse = []
    for parity in range(2):
        nodes = (np.arange(transverse_n)-transverse_n//2)*2*a+parity*a
        density,_ = gram(w[:,:,parity::2], np.ones(n//2))
        marginals = [transverse_marginal(density,ids,j,nodes) for j in range(2)]
        transverse.append((nodes,marginals))
    stats = []
    for j in range(2):
        norm = sum(ms[j].sum() for _,ms in transverse)
        np.testing.assert_allclose(norm,1.,atol=2e-10)
        center = sum(nodes@ms[j] for nodes,ms in transverse)/norm
        var = sum((nodes-center)**2@ms[j] for nodes,ms in transverse)/norm
        edge = sum(ms[j][abs(nodes)>.45*BOX].sum() for nodes,ms in transverse)
        trig = sum(np.exp(2j*np.pi*nodes/BOX)@ms[j] for nodes,ms in transverse)
        stats.append((center,np.sqrt(var),edge,np.angle(trig)*BOX/(2*np.pi)))
    cyz,rms_yz,edge_yz,circular = np.asarray(stats).T
    out = dict(center=np.r_[cx,cyz],width=np.r_[rms_x,rms_yz],
               edge=np.r_[marginal_x[abs(x)>.45*n*a].sum(),edge_yz],circular=np.r_[cx,circular])
    if detect:
        for degree in (4,9):
            z = 0j
            retained = 0.
            for parity,(nodes,_) in enumerate(transverse):
                ix = slice(parity,None,2)
                aperture_x = np.exp(-.25*((x[ix]-cx)/14)**2)
                dens,cross = gram(w[:,:,ix],aperture_x)
                weighted = gate_matrix(ids,[nodes,nodes],cyz,degree)
                z += np.sum(weighted*cross)
                retained += np.sum(weighted*dens).real
            out[degree] = (z,retained)
    return out


def rate(centers, times, amp):
    v = CubicSpline(times,centers,axis=0)(times,1)
    v2 = np.einsum('ij,ij->i',v,v)
    factor2 = 1-v2/slab.hopping(centers[:,0],amp)**2
    assert min(factor2)>0
    return simpson(np.sqrt(factor2),x=times)/slab.T


def run(n, radius, amp, backend):
    x,a,ids,psi,diagnostics = assemble(n,radius,amp,backend)
    obs = [observe(on_sites(psi[:,i],n),x,a,ids,i in (0,len(TIMES)-1)) for i in range(len(TIMES))]
    centers = np.array([row['center'] for row in obs])
    circular = np.array([row['circular'] for row in obs])
    drift = centers[-1]-centers[0]
    pred,target_rate = slab.ray(TIMES,slab.MASS,P0,amp)
    data = dict(n=n,spacing=0. if backend=='continuum' else a,readout_x_spacing=a,
                transverse_period=BOX,transverse_sites_per_parity_per_axis=n//4,
                transverse_mode_offsets=ids.tolist(),launch_momentum=P0.tolist(),duration=slab.T,
                branch_masses=[slab.MASS-slab.SPLIT/2,slab.MASS+slab.SPLIT/2],amp=amp,solver=backend,
                time=TIMES.tolist(),centers=centers.tolist(),circular_centers=circular.tolist(),
                rms_xyz_initial=obs[0]['width'].tolist(),rms_xyz_final=obs[-1]['width'].tolist(),
                drift_xyz=drift.tolist(),drift_over_initial_rms_radius=np.linalg.norm(drift)/np.linalg.norm(obs[0]['width']),
                max_outer10pct_boundary_marginal=np.max([row['edge'] for row in obs],axis=0).tolist(),
                max_norm_error=float(np.max(np.abs(np.sum(np.abs(psi)**2,axis=(2,3,4))-1))),
                metric_rate_measured_trajectory=rate(centers,TIMES,amp),
                metric_rate_from_half_the_times=rate(centers[::2],TIMES[::2],amp),
                metric_rate_circular_trajectory=rate(circular,TIMES,amp),
                constant_unit_rods_rate=rate(centers,TIMES,0.),
                metric_rate_center_ray=target_rate,
                ray_endpoint_displacement_error=(drift-pred[-1]+pred[0]).tolist())
    if diagnostics:
        data['fourier_checks']={key:max(row[key] for row in diagnostics) for key in diagnostics[0]}
    assert slab.SPLIT*slab.T < np.pi
    for d in (4,9):
        z0,r0=obs[0][d]
        z1,r1=obs[-1][d]
        data['detector_'+str(d)] = dict(rate=-np.angle(z1*z0.conjugate())/(slab.T*slab.SPLIT),
                   retained_initial=r0,retained_final=r1,visibility_final=abs(z1)/r1)
    return data


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,default=1024)
    parser.add_argument('--radius',type=int,default=2)
    parser.add_argument('--amp',type=float,default=.30)
    parser.add_argument('--backend',choices=['direct','fourier','continuum'],default='direct')
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        check_site_sum()
        record=run(args.n,args.radius,args.amp,args.backend)
    tag=f'{args.n}_{args.radius}_{args.amp}_{args.backend}'
    dest=ROOT/'results'/('localized_'+tag+'.json')
    dest.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n',encoding='utf8')
    print(tag,record['detector_4'],record['metric_rate_measured_trajectory'],flush=True)
