"""WP14: modular flow of the ACTUAL finite-region chiral lattice covariance.

The selected checkerboard wire component has spacing h=2a. In each future-
oriented null coordinate its reference fills 0<k<pi. Two flavors duplicate
this calculation; no continuum modular generator is inserted in the matrices.
Run from any directory; writes only data/modular_*.json in this WP14 package.
"""
from pathlib import Path
import json
import time
import numpy as np
import mpmath as mp
from scipy.linalg import matmul_toeplitz
from scipy.special import erf
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parents[1]
GL_X, GL_W = leggauss(12)


def sample_cells(fun, centers, h):
    points=centers[:,None]+h*GL_X[None,:]/2
    return np.sqrt(h)*np.sum(fun(points)*GL_W[None,:],axis=1)/2


def bump(x,c=.5,r=.2,phase=0.):
    z=(x-c)/r
    ans=np.zeros_like(x,dtype=complex)
    mask=abs(z)<1
    ans[mask]=np.exp(-1/(1-z[mask]**2)+1j*phase*x[mask])
    return ans


def mobius(x,t,a=0.,b=1.):
    """Point flow: (g-a)/(b-g)=exp(-2*pi*t)*(x-a)/(b-x)."""
    z=np.exp(-2*np.pi*t)
    den=(b-x)+z*(x-a)
    val=(a*(b-x)+b*z*(x-a))/den
    deriv=z*(b-a)**2/den**2
    return val,deriv


def flowed_smear(fun,t,a=0.,b=1.):
    # Annihilator test functions transform by inverse-point-flow half density.
    def result(x):
        y,jac=mobius(x,-t,a,b)
        return np.sqrt(jac)*fun(y)
    return result


def lattice_spectral_data(indices):
    """High-precision exact infinite-lattice regional C, without clipping.

    C_ij=<c_j^dag c_i>, C_d=i*(1-(-1)^d)/(2*pi*d).
    C=D sine_kernel D*, D_j=exp(i*pi*j/2). Diagonalize the real kernel.
    """
    idx=np.asarray(indices,dtype=int)
    mp.mp.dps=max(90,int(.95*len(idx)+25))
    mat=mp.matrix(len(idx))
    for i in range(len(idx)):
        for j in range(len(idx)):
            d=int(idx[i]-idx[j])
            mat[i,j]=mp.mpf('.5') if d==0 else mp.sin(mp.pi*d/2)/(mp.pi*d)
    vals,vecs=mp.eigsy(mat)
    assert all(0<vals[i]<1 for i in range(len(idx)))
    kval=np.array([float(mp.log((1-vals[i])/vals[i])) for i in range(len(idx))])
    # The logarithms are computed BEFORE float conversion of near-unit eigenvalues.
    realvectors=np.array(vecs.tolist(),dtype=float)
    phases=np.exp(.5j*np.pi*idx)
    vectors=phases[:,None]*realvectors
    return dict(k=kval,v=vectors,
        occupancy_mp=[mp.nstr(vals[i],mp.mp.dps) for i in range(len(idx))],
        minimum_gap=mp.nstr(min(vals[0],1-vals[-1]),30),
        decimal_precision=mp.mp.dps)


def apply_flow(spec,t,vector,mixture=0.):
    if mixture:
        mixed=[(1-mp.mpf(str(mixture)))*mp.mpf(z)+mp.mpf(str(mixture))/2
               for z in spec['occupancy_mp']]
        k=np.array([float(mp.log((1-z)/z)) for z in mixed])
    else:k=spec['k']
    return spec['v']@(np.exp(-1j*t*k)*(spec['v'].conj().T@vector))


def covariance_scaling(h):
    """Independent smooth Gaussian two-point comparison with exact continuum."""
    sigma=.4;momentum=3.
    nside=int(np.ceil(4/h))
    centers=h*np.arange(-nside,nside+1)
    f=lambda x:np.exp(-x*x/(2*sigma*sigma)+1j*momentum*x)/np.sqrt(sigma*np.sqrt(np.pi))
    v=sample_cells(f,centers,h)
    d=np.arange(len(v))
    col=np.zeros(len(v),complex);col[0]=.5
    col[1:]=1j*(1-(-1.)**d[1:])/(2*np.pi*d[1:])
    cv=matmul_toeplitz((col,col.conj()),v,check_finite=False)
    expected=.5*(1+erf(momentum*sigma))
    return dict(h=h,cell_norm_squared=float(np.vdot(v,v).real),
        measured_two_point=float(np.vdot(v,cv).real),
        continuum_two_point=float(expected),
        absolute_error=float(abs(np.vdot(v,cv).real-expected)))


