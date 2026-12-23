"""Check the separated static stress kernel using the native BCC energy density."""
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre
from threadpoolctl import threadpool_limits


def measure(period,order,distances):
    # Reciprocal primitive cell. Longitudinal antiperiodic and transverse
    # periodic twists reproduce the negative-energy sea of response.py.
    x=(2*np.pi*(np.arange(period)+.5)/period)[:,None,None]
    tr=2*np.pi*(np.arange(period//2)-period//4)/period
    y,z=tr[None,:,None],tr[None,None,:]
    cx,cy,cz=np.cos(x),np.cos(y),np.cos(z)
    hx=-np.sin(x)*cy*cz
    hy=-cx*np.sin(y)*cz
    hz=-cx*cy*np.sin(z)
    mass=.5*(1-cx*cy*cz)
    energy=np.sqrt(hx**2+hy**2+hz**2+mass**2)
    # At even axial separations both transverse Dirac vectors vanish after
    # transverse averaging (the zone-boundary contributions vanish with cos).
    # A periodic primitive cell can have unpaired zone-edge samples. Remove
    # inversion artefacts explicitly by including all four vector components.
    elements=[np.ones_like(energy),hx/energy,hy/energy,hz/energy,mass/energy]
    phases=np.exp(1j*np.outer(distances,x.ravel()))/period
    metric=np.array([1.,-1.,-1.,-1.,-1.])
    total=np.zeros(len(distances))
    tnodes,weights=roots_legendre(order)
    for v,w in zip(tnodes,weights):
        tau=(1+v)/(1-v)
        kernel=np.exp(-tau*energy)
        moments=[]
        for _ in range(3):
            lines=np.stack([(value*kernel).mean(axis=(1,2)) for value in elements],axis=1)
            moments.append(phases@lines)
            kernel=kernel*energy
        c0,c1,c2=moments
        total+=2*w/(1-v)**2*np.real((c0.conj()*c2-c1.conj()*c1)@metric)
    expected=1/(4*np.pi**3)
    cell_volume=4.
    rows=[]
    for d,chi in zip(distances,total):
        test=chi*d**7/cell_volume**2
        rows.append(dict(separation=d,cell_energy_susceptibility=chi,
                         scaled_kernel=test,continuum_prediction=expected,ratio=test/expected))
    return dict(period=period,order=order,rows=rows)


if __name__=="__main__":
    with threadpool_limits(limits=1):
        runs=[measure(n,56,[4,6,8,10,12,16,20,24,28,30,32]) for n in (64,96,128,192)]
    Path(__file__).with_name("stress.json").write_text(json.dumps(runs,indent=2)+"\n",encoding="utf-8")
    print([(r["separation"],r["ratio"]) for r in runs[-1]["rows"]])
