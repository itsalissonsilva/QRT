"""Independent continuum Dirac packet stress integrated in a round ball."""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.ndimage import map_coordinates,spline_filter
from threadpoolctl import threadpool_limits

from packets import HERE,GAMMA,SPIN


def stress(length,n):
    dx=length/n
    k=2*np.pi*(np.fft.fftfreq(n)*n+.5)/length
    axes=np.meshgrid(k,k,k,indexing="ij",sparse=True)
    energy=np.sqrt(sum(a*a for a in axes))
    envelope=np.exp(-.245**2*((axes[0]-1.75)**2+axes[1]**2+axes[2]**2))
    norm=float(np.sqrt(np.sum(envelope**2)/2))
    density=np.zeros((n,n,n))
    prob=np.zeros_like(density)
    for j in range(4):
        alphas=(GAMMA[:3]@SPIN)[:,j]
        amplitude=envelope*(SPIN[j]-sum(a*v for a,v in zip(axes,alphas))/energy)/(2*norm)
        psi=np.fft.ifftn(amplitude,norm="ortho")
        hpsi=np.fft.ifftn(amplitude*energy,norm="ortho")
        density+=2*(psi.conj()*hpsi).real/dx**3
        prob+=abs(psi)**2/dx**3
    total=np.sum(density)*dx**3
    np.testing.assert_allclose(np.sum(prob)*dx**3,1.,atol=3e-13)
    np.testing.assert_allclose(total,np.sum(envelope**2*energy)/norm**2,atol=2e-12)
    return spline_filter(density,mode="grid-wrap"),total


def integrate(density,step,radius,shift):
    u,weight=leggauss(24)
    mu,v=leggauss(28)
    phi=2*np.pi*np.arange(30)/30
    r=radius*(1+u)/2
    r,t,p=np.meshgrid(r,mu,phi,indexing="ij")
    pol=np.sqrt(1-t*t)
    xyz=np.array([r*t-shift,r*pol*np.cos(p),r*pol*np.sin(p)])/step
    val=map_coordinates(density,xyz,order=3,mode="grid-wrap",prefilter=False)
    dvol=radius/2*weight[:,None,None]*v[None,:,None]*(2*np.pi/len(phi))*r**2
    return 2*np.pi*np.sum(val*dvol*(radius**2-r*r)/(2*radius))


def run():
    with threadpool_limits(limits=1):
        records=[]
        for length,n in [(12,72),(16,112)]:
            density,total=stress(length,n)
            pred=[]
            for rb,scale in [(3.5,5.5),(5.5,5.5),(5.5,7.5),(7.5,7.5),(8.5,8.5)]:
                pred.append(dict(radius=rb,scale=scale,shift_in_sites=[0,2,4,6],
                                 weighted_costs=[integrate(density,length/n,rb/scale,s/scale) for s in (0,2,4,6)]))
            records.append(dict(period_in_reference_radii=length,numerical_grid=n,
                                energy_times_reference_radius=total,predictions=pred))
    return records


if __name__=="__main__":
    result=run()
    print(result[-1],flush=True)
    (HERE/"continuum.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
