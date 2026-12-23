"""Absolute flat entropy and independent axial pressure response of admitted matter modes."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from threadpoolctl import threadpool_limits

from determinant import slab_mode_derivative


HERE=Path(__file__).resolve().parent


def disk_stress(m,mu,cutoff):
    # Use k_z=M tan(theta) to integrate the physical occupied-empty pressure vertex.
    def channel(p):
        transverse_mass=np.hypot(m,p)
        def integrand(theta):
            cosine=np.cos(theta)
            return (np.sin(theta)**2*cosine /
                    (4*transverse_mass**2-mu**2*cosine**2))
        axial=2*quad(integrand,0,np.pi/2,epsabs=2e-13)[0]/(2*np.pi)
        return -2*m*p*axial/(2*np.pi)
    return quad(channel,0,cutoff,epsabs=2e-13)[0]


def disk_slab(m,mu,cutoff,n,length,nodes):
    x,w=roots_legendre(nodes)
    slopes=np.zeros(2)
    for u,weight in zip(x,w):
        p=(u+1)*cutoff/2
        slopes+=weight*cutoff/2*p/(2*np.pi)*slab_mode_derivative(
            p,mu,m,n,length,wilson=0,include_static=True)
    return slopes


def main():
    m,mu,cutoff,length=1.,1.2,4.,20.
    tau=np.array([disk_stress(m,frequency,cutoff) for frequency in (0.,mu)])
    static_analytic=-m*np.log1p((cutoff/m)**2)/(24*np.pi**2)
    assert abs(tau[0]-static_analytic)<1e-13
    rows=[]
    for n in (48,96,192,384):
        derivative=disk_slab(m,mu,cutoff,n,length,14)
        rows.append(dict(axial_sites=n,measured_entropy_derivatives=derivative.tolist(),
                         ratio_to_independent_stress=(derivative/(2*np.pi*tau)).tolist()))
    out=dict(mass=m,shell_mass=mu,material_transverse_cutoff=cutoff,axial_size=length,
             transverse_nodes=14,frequency_order=[0.,mu],ordinary_tau=tau.tolist(),
             eta_full_accepted_band=(-np.pi*m*tau).tolist(),
             predicted_entropy_derivatives=(2*np.pi*tau).tolist(),slab=rows)
    print(json.dumps(out,indent=2))
    (HERE/"aperture.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    with threadpool_limits(1):
        main()
