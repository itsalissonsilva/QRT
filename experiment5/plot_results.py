"""Export a scientific summary figure from saved results; no experiments are rerun."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).parent
def read(name):return json.loads((ROOT/'results'/f'{name}.json').read_text(encoding='utf-8'))

def main():
    plt.rcParams.update({'font.size':10,'axes.titlesize':11,'axes.labelsize':10,
                         'svg.fonttype':'none','savefig.facecolor':'white'})
    fig,axs=plt.subplots(2,2,figsize=(12,8),layout='constrained')
    a=read('algebra_selection')['metastable']['perturbations'][1:]
    axs[0,0].loglog([v['delta'] for v in a],[v['projector_distance'] for v in a],'o-',label='Subspace distance')
    axs[0,0].loglog([v['delta'] for v in a],[v['multiplication_leakage'] for v in a],'s-',label='Basis product leakage')
    axs[0,0].set(title='A  Metastable sector under perturbation',xlabel='Hamiltonian perturbation strength',ylabel='Hilbert–Schmidt / subspace error')
    axs[0,0].legend(frameon=False)
    m=read('modular_selection')['prescribed_continuum_control']
    for width,label,style in [(.6,'Narrow packet','o-'),(1.2,'Broad packet: boundary floor','s-')]:
        rows=[v for v in m if v['width']==width]
        axs[0,1].semilogy([v['n'] for v in rows],[v['packet_lie_relative'] for v in rows],style,label=label)
    rows=[v for v in m if v['width']==.6]
    axs[0,1].semilogy([v['n'] for v in rows],[v['global_lie_relative'] for v in rows],'^-',label='Global operator residual')
    axs[0,1].set(title='B  Supplied affine representation only',xlabel='Fourier grid size',ylabel='Relative Lie residual')
    axs[0,1].legend(frameon=False,fontsize=9)
    g=read('induced_gravity')['coupling_rows']
    rows=[v for v in g if v['regulator']=='sharp' and v['mass']==0 and v['cutoff']==.1]
    xi=[v['xi'] for v in rows]
    axs[1,0].plot(xi,[v['entropy_density_vN'] for v in rows],'s--',label='Ordinary matter entropy / area')
    axs[1,0].plot(xi,[v['action_density'] for v in rows],'-',lw=2,label='Induced action: 1 / (4 G)')
    axs[1,0].plot(xi,[v['generalized_density'] for v in rows],'o',ms=8,fillstyle='none',label='Entropy including contact term')
    axs[1,0].axhline(0,color='.6',lw=.7)
    axs[1,0].set(title='C  Scalar benchmark on supplied geometry',xlabel='Nonminimal coupling ξ',ylabel='Regulated area coefficient')
    axs[1,0].legend(frameon=False,fontsize=9)
    t=read('gaussian_replica')['thermal_determinant'];n=np.array([v['time_slices'] for v in t])
    err=np.array([v['logZ_error'] for v in t])
    axs[1,1].loglog(n,err,'o-',label='Quantum determinant error')
    axs[1,1].loglog(n,err[0]*(n[0]/n)**2,'--',label='Second-order reference')
    axs[1,1].set(title='D  One Gaussian quantum measure',xlabel='Euclidean time slices',ylabel='Absolute log-partition error')
    axs[1,1].legend(frameon=False)
    for ax in axs.flat:ax.grid(alpha=.2,which='both')
    fig.suptitle('WP5 controls: algebra selection, modular obstruction and common-measure replicas',fontsize=14)
    dest=ROOT/'figures';dest.mkdir(exist_ok=True)
    fig.savefig(dest/'wp5_controls.png',dpi=180)
    fig.savefig(dest/'wp5_controls.svg')
    plt.close(fig)
    print(dest/'wp5_controls.png')

if __name__=='__main__':main()
