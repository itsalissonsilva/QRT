"""Independent Gaussian modular response / physical-energy lapse reconstruction.

Units: lattice link a=1, hbar=1. Energy is calibrated by the hopping
Hamiltonian, never defined from the fitted lapse. No eigenvalue clipping.
The 3D network is a supplied Wilson-Dirac calibration, not emergent gravity.
"""
from pathlib import Path
import json
import csv
import numpy as np
import scipy.linalg as la
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def herm(a):
    return (a + a.conj().T) / 2


def modular(c):
    p, u = la.eigh(herm(c))
    if p[0] <= 0 or p[-1] >= 1:
        raise ValueError(f"Unfaithful or insufficient precision: {p[0]}, {p[-1]}")
    k = (u * (np.log1p(-p) - np.log(p))) @ u.conj().T
    return herm(k), float(min(p[0], 1-p[-1]))


def chain(n, beta=None):
    x = np.arange(n) + .5 - n/2
    h = -np.diag(np.ones(n-1), 1) - np.diag(np.ones(n-1), -1)
    if beta is None:
        mp.mp.dps = 80
        cm = mp.matrix(n)
        for i in range(n):
            for j in range(n):
                cm[i,j] = mp.mpf('.5') if i == j else mp.sin(mp.pi*(i-j)/2)/(mp.pi*(i-j))
        p, u = mp.eigsy(cm)
        km = u * mp.diag([mp.log((1-z)/z) for z in p]) * u.T
        c = np.array(cm.tolist(), float)
        k = np.array(km.tolist(), float)
        gap = float(min(p[0], 1-p[n-1]))
    else:
        # Independent thermal covariance of the same infinite-chain H.
        mom = 2*np.pi*(np.arange(16384)+.5)/16384
        occ = 1/(1+np.exp(beta*(-2*np.cos(mom))))
        ds = np.arange(n)[:,None]-np.arange(n)[None,:]
        coeff = np.array([np.mean(occ*np.exp(1j*mom*d)) for d in range(-n+1,n)])
        c = herm(coeff[ds+n-1])
        k,gap = modular(c)
    return dict(c=c,k=k,h=h,x=x[:,None],radius=n/2,velocity=2.,gap=gap,sites=n,
                geometry={'cell_count_volume':float(n),'endpoint_count_area':2.,'state_dependent':False})


def dirac_ball(cut_radius, lattice=24, beta=None):
    s1 = np.array([[0,1],[1,0]],complex)
    s2 = np.array([[0,-1j],[1j,0]],complex)
    s3 = np.diag([1.,-1.])
    alpha = [np.kron(s1,s) for s in (s1,s2,s3)]
    b = np.kron(s3,np.eye(2))
    mom = 2*np.pi*(np.arange(lattice)+.5)/lattice
    mesh = np.meshgrid(mom,mom,mom,indexing='ij')
    hq = sum(np.sin(mesh[d])[...,None,None]*alpha[d] for d in range(3))
    mass = sum(1-np.cos(z) for z in mesh)
    hq += mass[...,None,None]*b
    en = np.sqrt(sum(np.sin(z)**2 for z in mesh)+mass**2)
    factor = np.ones_like(en) if beta is None else np.tanh(beta*en/2)
    cq = .5*(np.eye(4)-hq*(factor/en)[...,None,None])
    cr = np.fft.ifftn(cq,axes=(0,1,2))
    extent = int(np.ceil(cut_radius))
    points = np.array([(i,j,k) for i in range(-extent,extent+1)
                       for j in range(-extent,extent+1)
                       for k in range(-extent,extent+1)
                       if i*i+j*j+k*k < cut_radius**2],int)
    n = len(points)
    c = np.zeros((4*n,4*n),complex)
    h = np.zeros_like(c)
    for i,p in enumerate(points):
        h[4*i:4*i+4,4*i:4*i+4] = 3*b
        for j,q in enumerate(points):
            r = p-q
            c[4*i:4*i+4,4*j:4*j+4] = cr[tuple(r % lattice)]*np.exp(1j*np.pi*np.sum(r)/lattice)
            if np.sum(np.abs(r)) == 1:
                axis = int(np.flatnonzero(r)[0])
                h[4*i:4*i+4,4*j:4*j+4] = -.5*b+.5j*r[axis]*alpha[axis]
    c,h = herm(c),herm(h)
    k,gap = modular(c)
    # Radius from independently counted cells, not adjusted to modular fit.
    radius = (3*n/(4*np.pi))**(1/3)
    pointset={tuple(p) for p in points}
    exposed=sum(tuple(p+sgn*np.eye(3,dtype=int)[axis]) not in pointset
                for p in points for axis in range(3) for sgn in (-1,1))
    return dict(c=c,k=k,h=h,x=np.repeat(points,4,axis=0),radius=radius,
                velocity=1.,gap=gap,sites=n,cut_radius=cut_radius,lattice=lattice,
                geometry={'cell_count_volume':float(n),'exposed_plaquette_area':float(exposed),
                          'state_dependent':False,'curvature':'no operational spectral curvature obtained; supplied embedding held fixed'})


