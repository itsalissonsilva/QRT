"""Plot the archived fixed-Hamiltonian pulse readouts at their measured times."""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
BLUE = '#1F6484'
RUST = '#A9472B'
GREEN = '#276C5E'
INK = '#20323C'


def main():
    data = json.loads((ROOT/'results/correlation_pulse.json').read_text(encoding='utf-8'))
    runs = sorted(data['snapshots'], key=lambda r: r['time'])
    t = np.array([r['time'] for r in runs])
    k = int(np.flatnonzero(np.isclose(t, np.pi/2))[0])
    assert runs[k]['max_abs_delta_R'] < 1e-12 and runs[k]['delta_S'] > 0
    q = data['q']
    plus = np.array([r['plus']['central_R'] for r in runs])
    minus = np.array([r['minus']['central_R'] for r in runs])
    delta_s = np.array([r['delta_S'] for r in runs])

    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10.5,'mathtext.fontset':'dejavusans',
                         'axes.edgecolor':'#879298','axes.labelcolor':INK,'text.color':INK,
                         'xtick.color':INK,'ytick.color':INK,'axes.spines.top':False,
                         'axes.spines.right':False,'legend.frameon':False})
    fig, (ar, ae) = plt.subplots(2, 1, figsize=(8.2,6.8), sharex=True,
                                gridspec_kw={'height_ratios':[1.12,1]})
    fig.subplots_adjust(left=.145,right=.965,top=.94,bottom=.14,hspace=.30)
    for ax in (ar,ae):
        ax.set_axisbelow(True)
        ax.grid(axis='y',color='#DDE3E5',lw=.65)
        ax.axvline(np.pi/2,ls=(0,(3,3)),c='#71817F',lw=.95,zorder=1)
        ax.set_xlim(-.10,3.13)
        ax.tick_params(axis='both',length=3.5,pad=5,width=.7)
    ar.axhline(0,c='#869196',lw=.9,zorder=1)
    ar.plot(t,plus,ls=':',lw=1.2,color=BLUE,marker='o',ms=6.8,label=rf'$q=+{q:.2f}$')
    ar.plot(t,minus,ls=':',lw=1.2,color=RUST,marker='s',mfc='none',mew=1.5,ms=7.3,label=rf'$q=-{q:.2f}$')
    ar.set_title('Central Regge curvature',loc='left',fontsize=14,fontweight='semibold',pad=8)
    ar.set_ylabel(r'$R(0,t)$  (lattice units)')
    ar.set_ylim(-.090,.097)
    ar.yaxis.set_major_locator(FixedLocator([-.08,-.04,0,.04,.08]))
    ar.legend(loc='upper left',ncol=2,handlelength=1.9,columnspacing=1.45,borderaxespad=.25)
    ar.annotate('Both spatial rod metrics are flat',xy=(t[k],0),xytext=(t[k]+.11,.057),
                fontsize=9.7,va='center',ha='left',bbox={'boxstyle':'round,pad=.18','fc':'white','ec':'none'},
                arrowprops={'arrowstyle':'-','color':'#71817F','lw':.8,'shrinkA':2,'shrinkB':7})

    ae.plot(t,delta_s,ls=':',lw=1.25,color=GREEN,marker='D',ms=5.8)
    ae.set_title('Entropy difference in the 27-site region',loc='left',fontsize=14,fontweight='semibold',pad=8)
    ae.set_ylabel(r'$S_{\rm reg}(+q)-S_{\rm reg}(-q)$  (nats)')
    ae.set_ylim(-.018,.315)
    ae.yaxis.set_major_locator(FixedLocator([0,.1,.2,.3]))
    ae.annotate(rf'$\Delta S_{{\rm reg}}={delta_s[k]:.4f}$ nats',xy=(t[k],delta_s[k]),
                xytext=(t[k]+.15,.036),fontsize=10,va='center',ha='left',
                bbox={'boxstyle':'round,pad=.18','fc':'white','ec':'none'},
                arrowprops={'arrowstyle':'-','color':GREEN,'lw':.8,'shrinkA':3,'shrinkB':6})
    ae.set_xticks(t,['0','0.5','1',r'$\pi/2$','2','3'])
    ae.set_xlabel('Time after preparation  (oscillator units)',labelpad=10)
    fig.text(.145,.029,'Markers show the six archived readouts. Dotted segments join sampled times.',
             fontsize=9,color='#536269',ha='left')
    fig.savefig(ROOT/'results/correlation_pulse.png',dpi=200,facecolor='white')
    plt.close(fig)


if __name__=='__main__':
    main()
