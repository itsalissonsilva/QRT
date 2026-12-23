"""Scientific summary figure generated only from WP-S data/formulas."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BASE=Path(__file__).resolve().parent
OUT=BASE/'figures'; OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(2,2,figsize=(11.5,8),layout='constrained')
p=np.linspace(.001,.5,400)
for a,col in ((0,'#8d99ae'),(.25,'#e07a5f'),(.5,'#2a9d8f'),(1,'#264653')):
    axs[0,0].plot(p,p**a+(1-p)**a,label=fr'$\alpha={a}$',color=col)
axs[0,0].set(xlabel='Schmidt weight p',ylabel=r'$f_\alpha(\psi_p)$',title='A   Amplitude information survives for 0 < alpha < 1')
axs[0,0].legend(ncol=2,frameon=False)
data=json.loads((BASE/'results/experiment_1.json').read_text())
for window,col in (([1],'#2a9d8f'),([2],'#e07a5f'),([3],'#264653')):
    rows=[r for r in data['rows'] if r['window']==window]
    axs[0,1].plot([r['theta'] for r in rows],[r['f']['0.5'] for r in rows],'o-',color=col,label='Probe '+str(window[0]))
axs[0,1].set(xlabel='Collision angle theta',ylabel=r'$f_{1/2}$',title='B   Evaluations depend on the retained window')
axs[0,1].legend(frameon=False)
geom=json.loads((BASE/'results/experiment_4.json').read_text())
sel=[r for r in geom['single_cut_points'] if (r['n'],r['alpha']) in ((3,.5),(4,.5),(4,1))]
x=np.arange(3)
axs[1,0].bar(x-.18,[r['full_GHZ_price'] for r in sel],.36,color='#2a9d8f',label='Shared-label log price')
axs[1,0].bar(x+.18,[r['independently_reconstructed_V1'] for r in sel],.36,color='#e07a5f',label='Width reconstructed from pairs')
axs[1,0].set(xticks=x,xticklabels=['3 sites, alpha=0.5','4 sites, alpha=0.5','4 sites, alpha=1'],ylabel='Dimensionless value',title='C   A Euclidean pair matrix is insufficient')
axs[1,0].legend(frameon=False,fontsize=9)
d=np.asarray(geom['hellinger']['distances']); j=np.eye(4)-np.ones((4,4))/4
ev,v=np.linalg.eigh(-j@(d*d)@j/2); pts=v[:,-2:]*np.sqrt(ev[-2:])
closed=np.r_[np.arange(4),0]
axs[1,1].plot(pts[closed,0],pts[closed,1],'o-',color='#264653')
for i,(a,b) in enumerate(pts):axs[1,1].annotate(['00','10','11','01'][i],(a,b),xytext=(6,6),textcoords='offset points')
axs[1,1].set_aspect('equal'); axs[1,1].set(xlabel='Reconstructed component 1',ylabel='Reconstructed component 2',title='D   Tester records give auxiliary Hellinger geometry')
axs[1,1].text(.5,-.25,'Same records: total variation violates the spectral four-point bound.',transform=axs[1,1].transAxes,ha='center',fontsize=9)
fig.savefig(OUT/'wps_summary.png',dpi=160)
fig.savefig(OUT/'wps_summary.pdf')
print('Saved scientific summary figure')
