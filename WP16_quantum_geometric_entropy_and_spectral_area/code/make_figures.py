"""Make scientific WP16 figures exclusively from saved experiment outputs."""
from pathlib import Path
import hashlib
import json
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT=Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))


def main():
    spectral=read('spectral_geometry.json')
    counting=read('counting_statistics.json')['nonlattice_smoothing']
    hub=read('equilibrium_thermal_spectral_hub.json')
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                         'pdf.fonttype':42,'ps.fonttype':42})
    fig,axs=plt.subplots(1,3,figsize=(15,4.4),layout='constrained')
    colors=['#006c8b','#d47720']
    for row,color in zip(spectral['models'][:2],colors):
        a,b,c=row['edges'];x=(a*a+b*b-c*c)/(2*a);y=math.sqrt(b*b-x*x)
        points=np.array([[0,0],[a,0],[x,y],[0,0]])
        axs[0].plot(points[:,0],points[:,1],'-o',lw=2,color=color,
                    label=f"p₁={row['p'][0]:.0f}; area={row['area']:.3f}")
    axs[0].set(aspect='equal',xlabel='Reconstructed length (ξ=1)',ylabel='Reconstructed length (ξ=1)',
               title='A  Same service units, different shape')
    axs[0].set_ylim(-.08,2.4)
    axs[0].legend(loc='upper left',fontsize=9)
    rows=counting['rows'];x=[r['A'] for r in rows]
    axs[1].plot(x,[r['shell_entropy_per_mean_area_derivative'] for r in rows],'-o',
                color=colors[0],label='Physical smooth-shell dS/d⟨A⟩')
    axs[1].plot(x,[r['entropy_derivative'] for r in rows],'--s',color=colors[1],
                label='Resolved log-count derivative')
    axs[1].axhline(counting['eta'],color='#484848',ls=':',label=f"Count exponent η={counting['eta']:.6f}")
    axs[1].set(xscale='log',xlabel='Shell center A (fixed width 4)',ylabel='Entropy slope / area',
               title='B  Disjoint ordered-patch ensemble')
    axs[1].set_xticks(x,[str(v) for v in x]);axs[1].legend(fontsize=8,loc='best')
    paths=hub['integrable_paths'];ratios=[p['single_path_ratio_dS_over_dA'] for p in paths]
    axs[2].bar(['r direction\n(1, 0, −1)','r direction\n(0, 1, −1)'],ratios,color=colors,width=.55)
    for i,value in enumerate(ratios):axs[2].text(i,value+.25,f'{value:.4f}',ha='center')
    eta=hub['area_quotient']['best_eta_diagnostic_only']
    axs[2].axhline(eta,color='#484848',ls=':',label=f'Best full-domain fit: {eta:.4f}')
    axs[2].set(ylim=(0,max(ratios)*1.22),ylabel='Controller dS / service dA',
               title='C  Two admissible paths disagree')
    axs[2].legend(fontsize=8,loc='lower center')
    residual=100*hub['area_quotient']['relative_HS_residual']
    fig.suptitle(f'WP16: calibrated area, restricted counting law, and {residual:.2f}% full-gradient mismatch',fontsize=13)
    out=ROOT/'figures';out.mkdir(exist_ok=True)
    for ext in ('png','pdf'):fig.savefig(out/f'wp16_results.{ext}',dpi=180)
    plt.close(fig)
    sources=['spectral_geometry.json','counting_statistics.json','equilibrium_thermal_spectral_hub.json']
    provenance={'figure':'figures/wp16_results','sources':[
        {'path':'data/'+name,'sha256':hashlib.sha256((ROOT/'data'/name).read_bytes()).hexdigest()}
        for name in sources],
        'scope':'Panel A and C use the same hub model. Panel B is its distinct disjoint-patch statistical realization. No connected boundary or gravity claim.',
        'outputs':['figures/wp16_results.png','figures/wp16_results.pdf']}
    (ROOT/'data'/'figure_manifest.json').write_text(json.dumps(provenance,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'figures':provenance['outputs'],'source_count':len(sources)}))


if __name__=='__main__':main()