def response_fit(model, dimension, seed=1301, nlow=16):
    c,k,h,x,r,v = [model[z] for z in ('c','k','h','x','radius','velocity')]
    e,u = la.eigh(h)
    nlow = min(nlow,len(e))
    q = u[:,np.argsort(np.abs(e))[:nlow]]
    radial = np.sum(x*x,axis=1)/r**2
    # General radial quartic ansatz; neither endpoint nor normalization imposed.
    fields = [r*np.ones_like(radial),r*radial,r*radial**2]
    basis = [(np.pi/v)*(w[:,None]*h+h*w[None,:]) for w in fields]
    small = [herm(q.conj().T@a@q) for a in basis]
    target = herm(q.conj().T@k@q)
    rng = np.random.default_rng(seed)
    rows,ys = [],[]
    for _ in range(100):
        z = rng.normal(size=(nlow,nlow))+1j*rng.normal(size=(nlow,nlow))
        z = herm(z)
        z /= la.norm(z)
        rows.append([np.trace(a@z).real for a in small])
        ys.append(np.trace(target@z).real)
    rows,ys=np.array(rows),np.array(ys)
    coeff,_,rank,sing = la.lstsq(rows[:60],ys[:60])
    fitted = sum(a*b for a,b in zip(coeff,basis))
    pred = rows@coeff
    theory = np.array([.5,-.5,0.])
    err = la.norm(target-q.conj().T@fitted@q)/la.norm(target)
    train=la.norm(pred[:60]-ys[:60])/la.norm(ys[:60])
    test=la.norm(pred[60:]-ys[60:])/la.norm(ys[60:])
    noisy = ys[:60]+rng.normal(size=60)*.001*np.sqrt(np.mean(ys[:60]**2))
    noisycoeff=la.lstsq(rows[:60],noisy)[0]
    # For w=R(a0+a2*s^2+a4*s^4), in d=3:
    # DR*w eigenvalues: radial=(-4a2-8a4*s^2)/R,
    # tangential=(-4a2-16a4*s^2)/R. Compare to 2/R.
    s=np.linspace(0,1,1001)
    if dimension == 3:
        radial_def=-4*coeff[1]-8*coeff[2]*s*s-2
        tang_def=-4*coeff[1]-16*coeff[2]*s*s-2
        # volume weighted Frobenius RMS relative to ||2I||.
        defect=np.sqrt(np.trapezoid((radial_def**2+2*tang_def**2)*s*s,s)/4)
    else:
        defect=None  # Scalar curvature is identically zero in one dimension.
    # Independent actual tangent: preserve number and physical regional energy.
    hs=np.array([[np.trace(a@b).real for b in (np.eye(len(h)),h)]
                 for a in (np.eye(len(h)),h)])
    rhs=np.array([np.trace(k).real,np.trace(k@h).real])
    lm=la.solve(hs,rhs,assume_a='sym')
    tangent=herm(k-lm[0]*np.eye(len(h))-lm[1]*h)
    tangent/=la.norm(tangent)
    slope=float(np.trace(k@tangent).real)
    # Conservative positivity radius. Actual physical state family C+tX exists.
    safe_t=model['gap']/(4*la.norm(tangent,2))
    return dict(dimension=dimension,sites=model['sites'],modes=len(h),radius=r,geometry=model['geometry'],
                velocity=v,min_faithfulness_gap=model['gap'],low_modes=nlow,
                covariance_convention='C_ij = <c_j dagger c_i>; expectations Tr(h C)',
                velocity_provenance='analytic infrared limit of independently fixed dispersion; checked by separate synthetic process tomography',
                coefficients=coeff.tolist(),theory_coefficients=theory.tolist(),
                coefficient_error=float(la.norm(coeff-theory)),design_rank=int(rank),
                design_singular_values=sing.tolist(),design_condition=float(sing[0]/sing[-1]),
                train_response_relative_error=float(train),heldout_response_relative_error=float(test),
                low_subspace_matrix_relative_error=float(err),
                full_matrix_relative_error=float(la.norm(k-fitted)/la.norm(k)),
                theory_low_subspace_relative_error=float(la.norm(target-sum(z*a for z,a in zip(theory,small)))/la.norm(target)),
                noise_0p1percent_coefficient_change=float(la.norm(noisycoeff-coeff)),
                boundary_value_over_radius=float(sum(coeff)),
                outward_derivative_plus_one=float(2*coeff[1]+4*coeff[2]+1),
                adjoint_3d_relative_rms=defect,
                equilibrium=dict(dV=0.,dSgeom=0.,dSspec=0.,eta_supplied=1.,
                    dN=float(np.trace(tangent).real),dE=float(np.trace(h@tangent).real),
                    dSmatter=slope,dK=slope,residual=slope,positive_safe_step=float(safe_t),
                    precision_scope=('derivative-only float output; positive path exists for the 80-digit exact covariance' if model['gap']<1e-14 else 'finite covariance positivity bound'),
                    justification='all faithful number-conserving Gaussian preparations at fixed regional N,E and fixed link geometry'),
                responses=[dict(index=i,split='train' if i<60 else 'heldout',
                    energy_responses=rows[i].tolist(),modular_response=float(ys[i]),
                    fitted=float(pred[i])) for i in range(100)])


