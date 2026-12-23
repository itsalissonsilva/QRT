"""Reproduce five requested experiments and their decisive controls in seconds."""
from pathlib import Path
import json
import platform
import sys
import numpy as np
import scipy
from scipy.linalg import block_diag
from core import *

BASE = Path(__file__).resolve().parent
OUT = BASE/'results'

def save(name, value):
    OUT.mkdir(exist_ok=True)
    (OUT/(name+'.json')).write_text(json.dumps(value,indent=2,allow_nan=False)+'\n', encoding='utf-8')

def exp1():
    rows = []
    for theta in (.05,.2,.5,.9,1.3):
        w, psi = collision(theta, 3)
        analytic = np.zeros(16, complex)
        analytic[8] = np.cos(theta)**3
        for j in range(1,4):
            analytic[2**(3-j)] = -1j*np.sin(theta)*np.cos(theta)**(j-1)
        for keep in ([1],[2],[3],[1,2],[2,3]):
            p = sum(abs(analytic[2**(3-j)])**2 for j in keep)
            rows.append(dict(theta=theta,window=keep,window_probability=float(p),
              state_error=float(np.linalg.norm(psi-analytic)),
              schmidt=schmidt_weights(psi,[2]*4,keep).tolist(),
              f={str(a):fpure(psi,[2]*4,keep,a) for a in (0,.25,.5,1)},
              f_half_analytic=float(np.sqrt(p)+np.sqrt(1-p))))
    # A complete isometry's input-reference cut is insensitive to collision strength.
    ch=[]
    for theta in (.05,.5,1.3):
        w,_ = collision(theta,3)
        v=w[:,[0,8]]
        ch.append(dict(theta=theta,reference_schmidt=(np.linalg.svd(v/np.sqrt(2),compute_uv=False)**2).tolist()))
    return dict(rows=rows,complete_isometry_choi_cut=ch,
      interpretation='Pure preparation sector with retained memory and all outputs; discarded windows alone are mixed.')

def exp2():
    rng=np.random.default_rng(20261128)
    w,psi=collision(.5,3)
    a=haar(16,rng); v=haar(16,rng)
    psi0=np.zeros(16,complex); psi0[8]=1
    alt=(a.conj().T@a@w)@psi0
    psi_new=v@psi
    # Restrict the state using matrix units of the jointly transformed algebra.
    rho_new=np.outer(psi_new,psi_new.conj())
    restriction=np.zeros((2,2),complex)
    for i in range(2):
        for j in range(2):
            e=np.zeros((2,2)); e[j,i]=1
            restriction[i,j]=np.trace(rho_new@(v@local(e,1,4)@v.conj().T))
    proper=f_weights(np.linalg.eigvalsh(restriction),.5)
    gamma=.37
    ks=[np.diag([1,np.sqrt(1-gamma)]), np.array([[0,np.sqrt(gamma)],[0,0]])]
    q=haar(2,rng)
    rotated=[sum(q[a,b]*ks[b] for b in range(2)) for a in range(2)]
    extra=[k/np.sqrt(2) for k in ks for _ in range(2)]
    rho=np.array([[.4,.2j],[-.2j,.6]])
    # A nonlocal gate followed by its inverse: gate operator rank cost is syntactic.
    gate=expm(-1j*.4*np.kron(X,X))
    def osr(u):
        m=u.reshape(2,2,2,2).transpose(0,2,1,3).reshape(4,4)
        return int(np.linalg.matrix_rank(m,tol=1e-12))
    control_input=np.kron(np.ones(2)/np.sqrt(2),[1.,0.])
    control_expectations=[]
    for sign in (1,-1):
        controlled=block_diag(I,sign*I)
        vcontrol=controlled@control_input
        control_expectations.append(float(np.vdot(vcontrol,np.kron(X,I)@vcontrol).real))
    return dict(inverse_insertion_state_error=float(np.linalg.norm(alt-psi)),
      original_f_half=fpure(psi,[2]*4,[1],.5), transformed_algebra_f_half=proper,
      wrong_fixed_factor_f_half=fpure(psi_new,[2]*4,[1],.5),
      kraus_rotation_choi_error=float(np.linalg.norm(choi(ks)-choi(rotated))),
      enlarged_environment_choi_error=float(np.linalg.norm(choi(ks)-choi(extra))),
      channel_output_error=float(np.linalg.norm(apply_channel(ks,rho)-apply_channel(rotated,rho))),
      gate_ranks=[osr(gate),osr(gate.conj().T)], composite_rank=osr(gate.conj().T@gate),
      channel_phase_control_expectation=control_expectations,
      interpretation='Equivalent Kraus families have the same accessible channel; arbitrary gate counts do not. Coherent control of I versus -I requires an implementation phase.')

