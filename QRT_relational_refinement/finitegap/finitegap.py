"""Finite latch contributions to the charge-subtracted native energy response."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


def frames():
    eye = np.eye(4)
    closed = np.diag([0., 1.])
    flip = np.array([[0., 1.], [1., 0.]])
    a = np.kron(closed, np.eye(2))
    b = np.kron(np.eye(2), closed)
    bare = .35*a + .55*b - .4*np.kron(flip, np.eye(2)) - .3*np.kron(np.eye(2), flip)
    gain = (eye + .3*b) @ (eye + .4*a)
    energy = (eye + .3*b) @ (.70*eye + .4*a)
    e0, u0 = eigh(bare)
    e1, u1 = eigh(bare + energy)
    u0[:, 0] *= np.sign(u0[0, 0])
    u1[:, 0] *= np.sign(u1[0, 0])
    # A particle has moved from the first site to the second.
    empty = u0.T @ u1[:, 0]
    occupied = u1.T @ u0[:, 0]
    vertex = (np.outer(u0.T @ gain @ u1[:, 0], occupied) +
              np.outer(empty, u1.T @ gain @ u0[:, 0])) / 2
    d0, d1 = e0-e0[0], e1-e1[0]
    total = d0[:, None]+d1
    total[0, 0] = np.inf
    # Middle site starts empty or occupied in the consecutive two-bond path.
    midempty = np.sum(vertex[0, 1:]**2/d1[1:])
    midocc = np.sum(vertex[1:, 0]**2/d0[1:])
    asym = (midempty - midocc)/2
    double = np.sum((vertex[1:, 1:] * (d0[1:, None] - d1[None, 1:]))**2 /
                    (4 * total[1:, 1:]**3))
    n0 = u0.T @ a @ u0[:, 0]
    n1 = u1.T @ a @ u1[:, 0]
    rod_matrix = (np.sum(n0[1:]*vertex[1:, 0]/d0[1:]) +
                  np.sum(n1[1:]*vertex[0, 1:]/d1[1:]))
    source_asym = -np.sum(vertex**2*(d0[:, None]-d1)/(2*total**2))
    return dict(mu=e1[0]-e0[0], J=vertex[0, 0], p0=n0[0], p1=n1[0],
                bright_gap=min(d0[1],d1[1]), path_empty=midempty, path_occupied=midocc,
                path_asym=asym, same_bond=np.sum(vertex**2/total),
                energy_gradient_asym=source_asym, double_excitation=double,
                high_rod_matrix=rod_matrix, dlogJ=-2*rod_matrix/vertex[0,0])


def local_terms(co):
    """Exact four-site half-filled native ring with orientation product minus one."""
    masks = [mask for mask in range(16) if mask.bit_count()==2]
    dim = 256*len(masks)
    hopping, onsite, rod, matter = [], [], [], []
    for site in range(4):
        hopping.append(np.zeros((dim,dim)))
        onsite.append(np.zeros((dim,dim)))
        rod.append(np.empty(dim))
        matter.append(np.empty(dim))
    for sector, mask in enumerate(masks):
        occ = [(mask >> i) & 1 for i in range(4)]
        for config in range(256):
            idx = sector*256 + config
            spatial = [(config>>(2*i))&1 for i in range(4)]
            clock = [(config>>(2*i+1))&1 for i in range(4)]
            gain = [(1+.4*a)*(1+.3*b) for a,b in zip(spatial,clock)]
            for i,(a,b) in enumerate(zip(spatial,clock)):
                rod[i][idx] = a
                matter[i][idx] = occ[i]
                onsite[i][idx,idx] = .35*a+.55*b+((1+.3*b)*(.70+.4*a)-co['mu'])*occ[i]
                onsite[i][idx,sector*256+(config^(1<<(2*i)))] = -.4
                onsite[i][idx,sector*256+(config^(1<<(2*i+1)))] = -.3
                j=(i+1)%4
                if occ[i]!=occ[j]:
                    moved=mask^((1<<i)|(1<<j))
                    sign=(-1)**sum(occ[min(i,j)+1:max(i,j)]) * (-1 if j==0 else 1)
                    hopping[i][idx,256*masks.index(moved)+config] = -sign*(gain[i]+gain[j])/2
    return onsite, hopping, rod, matter


def fast_weights(co, k2, bond, t):
    # Ring and cube have all incident nearest-neighbor correlations equal up to their signs.
    interference=k2/2 + bond**2*k2**2
    single=t*t*.5*(co['path_empty']+co['path_occupied'])*interference
    double=2*t*t*co['double_excitation']*k2*(.5+2*bond*bond)
    mixed=t*bond*k2*co['high_rod_matrix']
    return single,double,mixed


def decoded_vacuum_map():
    closed=np.diag([0.,1.])
    eye=np.eye(2)
    flip=np.array([[0.,1.],[1.,0.]])
    a,b=np.kron(closed,eye),np.kron(eye,closed)
    bare=.35*a+.55*b-.4*np.kron(flip,eye)-.3*np.kron(eye,flip)
    e=(np.eye(4)+.3*b) @ (.7*np.eye(4)+.4*a)
    u=eigh(bare)[1][:,0]
    w=eigh(bare+e)[1][:,0]
    u*=np.sign(u[0])
    w*=np.sign(w[0])
    d=w-u
    unitary=np.eye(8)
    unitary[4:,4:]-=2*np.outer(d,d)/(d@d)
    masks=[mask for mask in range(16) if mask.bit_count()==2]
    positions=[]
    for mask in masks:
        for word in range(256):
            positions.append(tuple(4*((mask>>i)&1)+2*((word>>(2*i))&1)+((word>>(2*i+1))&1)
                                   for i in range(4)))
    return tuple(np.array(positions).T),unitary


def actual_replicas(state, mapping):
    positions,unitary=mapping
    tensor=np.zeros((8,)*4)
    tensor[positions]=state/np.linalg.norm(state)
    for i in range(4):
        tensor=np.moveaxis(np.tensordot(unitary,tensor,axes=(1,i)),0,i)
    rows=[]
    def spectra(array, axes):
        remaining=[k for k in range(array.ndim) if k not in axes]
        dims=np.prod([array.shape[k] for k in axes])
        matrix=array.transpose(axes+remaining).reshape(dims,-1)
        sv=np.linalg.svd(matrix,compute_uv=False)
        weights=sv**2
        positive=weights>1e-18
        return -np.dot(weights[positive],np.log(weights[positive])), np.dot(weights,weights)
    for count in (1,2,3):
        full,pfull=spectra(tensor,list(range(count)))
        reduced,preduced=spectra(tensor.reshape((2,4)*4),list(range(0,2*count,2)))
        rows.append(dict(sites=count,full=full,matter=reduced,excess=full-reduced,
                         purity_ratio=pfull/preduced))
    return rows


def square_test(co):
    onsite,hopping,rod,matter=local_terms(co)
    h0=sum(onsite)
    kinetic=sum(hopping)
    out=[]
    map_vac=decoded_vacuum_map()
    bond=np.sqrt(2)/4
    for t in (.001,.004,.0125,.025,.05):
        energies,vectors=eigh(h0+t*kinetic,driver='evd')
        ground=vectors[:,0]
        excitations=vectors[:,1:]
        split=5  # Six zero-latch states, including the ground state.
        de=energies[1:]-energies[0]
        for q in (np.pi/2,np.pi):
            f=np.cos(np.arange(4)*q)
            psi_energy=sum(f[i]*(onsite[i]@ground) for i in range(4))
            psi_energy+=t*sum((f[i]+f[(i+1)%4])/2*(hopping[i]@ground) for i in range(4))
            # Charge subtraction includes the uniform q^2 band correction at its node.
            psi_number=sum(weight*op for weight,op in zip(f,matter))*ground
            psi_energy-=2*co['path_asym']*t*t*psi_number
            psi_rod=sum(weight*op for weight,op in zip(f,rod))*ground
            a=excitations.T@psi_rod
            e=excitations.T@psi_energy
            e2=2*e*e/de/(f@f)
            ae=2*a*e/de/(f@f)
            k2=4*np.sin(q/2)**2
            single,double,mixed=fast_weights(co,k2,bond,t)
            # For the flat |h|=sqrt(2) antiperiodic square the reference
            # kinetic energy has zero occupied-empty matrix elements.
            momenta=2*np.pi*(np.arange(4)+.5)/4
            x=-2*np.cos(momenta)
            y=-2*np.cos(momenta+q)
            nn=np.mean(np.where(x*y<0,1.,0.))/(2*np.sqrt(2))
            e_odd=-t*t*(2*co['path_asym']+co['energy_gradient_asym']*k2)
            low_mixed=(co['p1']-co['p0'])*e_odd*nn/(t*co['J'])
            replicas=actual_replicas(ground,map_vac)
            direction=-excitations@(e/de)
            step=.0002
            minus=actual_replicas(ground-step*direction,map_vac)
            plus=actual_replicas(ground+step*direction,map_vac)
            for row,left,right in zip(replicas,minus,plus):
                row['excess_slope']=(right['excess']-left['excess'])/(2*step)
            out.append(dict(t=t,k=float(q),upper_gap=energies[6]-energies[5],
                            energy_low=e2[:split].sum(),energy_high=e2[split:].sum(),
                            mixed_low=ae[:split].sum(),mixed_high=ae[split:].sum(),
                            high_energy_prediction=single+double,high_mixed_prediction=mixed,
                            low_mixed_prediction=low_mixed,
                            high_energy_ratio=e2[split:].sum()/(single+double),
                            actual_regional_sewing=replicas))
    return out


def cubic_data(co):
    output=[]
    t=.001
    for length in (32,64,128):
        momenta=2*np.pi*(np.arange(length)+.5)/length
        cy=np.cos(momenta)[:,None]
        cz=np.cos(momenta)[None,:]
        bond=sum(np.sum(np.sqrt(np.cos(k)**2+cy**2+cz**2)) for k in momenta)/(6*length**3)
        for mode in (1,2,4,8):
            q=2*np.pi*mode/length
            nn=ee=asym=0.0
            for p in momenta:
                cx,dx=np.cos(p),np.cos(p+q)
                x=np.sqrt(cx*cx+cy*cy+cz*cz)
                y=np.sqrt(dx*dx+cy*cy+cz*cz)
                overlap=(1-(cx*dx+cy*cy+cz*cz)/(x*y))/2
                norm=overlap/(2*(x+y))
                nn+=np.sum(norm)
                ee+=np.sum(norm*(y-x)**2)
                asym+=np.sum(norm*(2*x)*(2*y))
            nn,ee,asym=np.array([nn,ee,asym])/length**3
            k2=4*np.sin(q/2)**2
            single,double,high_mixed=fast_weights(co,k2,bond,t)
            low_ee=t*co['J']*ee
            # Exact first nonzero mixed coefficient in a finite box. Sources and
            # readouts both use half the bond and the same original onsite energy.
            particle_hole_odd=-(co['p1']-co['p0'])*t/co['J']*(
              co['path_asym']*asym+co['energy_gradient_asym']*k2*nn)
            rod_dressing=co['dlogJ']*low_ee
            mixed=particle_hole_odd+rod_dressing+high_mixed
            output.append(dict(length=length,mode=mode,k=q,khat_squared=k2,bond_correlation=bond,
                               energy_dirac=low_ee,energy_high_single=single,
                               energy_high_double=double,high_over_dirac=(single+double)/low_ee,
                               mixed_high=high_mixed,mixed_odd=particle_hole_odd,
                               mixed_dressing=rod_dressing,mixed_sum=mixed))
    return output


def planar_profile(co, length):
    # The dispersion and axial overlap are even and pi-periodic transversely.
    # Half of the longitudinal grid suffices since both cosines change sign.
    p = 2*np.pi*(np.arange(length//2)+.5)/length
    c = np.cos(p)[:,None,None]
    c2 = c[:length//4,0,0]**2
    transverse = c2[:,None]+c2[None,:]
    a = np.sqrt(c*c+transverse)
    bond = np.mean(a)/6
    modes = 2*np.pi*np.arange(length//2+1)/length
    khat = 4*np.sin(modes/2)**2
    ee, nn, uu = np.zeros((3,len(modes)))
    for index,q in enumerate(modes[1:],1):
        d = np.cos(p+q)[:,None,None]
        b = np.sqrt(d*d+transverse)
        # Stable expression for 1-dot near coincident external momenta.
        gap = a*b + c*d+transverse
        overlap = transverse*(c-d)**2/(2*a*b*gap)
        weight = overlap/(2*(a+b))
        ee[index] = np.mean(weight*(b-a)**2)
        nn[index] = np.mean(weight)
        uu[index] = np.mean(4*a*b*weight)
    sum_rule = max(abs(ee+uu-bond*khat/2))
    assert sum_rule < 1e-12
    position = np.arange(length)
    def bump(center,radius):
        u = (position-center)/radius
        inside = abs(u)<1
        profile = np.zeros(length)
        profile[inside] = np.exp(-u[inside]**2/(1-u[inside]**2))
        return profile
    jump = co['p1']-co['p0']
    c_odd, d_odd, j = co['path_asym'],co['energy_gradient_asym'],co['J']
    conversion = -(2-(co['p0']+co['p1'])/2)
    coefficient = co['dlogJ']+jump*(c_odd-5*d_odd)/(j*j)
    mixed = bond*co['high_rod_matrix']*khat + j*co['dlogJ']*ee-jump/j*(c_odd*uu+d_odd*khat*nn)
    # Keep the nearest image distant while smoothing away intervalley oscillations.
    rows=[]
    for scale in sorted(set([length/16,8,12]) if length>=128 else [length/16,8]):
        source, receiver = bump(length/4,scale), bump(length/4+3*scale,scale)
        receiver /= receiver.sum()
        def observe(kernel):
            return receiver @ np.fft.irfft(kernel*np.fft.rfft(source),n=length)
        energy = observe(ee)
        ratio = observe(mixed)/(j*energy)
        rows.append(dict(length=length,radius=scale,separation=3*scale,sum_rule_error=sum_rule,
                    contact_leakage=observe(khat),energy_per_t=j*energy,
                    mixed_per_t=observe(mixed),number_multiplier=observe(khat*nn)/energy,
                    closure_per_energy=ratio,rod_per_energy=ratio/conversion,
                    infrared_closure_per_energy=coefficient,infrared_rod_per_energy=coefficient/conversion))
    return rows


def run():
    co=frames()
    four=square_test(co)
    cube=cubic_data(co)
    assert min(x['upper_gap'] for x in four)>0
    assert max(abs(x['high_energy_ratio']-1) for x in four if x['t']==.001)<.02
    planar=[row for length in (64,128,192,256) for row in planar_profile(co,length)]
    return dict(native=co,half_filled_ring=four,cubic_derivative=cube,separated_slabs=planar)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    with threadpool_limits(limits=1):
        raw=run()
    result=json.dumps(raw,indent=2,allow_nan=False)
    if args.write:
        Path(__file__).with_suffix('.json').write_text(result+'\n',encoding='utf-8')
    print(result)
