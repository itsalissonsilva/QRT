"""Mirror-symmetric BCC bond triplets: direct native energy and boost-profile check."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits

from exchange_screen import D, PORT, RHO, entropy, price

HERE=Path(__file__).resolve().parent
MEAN=1.
GAMMA=.6
T_HOP=.03
STEP=.001


def measure(bias,offset):
    onsite=np.array([MEAN-offset,MEAN+offset,MEAN+offset])
    drive=onsite.copy()
    drive[0]-=bias
    exchange=np.zeros((3,3))
    exchange[0,1:]=GAMMA/np.sqrt(2)
    exchange[1:,0]=GAMMA/np.sqrt(2)
    kp=np.diag(drive)-exchange
    kq=np.diag(drive)+exchange
    d,u=eigh(kp)
    root=(u*np.sqrt(d))@u.T
    eig,v=eigh(root@kq@root)
    f=root@v
    g=np.linalg.solve(root,v)
    q=(f/np.sqrt(eig))@f.T/2
    p=(g*np.sqrt(eig))@g.T/2
    occ=(np.diag(q+p)-1)/2
    # Measure all three native endpoint energies (half interaction at each end).
    interaction=GAMMA/np.sqrt(2)*(q[0,1:]-p[0,1:])
    energy=onsite*occ
    energy[0]+=interaction.sum()/2
    energy[1:]+=interaction/2
    width=D@q[:2,:2]@D
    entropy_tip=entropy(np.sqrt(q[1,1]*p[1,1])-.5)
    return energy, width, entropy_tip, occ[0]


def run(offset,shape):
    centers=np.arange(-32,33)
    z=centers/28
    def bump(c,w):
        return np.maximum(0.,1-((z-c)/w)**2)**5
    if shape=="single":
        f=np.outer(bump(-.08,.6),[1,.8,-.1,.32])
    else:
        f=np.outer(bump(-.30,.32),[-.4,.6,.2,-.21])+np.outer(bump(.35,.41),[.22,-.3,.85,.04])
    base_energy,u0,s0,n0=measure(0.,offset)
    hprime=np.log1p(2/n0)
    kappa=np.sqrt(n0*(n0+1))
    uprime=.75+(2*n0+1)/(2*np.sqrt(2)*kappa)
    eta=2*RHO*u0*hprime/uprime
    v0=T_HOP*u0
    def observables(s):
        local=np.zeros(len(z))
        u=np.empty_like(f)
        entropy_ends=np.empty_like(f)
        n=np.empty_like(f)
        for i in range(len(z)):
            for j in range(4):
                energy,u[i,j],entropy_ends[i,j],n[i,j]=measure(s*f[i,j],offset)
                e=energy-base_energy
                local[i]+=e[0]
                if i>0: local[i-1]+=e[1]
                if i+1<len(z): local[i+1]+=e[2]
        rows=[]
        for cut in range(2,len(z)-3):
            cut_z=centers[cut]+.5
            j=(u[cut]+u[cut+1])/(2*u0)
            screen=price(j)[:2,:2]
            area=np.sqrt(np.linalg.det(screen))
            c=-RHO*np.sum(entropy_ends[cut]+entropy_ends[cut+1]-2*s0)
            boost=2*np.pi/v0*RHO*np.dot(np.maximum(centers-cut_z,0),local)
            rows.append([c,area,boost])
        return np.array(rows),local,n
    def centered(step):
        positive=observables(step)
        negative=observables(-step)
        return [(p-m)/(2*step) for p,m in zip(positive,negative)]
    coarse=centered(STEP)
    fine=centered(STEP/2)
    profiles,energy,n=[(4*f-b)/3 for f,b in zip(fine,coarse)]
    c,area,boost=profiles.T
    redistributed=offset/2*np.diff(n.sum(axis=1),n=2)
    predicted_ratio=np.pi*offset/(v0*hprime)
    assert max(abs(c-eta*area))<1e-7
    assert max(abs(energy[1:-1]-redistributed))<1e-8
    assert max(abs(boost+predicted_ratio*c))<1e-5
    return dict(source=shape,charge_offset=offset,central_occupation=n0,arm_variance=u0,
                velocity=v0,eta=eta,clock_to_modular_ratio=predicted_ratio,
                cuts=(centers[2:-3]+.5).tolist(),completion=c.tolist(),priced_area=area.tolist(),
                independent_boost=boost.tolist(),original_energy_by_station=energy.tolist(),
                max_profile_area_error=max(abs(c-eta*area)),
                max_native_quadrupole_error=max(abs(energy[1:-1]-redistributed)),
                max_boost_profile_error=max(abs(boost+predicted_ratio*c)))


if __name__=="__main__":
    with threadpool_limits(limits=1):
        out=[run(w,f) for w in (.15,.3) for f in ("single","double")]
    (HERE/"trimer_clock.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    for r in out:
        print(r["source"],r["charge_offset"],r["eta"],r["clock_to_modular_ratio"],
              r["max_profile_area_error"],r["max_boost_profile_error"])
