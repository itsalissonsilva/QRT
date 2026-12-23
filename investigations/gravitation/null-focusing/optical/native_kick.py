"""Exact initial transverse momentum transfer for parallel BCC spinor packets."""
import json
from pathlib import Path
import numpy as np

from run_optics import PORT, WILSON


I2=np.eye(2)
PAULI=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ALPHA=np.stack([np.kron(PAULI[0],s) for s in PAULI])
BETA=np.kron(PAULI[2],I2)
PZ=32.
L=6.


def gain(x, h):
    # The texture tapers smoothly near the periodic seam; all packets lie near zero.
    periodic_x2=2*(L/(2*np.pi))**2*(1-np.cos(2*np.pi*x/L))
    return 1+.18*np.tanh(h*periodic_x2/.36)


def native(psi, x, a, h):
    Hpsi=np.zeros_like(psi)
    for e in PORT.astype(int):
        fwd=(1j*np.einsum('i,ijk->jk',e,ALPHA)-WILSON*BETA)/(8*a)
        jp=gain(x+a*e[0]/2,h)[:,None]
        jm=gain(x-a*e[0]/2,h)[:,None]
        Hpsi+=jp*(np.roll(psi,-e[0],axis=0)@fwd.T)*np.exp(1j*a*e[2]*PZ)
        Hpsi+=jm*(np.roll(psi,e[0],axis=0)@fwd.conj())*np.exp(-1j*a*e[2]*PZ)
        Hpsi+=(jp+jm)*(psi@BETA.T)*WILSON/(8*a)
    return Hpsi


def run(N, width, h, delta):
    a=L/N
    x=np.arange(N)*a-L/2
    k=2*np.pi*np.fft.fftfreq(N,a)
    phases=a*(k[:,None]*PORT[:,0]+PZ*PORT[:,2])
    d=-np.sin(phases)@PORT/(4*a)
    w=WILSON*np.sum(2*np.sin(phases/2)**2,axis=1)/(4*a)
    ham=np.einsum('ni,ijk->njk',d,ALPHA)+w[:,None,None]*BETA
    en=np.sqrt(np.sum(d*d,axis=1)+w*w)
    proj=(np.eye(4)+ham/en[:,None,None])/2
    seed=np.linalg.eigh(ham[0])[1][:,2:]
    readings=[]
    for center in (-delta,delta):
        psi0=np.exp(-.25*((x-center)/width)**2)
        flat_energy=[]; kick=[]; location=[]; spin_leak=[]; energy_check=[]
        for s in seed.T:
            pk=(proj@s)*np.fft.fft(psi0)[:,None]
            psi=np.fft.ifft(pk,axis=0)
            norm=np.linalg.norm(psi)
            psi/=norm; pk/=norm
            ppsi=np.fft.ifft(k[:,None]*pk,axis=0)
            bcc=native(psi,x,a,h)
            zero=native(psi,x,a,0.)
            energy=np.vdot(psi,zero).real
            flat_energy.append(energy)
            kick.append(2*np.vdot(ppsi,-1j*bcc).real)
            location.append(np.sum(x[:,None]*np.abs(psi)**2))
            spin_leak.append(np.linalg.norm(pk-np.einsum('nij,nj->ni',proj,pk))**2/N)
            energy_check.append(abs(energy-np.sum(en[:,None]*np.abs(pk)**2)/N))
        readings.append(dict(x=float(np.mean(location)),energy=float(np.mean(flat_energy)),
                             force=float(np.mean(kick)),max_neg_weight=max(spin_leak),
                             max_flat_energy_error=max(energy_check)))
    measured=-(readings[1]['force']-readings[0]['force'])/(
        (readings[1]['x']-readings[0]['x'])*np.mean([v['energy'] for v in readings]))
    # Log determinant tomography from the independently calibrated four direct-star prices.
    def log_gain_at(loc):
        r=1/gain(loc+a*PORT[:,0]/2,h)
        p=PORT.T@(np.diag(r)-np.outer(r,r)/sum(r))
        return -np.linalg.slogdet(p@p.T/4)[1]/6
    baseline=.001
    rod=(log_gain_at(baseline)-2*log_gain_at(0)+log_gain_at(-baseline))/baseline**2
    return dict(N=N,spacing=a,width=width,delta=delta,h=h,readings=readings,
                native_force_curvature=measured,star_curvature=rod,difference=measured-rod)


if __name__=='__main__':
    results=[run(n,s,h,d) for h in (0.,.37,-.14)
             for n,s,d in ((192,.22,.03),(384,.12,.02),(768,.07,.014),
                           (1536,.045,.008),(1536,.045,.004))]
    assert max(x['max_flat_energy_error'] for z in results for x in z['readings'])<1.e-10
    assert max(abs(x['native_force_curvature']) for x in results if x['h']==0)<1.e-10
    assert max(abs(z['difference']) for z in results if z['N']==1536)<.002
    Path(__file__).with_name('native_kick_data.json').write_text(json.dumps(results,indent=2)+'\n')
    for z in results:
        if z['h']!=0: print(z['h'],z['N'],z['native_force_curvature'],z['star_curvature'])
