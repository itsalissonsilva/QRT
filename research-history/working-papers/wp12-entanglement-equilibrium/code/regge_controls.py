"""Supplementary finite-difference, Crofton, topology and plotting controls."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from regge_ball import (initial_mesh,refine,topology,fixed_volume,rnc_lengths,
    spaceform_lengths,radial_weights,observables,PAIRS)

ROOT=Path(__file__).resolve().parents[1]
def run():
    data=ROOT/'data'; figs=ROOT/'figures';figs.mkdir(exist_ok=True)
    rows=json.loads((data/'regge_balls.json').read_text())
    linear=json.loads((data/'regge_linear_response.json').read_text())
    pts,tets=initial_mesh()
    for _ in range(2):pts,tets=refine(pts,tets)
    top=topology(tets)
    base=fixed_volume(pts,tets,top,1,lambda r:spaceform_lengths(pts,top['edges'],r,0))
    top['weights']=radial_weights(pts,top,base['radius'])
    steps=[]
    for eps in (1e-4,2e-4,4e-4):
        vs=[fixed_volume(pts,tets,top,1,lambda r:rnc_lengths(pts,top['edges'],r,sgn*eps,(2,2,2),1)) for sgn in (-1,1)]
        steps.append(dict(epsilon=eps,dA=(vs[1]['area']-vs[0]['area'])/(2*eps),
            dQ=(vs[1]['qint']-vs[0]['qint'])/(2*eps),
            dQweighted=(vs[1]['qweighted']-vs[0]['qweighted'])/(2*eps)))
    # Independent directional quadrature of V1, with no dihedral input.
    # Spherical Fibonacci equal-area rule. V1=2 average directional width in R3.
    n=100000; z=1-2*(np.arange(n)+.5)/n; ph=np.arange(n)*np.pi*(3-np.sqrt(5))
    dirs=np.column_stack([np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z])
    crofton=[]
    for index in np.linspace(0,len(tets)-1,8,dtype=int):
        pp=pts[tets[index]]
        tt=np.array([[0,1,2,3]])
        tp=topology(tt); L=np.linalg.norm(pp[tp['edges'][:,0]]-pp[tp['edges'][:,1]],axis=1)
        exact=observables(tt,tp,L)['alternating']
        proj=pp@dirs.T; estimate=2*np.mean(proj.max(axis=0)-proj.min(axis=0))
        crofton.append(dict(tetrahedron=int(index),V1_dihedral=exact,V1_directional=float(estimate),
                            relative_error=float((estimate-exact)/exact)))
    # Zero local curvature, global topological obstruction to a wire metric.
    x=np.arange(4)/4; d=np.abs(x[:,None]-x[None,:]);d=np.minimum(d,1-d)
    lhs=d[0,2]**2+d[1,3]**2;rhs=d[0,1]**2+d[1,2]**2+d[2,3]**2+d[3,0]**2
    controls=dict(step_sensitivity=steps,crofton_local_valuation=crofton,
        flat_torus_four_point=dict(distance_matrix=d.tolist(),lhs=float(lhs),rhs=float(rhs),
                                   violation=float(lhs-rhs),local_sectional_curvature=0),
        scope='Geometry-supplied V1 quadrature; not independent quantum spectral evaluation')
    assert max(abs(v['relative_error']) for v in crofton)<1e-4
    assert abs(steps[0]['dA']-steps[-1]['dA'])<1e-5
    assert lhs>rhs
    (data/'regge_controls.json').write_text(json.dumps(controls,indent=2)+'\n')
    last=max(v['level'] for v in rows)
    selected=[v for v in rows if v['k']==.01]
    summary=dict(max_level=last,max_tetrahedra=max(v['n_tets'] for v in rows),
        max_identity_error=max(abs(v['identity_error']) for v in rows),
        max_fixed_volume_error=max(abs(v['volume']-v['volume_target']) for v in rows),
        min_quality=min(v['min_quality'] for v in rows),
        constant_positive=[{k:v[k] for k in ('level','n_tets','max_edge','curvature_relative_error','relative_residual','weighted_residual','delta_area')} for v in selected],
        finest_linear=[v for v in linear if v['level']==last],
        scope='Supplied geometry, numerical convergence evidence, no microscopic equilibrium')
    (data/'regge_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    fig,ax=plt.subplots(1,2,figsize=(11,4.2),constrained_layout=True)
    h=np.array([v['max_edge'] for v in selected])
    ax[0].loglog(h,[abs(v['curvature_relative_error']) for v in selected],'o-',label='Interior curvature error')
    ax[0].loglog(h,[abs(v['relative_residual']) for v in selected],'s-',label='Unweighted bridge residual')
    ax[0].loglog(h,[abs(v['weighted_residual']/v['delta_area']) for v in selected],'^-',label='Weighted bridge residual')
    ax[0].set(xlabel='Maximum edge length',ylabel='Relative error',title='Supplied ball, sectional curvature 0.01')
    ax[0].legend(fontsize=8);ax[0].grid(alpha=.2)
    fine=[v for v in linear if v['level']==last and v['model']=='nonconstant']
    ell=np.array([v['ell'] for v in fine])
    ax[1].plot(ell,[v['residual']/v['ell']**4 for v in fine],'o-',label='Unweighted measured')
    ax[1].plot(ell,[v['continuum_residual']/v['ell']**4 for v in fine],'--',label='Unweighted continuum correction')
    ax[1].plot(ell,[v['weighted_residual']/v['ell']**4 for v in fine],'^-',label='Weighted measured (limit 0)')
    ax[1].set(xlabel='Reference radius',ylabel='First-variation residual / radius^4',title='Nonconstant curvature; finest mesh')
    ax[1].legend(fontsize=8);ax[1].grid(alpha=.2)
    fig.suptitle('WP12 geometric calibration — no quantum spectral input',fontsize=12)
    fig.savefig(figs/'regge_bridge_convergence.png',dpi=180)
    fig.savefig(figs/'regge_bridge_convergence.pdf')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':run()
