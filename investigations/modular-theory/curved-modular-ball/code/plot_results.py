"""Plot independently calculated lapses, modular comparisons, and cut controls."""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from threadpoolctl import threadpool_limits

from geometry import geometry_field


ROOT = Path(__file__).resolve().parents[1]
RESULTS=ROOT/'results'


def read(name):
    return json.loads((RESULTS/name).read_text(encoding='utf-8'))


def plot():
    summary = read('comparison.json'); rows=summary['cases']
    shape = read('shape_response.json')['cases']
    blue,red,green,gray='#186d8b','#a54829','#28806b','#57646c'
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','legend.frameon':False})
    fig,axes=plt.subplots(2,2,figsize=(10.5,7.2),layout='constrained')
    field=geometry_field(32,4,.30)
    s=np.linspace(0,1,81)
    ax=axes[0,0]
    for theta,label,color in [(0,'Along the hopping gradient axis',blue),(np.pi/2,'Transverse to that axis',red)]:
        x,u=field.coordinates(s,np.full_like(s,theta))
        pts=4*1.3*np.column_stack((x,u,np.zeros_like(x)))
        _,w=field.evaluate(pts)
        ax.plot(s,(w/4-(1-s*s)/2)*100,label=label,c=color)
    ax.axhline(0,color=gray,ls=':',lw=.9);ax.set(xlabel=r'Proper radius $r/\ell$',ylabel=r'$(w-w_{\rm flat})/\ell$  (%)',title='Curvature correction to the trace lapse')
    ax.legend(fontsize=8.4)
    ax=axes[0,1]
    for a,fieldname,label,color,marker in [(0.,'trace_prediction','Flat control',gray,'o'),(.3,'trace_prediction',r'Curved, $\lambda=2/\ell$',red,'s'),(.3,'unit_slope_prediction','Curved, unit mean boundary slope',blue,'^')]:
        records=sorted([r for r in rows.values() if r['A']==a and r['T']==r['P'] and r['periods_x']==1],key=lambda r:r['P'])
        ax.plot([r['P'] for r in records],[100*r['main'][fieldname] for r in records],marker=marker,c=color,label=label)
    ax.set(title='Modular operator on 16 smooth probes',xlabel='Longitudinal sites per period',ylabel='Projected relative error (%)',xticks=[24,32,40,48]);ax.legend(fontsize=8.3)
    ax=axes[1,0]
    vals=[-.30,-.15,.15,.30];x=np.arange(len(vals))
    for i,(k,label,c) in enumerate([('vacuum_fixed_cut','Change the vacuum',green),('cut_fixed_vacuum','Change the boundary sites',blue),('total','Change both',red)]):
        ax.bar(x+(i-1)*.23,[100*shape[str(a)]['relative_norms'][k] for a in vals],width=.22,label=label,color=c)
    ax.set(title='Vacuum and boundary contributions',xlabel='Hopping amplitude $A$   (32-site period)',ylabel='Change / flat probe norm (%)',xticks=x,xticklabels=[f'{v:+.2f}' for v in vals]);ax.legend(fontsize=8.1)
    ax=axes[1,1]
    signed=[read(n)['slopes']['0.01']['1e-12']['symmetric'] for n in ('radius_average.json','radius_average_P40.json')]
    ix=np.arange(len(signed))
    for offset,k,what,label,c in [(-.23,'fixed_lambda','observed_norm','Vacuum modular response',green),
            (0,'fixed_lambda','predicted_norm','Fixed-source trace prediction',red),
            (.23,'unit_slope','predicted_norm','Unit-slope trace prediction',blue)]:
        ax.bar(ix+offset,[r[k][what] for r in signed],width=.22,label=label,color=c)
    ax.set(title='Leading response averaged over ball radii',xlabel='Longitudinal sites per period',ylabel='Probe matrix norm per unit $A$',xticks=ix,xticklabels=['32','40']);ax.legend(fontsize=8.0,loc='upper right');ax.margins(y=.28)
    fig.savefig(RESULTS/'curved_modular_ball.png',dpi=175,facecolor='white');plt.close(fig)


if __name__=='__main__':
    with threadpool_limits(limits=1):
        plot()
