"""Publication-style diagnostics, with separate models labelled explicitly."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

ROOT=Path(__file__).resolve().parents[1]


def main():
    weights=json.loads((ROOT/'data'/'weight_reconstruction.json').read_text(encoding='utf-8'))
    continuum=json.loads((ROOT/'data'/'modular_continuum.json').read_text(encoding='utf-8'))
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':150})
    fig,axes=plt.subplots(2,2,figsize=(11.5,8),layout='constrained')
    x=np.linspace(0,1,200)
    chain=[r for r in weights['runs'] if r['model']=='chain' and r['state']=='vacuum']
    ax=axes[0,0]
    ax.plot(x,(1-x*x)/2,'k--',lw=2,label='Continuum comparison')
    for row in (chain[0],chain[-1]):
        a=row['coefficients'];ax.plot(x,a[0]+a[1]*x*x+a[2]*x**4,label=f"Vacuum, {row['sites']} sites")
    thermal=next(r for r in weights['runs'] if r['model']=='chain' and r['state'].startswith('thermal'))
    a=thermal['coefficients'];ax.plot(x,a[0]+a[1]*x*x+a[2]*x**4,label='Same H, thermal, 16 sites',color='#b75628')
    ax.set(xlabel=r'$r/\ell$',ylabel=r'Estimated $w/\ell$',title='A. Chain: independently fitted lapse')
    ax.legend(fontsize=8)
    ax=axes[0,1]
    n=[r['sites'] for r in chain]
    ax.semilogy(n,[r['heldout_response_relative_error'] for r in chain],'o-',label='Held-out low-energy responses')
    ax.semilogy(n,[r['full_matrix_relative_error'] for r in chain],'s-',label='Full modular matrix')
    ax.set(xlabel='Interval sites',ylabel='Relative error',title='B. Chain: scope of the successful fit',xticks=n)
    ax.legend(fontsize=8)
    ax=axes[1,0]
    rows=[r for r in weights['runs'] if r['model']=='wilson_dirac_ball' and r['state']=='vacuum']
    therm=[r for r in weights['runs'] if r['model']=='wilson_dirac_ball' and r['state']=='thermal_beta2']
    ns=np.arange(len(rows))
    ax.bar(ns-.18,[r['adjoint_3d_relative_rms'] for r in rows],width=.36,label='Vacuum')
    ax.bar(ns+.18,[r['adjoint_3d_relative_rms'] for r in therm],width=.36,label='Same H, thermal',color='#b75628')
    ax.set(xticks=ns,xticklabels=[r['sites'] for r in rows],xlabel='3D regional sites',ylabel='Relative RMS adjoint defect',title='C. Coarse 3D network: certification fails')
    ax.legend(fontsize=8)
    ax=axes[1,1]
    ns=[r['n'] for r in continuum['rows']]
    for key,label in [('covariance_defect','Modular covariance'),('cocycle_defect','Modular product'),('derived_translation_defect','Derived translation')]:
        ax.loglog(ns,[max(z[key] for z in r['relation_rows']) for r in continuum['rows']],'o-',label=label)
    ax.set(xlabel='Rapidity grid points',ylabel='Maximum packet error',title='D. Separate supplied continuum reference',xticks=ns)
    ax.set_xticklabels([str(n) for n in ns])
    ax.xaxis.set_minor_locator(NullLocator())
    ax.legend(fontsize=8)
    fig.suptitle('WP13: operational reconstruction and its limits',fontsize=15)
    out=ROOT/'figures';out.mkdir(exist_ok=True)
    fig.savefig(out/'spectral_modular_diagnostics.png',bbox_inches='tight')
    fig.savefig(out/'spectral_modular_diagnostics.pdf',bbox_inches='tight')
    plt.close(fig)
    print('Saved PNG and PDF diagnostics.')


if __name__=='__main__':main()