def interval_diagnostics(n):
    h=1/n;centers=(np.arange(n)+.5)*h
    spec=lattice_spectral_data(np.arange(n))
    profiles=[dict(c=.5,r=.23,phase=0.),dict(c=.35,r=.18,phase=4.),
              dict(c=.68,r=.15,phase=-3.)]
    records=[]
    for j,params in enumerate(profiles):
        f=lambda x,params=params:bump(x,**params)
        v=sample_cells(f,centers,h)
        norm=np.linalg.norm(v)
        for t in (-.2,-.1,.1,.2):
            actual=apply_flow(spec,t,v)
            target=sample_cells(flowed_smear(f,t),centers,h)
            wrong=sample_cells(flowed_smear(f,-t),centers,h)
            records.append(dict(profile=j,t=t,
                relative_flow_error=float(np.linalg.norm(actual-target)/norm),
                reversed_sign_error=float(np.linalg.norm(actual-wrong)/norm),
                target_cell_norm_ratio=float(np.linalg.norm(target)/norm),
                actual_cell_norm_ratio=float(np.linalg.norm(actual)/norm)))
    # One-sided localization: a test field in N=(.4,1), using M's own modular flow.
    f=lambda x:bump(x,c=.66,r=.12,phase=2.)
    v=sample_cells(f,centers,h);norm=np.linalg.norm(v)
    loc=[]
    for t in (-.2,-.1,0.,.1,.2):
        out=apply_flow(spec,t,v)
        target=sample_cells(flowed_smear(f,t),centers,h)
        mask=centers<.4
        loc.append(dict(t=t,allowed_negative_halfside=bool(t<=0),
            microscopic_leakage=float(np.linalg.norm(out[mask])/norm),
            continuum_sampled_leakage=float(np.linalg.norm(target[mask])/norm),
            relative_flow_error=float(np.linalg.norm(out-target)/norm)))
    # A bilinear is a bounded neutral observable. Rank-one kernel errors test
    # actual action, beyond modular eigenvalues; the CAR norm bound follows in C.
    f=lambda x:bump(x,.43,.2,2.)
    g=lambda x:bump(x,.66,.15,-1.)
    vf=sample_cells(f,centers,h);vg=sample_cells(g,centers,h)
    af=apply_flow(spec,.12,vf);ag=apply_flow(spec,.12,vg)
    tf=sample_cells(flowed_smear(f,.12),centers,h)
    tg=sample_cells(flowed_smear(g,.12),centers,h)
    bilinear=np.linalg.norm(np.outer(af,ag.conj())-np.outer(tf,tg.conj()))/(np.linalg.norm(vf)*np.linalg.norm(vg))
    # Same exact shifts and regions, independently changed stationary state.
    mixed=apply_flow(spec,.12,vf,mixture=.15)
    vacuum=apply_flow(spec,.12,vf)
    # Original full-lattice halfband state restricted to one checkerboard has C=.5I.
    erased=vf.copy()
    return dict(n=n,h=h,decimal_precision=spec['decimal_precision'],
        minimum_covariance_gap=spec['minimum_gap'],occupancy_eigenvalues=spec['occupancy_mp'],
        modular_eigenvalues=spec['k'].tolist(),flow_records=records,
        localization=loc,neutral_bilinear_relative_error=float(bilinear),
        stationary_mixture=.15,
        mixture_vs_vacuum_flow_difference=float(np.linalg.norm(mixed-vacuum)/np.linalg.norm(vf)),
        parity_erased_flow_vs_continuum=float(np.linalg.norm(erased-tf)/np.linalg.norm(vf)),
        covariance_scaling=covariance_scaling(h))


def disconnected_diagnostics(n):
    h=1/n;allcenters=(np.arange(n)+.5)*h
    idx=np.flatnonzero((allcenters<.4)|(allcenters>.6));centers=allcenters[idx]
    spec=lattice_spectral_data(idx)
    f=lambda x:bump(x,.2,.085,2.)
    v=sample_cells(f,centers,h)
    out=apply_flow(spec,.15,v)
    right=centers>.6
    return dict(full_grid_n=n,selected_modes=len(idx),region=[[0.,.4],[.6,1.]],
        modular_time=.15,initial_right_norm=float(np.linalg.norm(v[right])),
        evolved_right_fraction=float(np.linalg.norm(out[right])/np.linalg.norm(v)),
        interpretation='Actual two-interval covariance: component-local scalar flow cannot produce this transfer.')