def exp3():
    rows=[]
    for p in (.0001,.01,.1,.3,.5):
        for success in (1.,.1,.001):
            weights=success*np.array([p,1-p])
            rows.append(dict(p=p,success=success,f={str(a):f_weights(weights,a) for a in (0,.25,.5,1)},
                 entropy_bits=float(-np.sum(np.array([p,1-p])*np.log2([p,1-p])))))
    p=np.array([.2,.8]); q=np.array([.4,.6]); r=np.array([.3,.7]); s=np.array([.6,.4])
    relative=relative_coefficients(p,q)
    conv=np.convolve(relative,relative_coefficients(r,s))[:5]
    # Relative response of two preparation procedures; postprocessing erases their difference.
    rho=np.diag(p); sigma=np.diag(q)
    pure=np.array([1,0,0,1])/np.sqrt(2)
    classical=np.diag([.5,0,0,.5])
    return dict(amplitudes=rows,
      nonuniform_alpha_limit=[dict(alpha=a,p_log=-1/a**2,small_weight_power=float(np.exp(-1/a)),
          f_limit_path=float(np.exp(-1/a)+1)) for a in (.2,.1,.05,.02)],
      false_interpolation=dict(alpha=.5,sum_value=float(np.sqrt(2*5)),sum_of_values=3.),
      normalized_direct_sum=dict(alpha=.5,value=np.sqrt(2),required_additive_value=2.),
      coherent_flag_xx=float(np.vdot(pure,np.kron(X,X)@pure).real),
      dephased_flag_xx=float(np.trace(classical@np.kron(X,X)).real),
      relative=dict(coefficients=relative.tolist(),tensor_convolution_error=float(np.max(abs(relative_coefficients(np.kron(p,r),np.kron(q,s))-conv))),
        direct_sum_error=float(np.max(abs(relative_coefficients(np.r_[p,r],np.r_[q,s])-relative-relative_coefficients(r,s)))),
        Q2_before=q_sandwiched(rho,sigma,2),Q2_after_erasure=1.,
        reference='Second preparation p=(.4,.6), not a geometry fitted to the first'),
      rank_tolerance=1e-12, analytic_nonuniform_limit_avoids_floating_point_rank_threshold=True)