def main():
    DATA.mkdir(exist_ok=True)
    runs=[]
    for n in (8,16,24,32):
        obj=chain(n)
        z=response_fit(obj,1,nlow=min(8,n))
        z.update(model='chain',state='vacuum',n=n)
        runs.append(z)
        print('chain',n,z['coefficients'],z['heldout_response_relative_error'],flush=True)
    z=response_fit(chain(16,beta=2.),1,nlow=8)
    z.update(model='chain',state='thermal_beta2',n=16)
    runs.append(z)
    # Sensitivity checks prompted by the failed 3D fit and its small covariance gap.
    stability=[]
    obj=dirac_ball(3.1,lattice=24)
    base=response_fit(obj,3,nlow=24)
    for low in (12,36):
        z=response_fit(obj,3,nlow=low)
        stability.append({'kind':'low_energy_window','low_modes':low,'coefficients':z['coefficients'],
            'design_rank':z['design_rank'],'design_condition':z['design_condition'],
            'design_singular_values':z['design_singular_values'],
            'identifiable':z['design_rank']==3,
            'coefficient_status':'unique least-squares fit' if z['design_rank']==3 else 'least-norm representative of nonunique fits',
            'heldout_error':z['heldout_response_relative_error'],'adjoint_defect':z['adjoint_3d_relative_rms']})
    rng=np.random.default_rng(1331)
    noise=herm(rng.normal(size=obj['c'].shape)+1j*rng.normal(size=obj['c'].shape))
    noise/=la.norm(noise,2)
    for error in (1e-15,3e-15):
        pert=dict(obj);pert['c']=obj['c']+error*noise
        pert['k'],pert['gap']=modular(pert['c'])
        z=response_fit(pert,3,nlow=24)
        stability.append({'kind':'covariance_roundoff_probe','operator_norm_error':error,
            'coefficient_change':float(la.norm(np.array(z['coefficients'])-base['coefficients'])),
            'modular_matrix_relative_change':float(la.norm(pert['k']-obj['k'])/la.norm(obj['k'])),
            'heldout_error':z['heldout_response_relative_error'],'adjoint_defect':z['adjoint_3d_relative_rms']})
    for cut in (1.8,2.4,3.1):
        for beta in (None,2.):
            obj=dirac_ball(cut,lattice=24,beta=beta)
            z=response_fit(obj,3,nlow=24)
            z.update(model='wilson_dirac_ball',state='vacuum' if beta is None else 'thermal_beta2',cut_radius=cut,lattice=24)
            runs.append(z)
            print('dirac',cut,beta,z['sites'],z['coefficients'],z['heldout_response_relative_error'],flush=True)
    # Finite-box control holds local region and all fitting conventions fixed.
    obj=dirac_ball(2.4,lattice=32)
    z=response_fit(obj,3,nlow=24)
    z.update(model='wilson_dirac_ball',state='vacuum_box_control',cut_radius=2.4,lattice=32)
    runs.append(z)
    assert all(z['design_rank']==3 for z in runs)
    assert all(z['min_faithfulness_gap']>0 for z in runs)
    assert all(abs(z['equilibrium']['dN'])<1e-8 and abs(z['equilibrium']['dE'])<1e-8 for z in runs)
    assert all(z['equilibrium']['residual']>1e-3 for z in runs)
    output={'scope':'synthetic exact Gaussian tomography; fixed supplied network; 3D operational Strassen realization not obtained',
        'no_eigenvalue_clipping':True,'seed':1301,'fit_basis':'R*(a0+a2*(r/R)^2+a4*(r/R)^4)',
        'energy_density':'anticommutator of site projector with independently fixed hopping H, divided by independently calibrated infrared velocity',
        'graph_metric_negative_control':{'square_graph_diagonal_squared_sum':8.,'square_graph_side_squared_sum':4.,'euclidean_CAT0_pass':False},
        'stability_controls':stability,'runs':runs}
    (DATA/'weight_reconstruction.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
    fields=['model','state','sites','radius','coefficient_error','heldout_response_relative_error','full_matrix_relative_error',
            'boundary_value_over_radius','outward_derivative_plus_one','adjoint_3d_relative_rms']
    with (DATA/'weight_reconstruction.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
        for z in runs:writer.writerow({name:z.get(name) for name in fields})
    print(json.dumps({'runs':len(runs),'output':str(DATA/'weight_reconstruction.json')}))


if __name__=='__main__':
    main()
