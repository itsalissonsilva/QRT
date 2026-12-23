"""State-only deformations of the quasifree BCC vacuum in a rod-defined ball."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.special import xlogy
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
PREVIOUS = ROOT.parent / '../modular-theory/curved-modular-ball'
sys.path.insert(0, str(PREVIOUS / 'code'))
from vacuum import ALPHA, BETA, E, RW, restrict
from compare import probes


J0 = 1.3


def read_geometry(period):
    name = f'P{period}_T{period}_R{period/8:g}_A+0.json'
    report = json.loads((PREVIOUS/'results'/name).read_text(encoding='utf-8'))
    return np.array(report['points']), np.array(report['trace_lapse']), report['R']


def thermal_and_vacuum(period, points, inverse_temp):
    """Cartesian Fourier diagonalization, restricted to one equal-parity component."""
    axis = 2*np.pi*np.fft.fftfreq(period)
    grid = np.array(np.meshgrid(axis+np.pi/period, axis, axis, indexing='ij'))
    angles = np.einsum('dj,jxyz->dxyz', E, grid)
    kinetic = -J0*np.einsum('dj,dxyz->jxyz', E, np.sin(angles))/4
    wilson = J0*RW*np.sum(1-np.cos(angles), axis=0)/4
    coeff = np.concatenate([kinetic, wilson[None]], axis=0)
    energy = np.linalg.norm(coeff,axis=0)
    coeff /= energy[None]
    dx = points[:,None,:]-points[None,:,:]
    indices = tuple((dx % period).transpose(2,0,1))
    twist = np.exp(1j*np.pi*dx[:,:,0]/period)
    gammas = np.concatenate([ALPHA, BETA[None]],axis=0)
    def state(radial):
        mat = np.zeros((len(points),4,len(points),4),complex)
        for component,gamma in zip(coeff,gammas):
            kernel = np.fft.ifftn(-.5*radial*component)[indices]*twist
            mat += np.einsum('nm,ij->nimj',kernel,gamma)
        mat=mat.reshape(len(points)*4,-1)
        mat += np.eye(len(mat))/2
        return (mat+mat.conj().T)/2
    # The four disconnected parity translates of the cubic FFT mesh carry the
    # same Hamiltonian. Only equal-parity addresses occur in the restrictions.
    return state(1.), state(np.tanh(inverse_temp*energy/2))


def diagonal(C, clip=1e-13):
    n,V = eigh(C,driver='evd',check_finite=False)
    assert n.min()>-1e-12 and n.max()<1+1e-12
    q = np.clip(n,clip,1-clip)
    energies = np.log1p(-q)-np.log(q)
    return dict(n=n,V=V,eps=energies,k=(V*energies)@V.conj().T,
                logZ=float(-np.log1p(-q).sum()),
                entropy=float(-np.sum(xlogy(q,q)+xlogy(1-q,1-q))))


def divided_log(x):
    lo = np.minimum(x[:,None], x[None,:]); gap = np.abs(x[:,None]-x[None,:])
    out = 1/lo
    return np.divide(np.log1p(gap/lo),gap,out=out,where=gap!=0.)


def contraction(a,b):
    return float(np.vdot(a,b).real)


def packet_direction(points, radius, cov):
    centered = points/(J0*radius) - np.array([.25,0.,0.])
    envelope = np.maximum(1-np.sum(centered**2,axis=1)/.72**2,0.)**2
    mode = np.kron(envelope*np.exp(2j*centered[:,0]),[1.,0.,0.,0.]); mode /= np.linalg.norm(mode)
    occupied = cov@mode
    hole_weight = np.vdot(mode,occupied).real
    u = (mode-occupied)/np.sqrt(1-hole_weight)
    v = occupied/np.sqrt(hole_weight)
    # These are restrictions of normalized orthogonal *global* band modes.
    return np.outer(u,u.conj())-np.outer(v,v.conj()), dict(
        global_seed_negative_band_weight=float(hole_weight),
        particle_probability_in_ball=float(np.vdot(u,u).real),hole_probability_in_ball=float(np.vdot(v,v).real))


def case(period):
    points,w,radius = read_geometry(period)
    C,h,vacuum_info = restrict(points,period,period,0.,return_info=True)
    inverse_temp = period/(4*J0)
    fourier_vac, heated = thermal_and_vacuum(period,points,inverse_temp)
    check = float(np.max(abs(fourier_vac-C)))
    assert check<2e-13
    W = np.repeat(w,4)
    assert np.max(abs(w-(radius**2-np.sum(points**2,axis=1)/J0**2)/(2*radius))) < 2e-10
    kg = np.pi*(W[None,:]+W[:,None])*h
    vacuum = diagonal(C); k = vacuum['k']; n = vacuum['n']; V = vacuum['V']
    assert 1e-12<n.min() and n.max()<1-1e-12
    relative_weights = divided_log(n)+divided_log(1-n)
    residual = k-kg
    basis = probes(points,radius,.93)
    wave_response, packet = packet_direction(points,radius,C)
    # The weighted native energy current i[H_B,{W,H_B}/2].
    drive = 1j*(h@kg-kg@h)/(2*np.pi)
    values,R = eigh(drive)
    def rotate(dose):
        U = (R*np.exp(1j*dose*values))@R.conj().T
        return U@C@U.conj().T
    entries = {}
    for name,dC in [('thermal_occupations',heated-C),('localized_particle_hole',wave_response),
                    ('interior_energy_current',1j*(drive@C-C@drive))]:
        dC = (dC+dC.conj().T)/2
        local = V.conj().T@dC@V
        dk = -V@(relative_weights*local)@V.conj().T
        dlogZ = float(np.sum(np.diag(local).real/(1-n)))
        total,geom,rem = (contraction(m,dC) for m in (k,kg,residual))
        assert abs(total-geom-rem)<1e-10
        # Tr(C dk)+dlogZ=0 for the normalized vacuum reference K. The
        # cancellation follows directly in the occupation basis.
        moving_ref_derivative = float(np.sum(n*(-relative_weights*local).diagonal().real)+dlogZ)
        assert abs(moving_ref_derivative)<1e-7
        if name=='interior_energy_current':
            assert np.linalg.norm(dk-1j*(drive@k-k@drive))/np.linalg.norm(dk)<1e-6
        native = np.max(abs(h.reshape(len(points),4,len(points),4)),axis=(1,3))>0
        full_star = native.sum(axis=1)==9
        local_energy = np.real((h@dC).diagonal()).reshape(-1,4).sum(axis=1)
        state_function = rotate if name=='interior_energy_current' else lambda a:C+a*dC
        # Near a nearly pure regional occupation the derivative of the matrix
        # logarithm is steep. Make the first two doses an occupation-relative
        # test, selected solely from the vacuum and the specified state tangent.
        relscale=max(np.linalg.norm(local / np.sqrt(n[:,None]*n[None,:])),
                     np.linalg.norm(local / np.sqrt((1-n[:,None])*(1-n[None,:]))))
        small=min(2e-4,0.02/relscale) if name!='interior_energy_current' else 2e-4
        doses = []
        for a in (small,2*small,.01,.10):
            ca=state_function(a)
            current=diagonal(ca)
            dS=current['entropy']-vacuum['entropy']
            dKref=contraction(k,ca-C)
            dKg=contraction(kg,ca-C)
            delta_k = current['k']-k
            compressed = basis.conj().T@delta_k@basis
            predicted = basis.conj().T@dk@basis
            def modular_phase(st):
                vv = st['V'].conj().T@basis
                return st['V']@(np.exp(-.05j*st['eps'])[:,None]*vv)
            phase_change=np.linalg.norm(modular_phase(current)-modular_phase(vacuum))/np.sqrt(basis.shape[1])
            relative = dKref-dS
            assert relative>-2e-10
            if name=='interior_energy_current':
                assert abs(dS)<2e-10
            doses.append(dict(dose=a,entropy_delta=dS,fixed_reference_energy_delta=dKref,
                              geometric_modular_energy_delta=dKg,residual_modular_energy_delta=dKref-dKg,
                              relative_entropy=relative,one_body_modular_delta_fro=float(np.linalg.norm(delta_k)),
                              compressed_modular_delta_fro=float(np.linalg.norm(compressed)),
                              modular_time_point05_action_change_rms=float(phase_change),
                              compressed_kernel_derivative_relative_error=float(np.linalg.norm(compressed/a-predicted)/np.linalg.norm(predicted)),
                              normalization_logZ_delta=current['logZ']-vacuum['logZ']))
        first = (2*doses[0]['entropy_delta']/doses[0]['dose']-doses[1]['entropy_delta']/doses[1]['dose'])
        curvature = float(np.sum(relative_weights*abs(local)**2))
        entries[name]=dict(first_law_entropy_derivative=total,geometric_energy_derivative=geom,
                           residual_energy_derivative=rem,richardson_entropy_derivative=first,
                           dC_fro=float(np.linalg.norm(dC)),dk_fro=float(np.linalg.norm(dk)),
                           dk_compressed_fro=float(np.linalg.norm(basis.conj().T@dk@basis)),
                           logZ_derivative=dlogZ,normalized_generator_expectation_derivative=moving_ref_derivative,
                           relative_entropy_second_derivative=curvature,
                           population_energy_derivative_range_on_full_stars=[float(local_energy[full_star].min()),float(local_energy[full_star].max())],
                           number_of_full_stars=int(full_star.sum()),doses=doses)
    return dict(period=period,J=J0,radius=radius,sites=len(points),beta=inverse_temp,
                flat_report='../modular-theory/curved-modular-ball/results'+f'P{period}_T{period}_R{radius:g}_A+0.json',
                spinor_dimension=len(C),covariance_fourier_check=check,global_one_particle_gap=vacuum_info['one_particle_gap'],
                regional_occupation_range=[float(n.min()),float(n.max())],vacuum_entropy=vacuum['entropy'],
                vacuum_logZ=vacuum['logZ'],packet=packet,directions=entries)


def main():
    with threadpool_limits(limits=1):
        rows=[case(n) for n in (24,32)]
    dst=ROOT/'results'/'bcc_states.json'; dst.parent.mkdir(exist_ok=True,parents=True)
    dst.write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    for r in rows:
        for name,v in r['directions'].items():
            print(r['period'],name,*[f'{v[k]:.8g}' for k in ('first_law_entropy_derivative','geometric_energy_derivative','residual_energy_derivative','richardson_entropy_derivative','dk_compressed_fro')],flush=True)


if __name__=='__main__':
    main()