def thermal_diagnostics(n,beta=.3):
    """Same shifts, a declared logarithm branch epsilon(k)=-k/h.

    This nonlocal continuous-time interpolation is additional input, not a
    unique Hamiltonian selected by the QCA. Both vacuum and thermal states
    commute with the exact shift. Actual regional covariance is integrated
    from the finite-Brillouin-zone Fermi-Dirac symbol.
    """
    mp.mp.dps=90;h=mp.mpf(1)/n;be=mp.mpf(str(beta))
    coeff=[mp.mpf('.5')]+[1j*mp.quad(lambda k:mp.sin(k*d)*mp.tanh(be*k/(2*h)),[0,mp.pi])/(2*mp.pi) for d in range(1,n)]
    mat=mp.matrix(n)
    for i in range(n):
        for j in range(n):
            mat[i,j]=coeff[i-j] if i>=j else mp.conj(coeff[j-i])
    vals,vecs=mp.eighe(mat)
    assert all(0<vals[i]<1 for i in range(n))
    spec=dict(k=np.array([float(mp.log((1-vals[i])/vals[i])) for i in range(n)]),
              v=np.array(vecs.tolist(),dtype=complex))
    centers=(np.arange(n)+.5)/n;f=lambda x:bump(x,.5,.23,2.)
    vf=sample_cells(f,centers,1/n);t=.12
    actual=apply_flow(spec,t,vf)
    q=2*np.pi/beta
    def thermal_target(x):
        y=np.exp(q*x);gy,jac=mobius(y,-t,1.,np.exp(q))
        return np.sqrt(jac*y/gy)*f(np.log(gy)/q)
    target=sample_cells(thermal_target,centers,1/n)
    vacuum_target=sample_cells(flowed_smear(f,t),centers,1/n)
    return dict(n=n,beta=beta,t=t,hamiltonian_branch='epsilon(k)=-k/h; nonlocal continuous-time interpolation of the same shift',
        thermal_modular_flow_relative_error=float(np.linalg.norm(actual-target)/np.linalg.norm(vf)),
        thermal_vs_vacuum_target_difference=float(np.linalg.norm(actual-vacuum_target)/np.linalg.norm(vf)),
        minimum_covariance_gap=mp.nstr(min(vals[0],1-vals[-1]),30))


def main():
    start=time.monotonic();rows=[]
    for n in (16,24,32,48,64):
        row=interval_diagnostics(n);rows.append(row)
        print('n',n,'max flow error',max(x['relative_flow_error'] for x in row['flow_records']),flush=True)
    disconnected=[disconnected_diagnostics(n) for n in (32,64)]
    thermal=[thermal_diagnostics(n) for n in (16,32)]
    first,last=rows[0],rows[-1]
    assert max(x['relative_flow_error'] for x in last['flow_records'])<max(x['relative_flow_error'] for x in first['flow_records'])
    assert min(x['reversed_sign_error'] for x in last['flow_records'])>.2
    assert max(x['microscopic_leakage'] for x in last['localization'] if x['t']<=0)<.02
    assert max(x['microscopic_leakage'] for x in last['localization'] if x['t']>0)>.2
    assert last['covariance_scaling']['absolute_error']<first['covariance_scaling']['absolute_error']/8
    assert last['mixture_vs_vacuum_flow_difference']>.1
    assert last['parity_erased_flow_vs_continuum']>.2
    assert all(x['evolved_right_fraction']>.05 for x in disconnected)
    assert thermal[-1]['thermal_modular_flow_relative_error']<thermal[0]['thermal_modular_flow_relative_error']
    assert thermal[-1]['thermal_vs_vacuum_target_difference']>.2
    data=ROOT/'data';data.mkdir(parents=True,exist_ok=True)
    payload=dict(model='Two exact chiral shifts; product checkerboard reference; one future-oriented null sector per flavor.',
        covariance_convention='C_ij=<c_j^dag c_i>; occupied 0<k<pi in future null coordinate.',
        modular_smear_flow='exp(-it log((1-C)/C)); point flow ratio scaled by exp(-2pi*t).',
        flavors_per_chirality=2,checks_passed=10,runtime_seconds=time.monotonic()-start,rows=rows)
    (data/'modular_microscopic_scaling.json').write_text(json.dumps(payload,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    (data/'modular_disconnected_control.json').write_text(json.dumps(disconnected,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    (data/'modular_thermal_control.json').write_text(json.dumps(thermal,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print('10 checks passed; data written.',flush=True)


if __name__=='__main__':main()