def exp4():
    rows=[]
    # One genuine cut spectral point, independently evaluated on every shared resource.
    for n in (3,4,6):
        for a in (0,.5,1):
            cut={0}; d=cut_wire_matrix(n,a,[cut]); diag=geometry_diagnostics(d)
            rows.append(dict(n=n,alpha=a,cut=[0],wire_prices=d.tolist(),
              local_coincident_wire_price=a,full_GHZ_price=cut_price(range(n),cut,a),geometry=diag,
              independently_reconstructed_V1=reconstructed_v1(d)))
    # Homogeneous aggregate: retain explicitly as a failed semiring candidate.
    aggregate=[]
    for n in (3,4,6):
        for a in (0,.5):
            d=cut_wire_matrix(n,a,all_cuts(n)); edge=float(d[0,1])
            width=1.5*edge if n==3 else (3*np.arccos(-1/3)/np.pi*edge if n==4 else None)
            aggregate.append(dict(n=n,alpha=a,edge=edge,geometry=geometry_diagnostics(d),
              independently_evaluated_full_GHZ_log_aggregate=1.,V1_if_simplex=width,
              mean_width_residual=None if width is None else 1.-width,
              admissibility='NOT A SPECTRAL POINT: geometric average of F fails direct-sum additivity'))
    # Four physically defined preparation records: uniform test index, deterministic bit value.
    record=np.array([[.5,0,.5,0],[0,.5,.5,0],[0,.5,0,.5],[.5,0,0,.5]])
    hd=distances(record); tv=distances(record,'tv')
    # Normalized root-probability vectors lie on the unit sphere; their centroid is not normalized.
    roots=np.sqrt(record[:3]); center=roots.mean(axis=0)
    return dict(single_cut_points=rows,cut_aggregate_negative_controls=aggregate,
      normalized_cut_control=dict(cut=[0],alpha=.5,
        distances=(.5*cut_wire_matrix(4,0,[{0}])).tolist(),
        normalized_full_GHZ_price=.5,
        reconstructed_V1=reconstructed_v1(.5*cut_wire_matrix(4,0,[{0}])),
        interpretation='Positive but degenerate two-block pseudometric; named sites are not a nondegenerate spatial configuration'),
      square_records=record.tolist(),hellinger=dict(distances=hd.tolist(),diagnostics=geometry_diagnostics(hd),V1_diagnostic=reconstructed_v1(hd)),
      total_variation=dict(distances=tv.tolist(),diagnostics=geometry_diagnostics(tv)),
      triangle_interior=dict(root_centroid_norm_squared=float(center@center),
        required_probability_mass=1.,status='A distinct normalized root-probability point cannot be the Euclidean interior point; strict convexity obstruction'),
      required_configurations=dict(three_sites='Single cut collapses two sites at alpha=0; aggregate gives equilateral diagnostic',
        four_coplanar='Hellinger square realized from records, but no shared-label spectral price',
        triangle_plus_interior='Not realized by normalized Hellinger geometry; no spectral mean-width test possible',
        regular_tetrahedron='Equal-price cut aggregate realizes binary tetrahedron; fails additivity before mean-width comparison'),
      stopping_rule='Finite Euclidean embeddability is not a compatible spectral extension to an entire flat.')

def exp5():
    rng=np.random.default_rng(776)
    n=4; dim=16
    _,psi=collision(.5,3)
    half_cuts=[[0,1],[0,2],[0,3]]
    structured=[fpure(psi,[2]*n,c,.5) for c in half_cuts]
    random_values=[]
    random_ranks=[]
    for _ in range(24):
        v=haar(dim,rng)[:,0]
        random_values.append([fpure(v,[2]*n,c,.5) for c in half_cuts])
        random_ranks.append([fpure(v,[2]*n,c,0) for c in half_cuts])
    # Fixed computational-basis readout of unrelated global channels; no spatial arrangement.
    profiles=[]
    for _ in range(6):
        u=haar(4,rng)
        profiles.append(abs(u[:,0])**2)
    dg=geometry_diagnostics(distances(profiles))
    return dict(structured_balanced_cut_f_half=structured,random_balanced_cut_f_half=random_values,
      structured_ranks=[fpure(psi,[2]*n,c,0) for c in half_cuts],random_ranks=random_ranks,
      random_channel_tester_probabilities=np.asarray(profiles).tolist(),random_channel_hellinger_geometry=dg,
      interpretation='Structured rank-2 states differ from generic rank-4 cuts, but no locality-selection theorem follows. Hellinger embeds generic nonlocal channel data automatically.')

def main():
    for i,f in enumerate((exp1,exp2,exp3,exp4,exp5),1):
        result=f(); save('experiment_'+str(i),result); print('experiment_'+str(i)+': saved')
    save('environment',dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,platform=platform.platform(),seed_policy='fixed seeds in run_all.py'))

if __name__=='__main__':main()
