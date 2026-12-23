"""Publication figure from the archived meter and propagation runs."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from compare_measured_metric import RESULTS, all_beams, measured_metric, predict_ray, read, scalar_curvature


def main():
    rods = read('curved_rods.json')
    tomography = read('local_tomography.json')
    beams = all_beams()
    compared = read('measured_metric_comparison.json')['runs']
    L, amp = tomography['scale'], tomography['amplitude']
    matched = tomography['matched_packet_runs']
    metric = measured_metric(matched[max(matched,key=int)])
    colors = {'blue':'#126D93', 'brown':'#AD4C28', 'green':'#317A5B', 'gray':'#555D63'}
    plt.rcParams.update({'font.size':10, 'axes.spines.top':False,'axes.spines.right':False,
                         'axes.titlesize':12,'axes.titleweight':'bold','legend.frameon':False})
    fig, axes = plt.subplots(2, 2, figsize=(10.4,7.3),layout='constrained')
    ax = axes[0,0]
    u = np.linspace(-1.7,1.7,201)
    theory = -4*(1+amp*np.sin(u))*amp*np.sin(u)-6*amp**2*np.cos(u)**2
    ax.axhline(0, color='#cccccc',lw=.8)
    ax.plot(u,theory,c=colors['gray'],label='Continuum prediction')
    up = u[::10]
    ax.scatter(up,[scalar_curvature(metric,v*L)*L**2 for v in up],s=22,color=colors['blue'],label='From local rod tensors')
    ax.set(title='Intrinsic curvature',xlabel='Position  $x/L$',ylabel='Scalar curvature  $R L^2$')
    ax.legend()

    ax = axes[0,1]
    run = max((r for k,r in beams.items() if k.startswith('massless_')), key=lambda r:r['n'])
    pos = np.array(run['position']); t = np.array(run['time']); p = np.array(run['launch_momentum'])
    predicted = predict_ray(metric,pos[0],p,0.,t)
    transverse = p[1:]/np.linalg.norm(p[1:])
    flat = pos[0]+t[:,None]*p/np.linalg.norm(p)
    for trajectory,kw in ((flat,dict(c=colors['gray'],ls=':',label='Fixed unit rods')),
                           (predicted,dict(c=colors['brown'],label='Ray from local rods')),
                           (pos[np.linspace(0,len(pos)-1,14,dtype=int)],dict(c=colors['blue'],ls='none',marker='o',ms=4,label='Lattice beam'))):
        ax.plot(trajectory[:,0],trajectory[:,1:] @ transverse,**kw)
    ax.set(title='Oblique massless propagation', xlabel='Longitudinal position  $x$',ylabel='Transverse displacement')
    ax.legend()

    ax = axes[1,0]
    widths = rods['continuum']
    ax.plot([0,-1,0],[0,1,2],color=colors['brown'],lw=2.4,label=f"Via negative $x$   {widths['price_minus']:.3f} L")
    ax.plot([0,1,0],[0,1,2],color=colors['blue'],lw=2.4,label=f"Via positive $x$    {widths['price_plus']:.3f} L")
    ax.scatter([0,0],[0,2],color='#29343B',s=22,zorder=5)
    ax.set(title='Two routes to the same station',xlabel='Station coordinate  $x/L$   ($z=x$)',ylabel='Station coordinate  $y/L$',ylim=(-.12,2.15),xlim=(-1.2,1.95))
    ax.legend(loc='lower right',fontsize=8.4)

    ax = axes[1,1]
    keys = sorted((k for k in compared if k.startswith('massive_') and len(beams[k]['time'])==257),key=lambda k:beams[k]['n'])
    idx = np.arange(len(keys)); a = [beams[k]['spacing'] for k in keys]
    for field,label,color,marker in [('measured_rate','Local Ramsey reading',colors['blue'],'o'),
            ('rod_proper_time_fraction','Proper time from local rods',colors['brown'],'s'),
            ('alternate_flat_proper_time','Proper time from fixed unit rods',colors['gray'],'^')]:
        values = [compared[k][field] for k in keys]
        ax.plot(idx,values,marker=marker,c=color,ls=':' if field=='alternate_flat_proper_time' else '-',ms=4.2,label=label)
    ax.set_xticks(idx, [f'{v:.3f}' for v in a]); ax.set(title='Moving quantum clock',xlabel='Lattice spacing  $a$  (decreasing)',ylabel='Clock rate / rest rate')
    ax.legend(fontsize=8.7)
    fig.savefig(RESULTS/'curved_metric_test.png',dpi=180,facecolor='white'); plt.close(fig)


if __name__ == '__main__':
    main()
