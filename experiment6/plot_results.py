"""Plot saved WP6 controls only; does not rerun experiments or older packages."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE=Path(__file__).resolve().parent
def read(name):return json.loads((BASE/'results'/f'{name}.json').read_text())
def main():
    qa=read('quantitative_obstruction');flow=read('information_flow');walk=read('dirac_continuum')
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axs=plt.subplots(2,2,figsize=(12,8),layout='constrained')
    ax=axs[0,0];r=qa['conditional_resource_bounds']
    ax.loglog([x['epsilon'] for x in r],[x['operator_norm_lower'] for x in r],'o-',color='#245c88')
    ax.set(xlabel='Full state-preservation error ε',ylabel='Lower bound on operator norm',
           title='A. Conditional preparation cost')
    ax.text(.04,.06,'a = ||x|| = 1, vector error = 0.1\nBound only; no saturating family constructed',transform=ax.transAxes,fontsize=9)
    ax.grid(alpha=.2,which='both')
    ax=axs[0,1]
    for name,color in [('shift','#245c88'),('generic','#b34939'),('onsite','#5b8465')]:
        r=flow['closure_controls'][name]
        ax.plot([x['history_length'] for x in r],[x['dimension'] for x in r],'o-',label=name,color=color)
    ax.set(xlabel='History times included',ylabel='Generated algebra dimension',
           title='B. Unrestricted history closure fails',xticks=[1,2,3],yticks=[4,16,32,64])
    ax.legend(frameon=False);ax.grid(alpha=.2)
    ax=axs[1,0];r=walk['continuum'];a=[x['a'] for x in r]
    for key,label,color,style in [
        ('evolution_error','Evolution error','#245c88','o-'),
        ('analytic_evolution_bound','Analytical bound','#777777','--'),
        ('vacuum_projector_error','Vacuum projector error','#5b8465','s-'),
        ('heldout_spinor_covariance_error','Held-out boost error','#b34939','^-')]:
        ax.loglog(a,[x[key] for x in r],style,label=label,color=color)
    ax.set(xlabel='Lattice spacing a (supplied local walk)',ylabel='Operator-norm error / bound',
           title='C. Controlled Dirac continuum')
    ax.legend(frameon=False,fontsize=9);ax.grid(alpha=.2,which='both')
    ax=axs[1,1];r=walk['unequal_velocity_negative_control']
    k=1.1;e=np.sqrt(.7**2+4*k*k);eta=.4
    ep=e*np.cosh(eta)-k*np.sinh(eta);kp=k*np.cosh(eta)-e*np.sinh(eta)
    limit=abs(ep**2-4*kp**2-.7**2)
    ax.plot([x['a'] for x in r],[x['wrong_common_metric_residual'] for x in r],'o-',color='#b34939')
    ax.axhline(limit,color='#777777',ls='--',label='Nonzero continuum limit')
    ax.set(xlabel='Lattice spacing a',ylabel='Mass-shell residual in the wrong common metric',
           title='D. Finite speed does not ensure one metric',ylim=(0,3.8))
    ax.legend(frameon=False,loc='center');ax.grid(alpha=.2)
    fig.suptitle('WP6 — quantitative constraints and discriminating controls',fontsize=15)
    out=BASE/'figures';out.mkdir(exist_ok=True)
    fig.savefig(out/'wp6_controls.png',dpi=180)
    fig.savefig(out/'wp6_controls.svg')
    plt.close(fig)
    print(out/'wp6_controls.png')
if __name__=='__main__':main()
