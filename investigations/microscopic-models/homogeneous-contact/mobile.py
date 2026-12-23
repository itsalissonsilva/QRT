"""A separate mobile-link realization. Uniform nearest-neighbour hopping."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from itertools import product
import json
import numpy as np
from scattering import network, diagnostics

decay = 1/np.sqrt(2)
calibrated = np.sqrt(3/5)


def slope(g):
    return np.arctan(2*decay*g/((1-decay**2)*np.sqrt(1+g*g)))/np.pi


def packet(time,g,boost=0.,imbalance=0.):
    # Periodic chain large enough that the packet does not reach the seam.
    size = 1 << int(np.ceil(np.log2(8*time*np.hypot(1,g)+512)))
    x = np.arange(size)
    x[size//2:] -= size
    psi = decay**np.abs(x)*np.exp(1j*boost*x)*(x <= 0)
    psi /= np.linalg.norm(psi)
    k = 2*np.pi*np.fft.fftfreq(size)
    src = np.fft.fft(psi)
    results = []
    for i,j in product((0,1),repeat=2):
        shift = g*(1-i-j)+imbalance*(j-i)
        energy = -2*np.cos(k)+2*shift*np.sin(k)
        out = np.fft.ifft(np.exp(-1j*time*energy)*src)
        assert abs(np.vdot(out,out)-1)<1.e-10
        results.append(float(np.sum(abs(out[x>0])**2)))
    return np.array(results)


def run():
    rows = []
    for g in (.2,.5,calibrated,1.,2.):
        d = slope(g)
        expected = np.array([.5+d,.5,.5,.5-d])
        eta = 2*np.sqrt(3)*(.5+d/2)**3*np.log(3)/d
        check = network(expected,eta)
        assert check['joint_rank']==6 and check['relative_error']<1.e-7
        propagated = packet(7000.,g)
        mismatch = np.max(abs(propagated-expected))
        assert mismatch < .0003
        rows.append(dict(g=float(g),slope=float(d),eta=float(eta),theory=expected.tolist(),
                         time_7000=propagated.tolist(),propagation_error=float(mismatch),
                         network_limit=check))
    assert abs(slope(calibrated)-1/3)<1.e-14
    sequence = [dict(time=t,**diagnostics(packet(t,calibrated))) for t in (25,250,2500,25000,100000)]
    assert sequence[-1]['max_error']<2.e-5
    moved = diagnostics(packet(3500.,calibrated,boost=.2))
    split = diagnostics(packet(3500.,calibrated,imbalance=.1))
    assert abs(moved['chi'])>.01
    assert abs(split['probabilities'][1]-split['probabilities'][2])>.01
    return dict(sweep=rows,convergence=sequence,directed_launch=moved,unequal_couplings=split)


if __name__=='__main__':
    path=Path(__file__).with_name('mobile_results.json')
    data=run()
    if '--verify' in sys.argv:
        def check(a,b):
            if isinstance(a,dict):
                assert a.keys()==b.keys()
                for k in a:
                    check(a[k],b[k])
            elif isinstance(a,list):
                assert len(a)==len(b)
                for x,y in zip(a,b):
                    check(x,y)
            else:
                np.testing.assert_allclose(a,b,atol=1.e-8,rtol=1.e-6)
        check(data,json.loads(path.read_text(encoding='utf-8')))
        print('Verified dispersive evolution, five coupling strengths, network and two controls.')
    else:
        path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
        for row in data['sweep']:
            print(row['g'], row['slope'], row['eta'],row['propagation_error'])
        print(data['convergence'][-1],data['directed_launch'],data['unequal_couplings'])
