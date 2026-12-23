"""State responses of the frozen five-controller, three-tetrahedron resource service."""
import json
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT.parent / '../../research-history/working-papers/wp-x-common-realization'
sys.path.insert(0, str(MODEL/'code'))
import common_model as hardware
from geometry import geometry_for_record, simplex_geometry
from reproduce_modular import reduce_joint_region


def tr(a, b):
    return float(np.einsum('ij,ji->', a, b).real)


def regional(rho, region):
    return reduce_joint_region(rho,region['controllers'],region['ports'])


def logged(rho):
    values, vec = eigh(rho)
    assert values.min() > 0
    k = (vec * -np.log(values)) @ vec.conj().T
    entropy = float(-values @ np.log(values))
    return values,vec,k,entropy


def minus_log_derivative(values, vec, tangent):
    ps, qs = values[:,None], values[None,:]
    delta = ps-qs
    different = abs(delta) > 1e-6 * (ps+qs)
    coeff = 2/(ps+qs)
    np.divide(np.log(ps)-np.log(qs), delta, where=different, out=coeff)
    return -(vec @ (coeff*(vec.conj().T @ tangent @ vec)) @ vec.conj().T)


class Geometry:
    def __init__(self):
        branch = [geometry_for_record(z) for z in hardware.records()]
        self.arms = np.array([b['r'] for b in branch])
        self.edges = list(combinations(range(5),2))
        self.lengths = np.array([[b['edge_lengths'][edge] for edge in self.edges] for b in branch])
        self.deficits = np.array([b['deficits'][(0,1)] for b in branch])
        self.bulk = np.array([b['Q'] for b in branch]); self.vol = np.array([b['V'] for b in branch])

    def observe(self,rho):
        q = hardware.geometry_marginal(rho).diagonal().real
        assert abs(q.sum()-1) < 1e-10 and q.min()>0
        arms=q@self.arms
        lengths=q@self.lengths
        cells=[simplex_geometry(arms,t) for t in hardware.TETS]
        deficit_of_mean=2*np.pi-sum(c['dihedrals'][(0,1)] for c in cells)
        # The fixed-label singleton-upper functional normalized on the first cell.
        # Multiplication by total average arm cost produces the exact mean attempt bill.
        scale=sum(arms[list(hardware.TETS[0])]); logf=lengths[0]/scale
        return dict(arm_costs=arms.tolist(), edge_costs=lengths.tolist(),
                    mean_edge_01=float(lengths[0]), mean_hinge_deficit=float(q@self.deficits),
                    hinge_deficit_of_mean_lengths=float(deficit_of_mean),mean_l_deficit=float(q@self.bulk),
                    mean_volume=float(q@self.vol),log2_F01_normalized=float(logf),
                    spectral_calibration=float(scale),records=q.tolist())


class Arrival:
    """Native, unclamped 0-to-1 transfer; inject a fresh logical carrier, retain the controllers."""
    def __init__(self,H):
        self.energy,v=eigh(H)
        # Rail is conserved by H, with identical dynamics for either logical value.
        self.source=v[np.arange(32)*16,:].T
        self.receiver=v[np.arange(32)*16+2,:]

    @lru_cache(maxsize=192)
    def effect(self,time):
        phase=np.exp(-1j*self.energy*time)
        transfer=(self.receiver*phase)@self.source
        velocity=(self.receiver*(-1j*self.energy*phase))@self.source
        derivative=transfer.conj().T@velocity
        return transfer.conj().T@transfer,derivative+derivative.conj().T

    def first(self,ctrl,p):
        # Locate the first rising threshold bracket on a forward uniform scan.
        def f(t):
            return tr(ctrl,self.effect(t)[0])-p
        grid=np.linspace(0.,1.,101)
        prev=f(0.)
        for left,right in zip(grid[:-1],grid[1:]):
            curr=f(right)
            if prev<0<=curr:
                return brentq(f,left,right,xtol=1e-14)
            prev=curr
        raise RuntimeError('Transfer threshold not reached')


def conjugate_z(state, signs):
    return signs[:,None]*state*signs[None,:]


def root_model():
    data=hardware.build_model(); sigma,H=data['sigma'],data['H']
    count=len(sigma); rest=count//2
    # Y rotation has a real skew-Hermitian generator -iY0/2.
    gmat=np.kron(np.array([[0.,-.5],[.5,0.]]),np.eye(rest))
    z0=np.repeat(data['Z'][0].diagonal(),16); z4=np.repeat(data['Z'][4].diagonal(),16)
    decohere0=conjugate_z(sigma,z0)-sigma; decohere4=conjugate_z(sigma,z4)-sigma
    ratio=tr(H,decohere0)/tr(H,decohere4)
    exchange=decohere0-ratio*decohere4
    rotation=gmat@sigma-sigma@gmat
    def rotate(t):
        u=np.cos(t/2)*np.eye(count)+2*np.sin(t/2)*gmat
        return u@sigma@u.T
    energy,V=eigh(H)
    def gibbs(beta):
        p=np.exp(-beta*(energy-energy.min())); p/=p.sum()
        return (V*p)@V.conj().T
    thermal=-H@sigma+tr(H,sigma)*sigma
    thermal=(thermal+thermal.T)/2
    assert np.linalg.norm(gibbs(hardware.BETA)-sigma)<1e-12
    # Equal-energy and equal-volume affine tangent; check a constructive sufficient
    # positivity bound at both signs before choosing its finite excursion.
    e,U=eigh(sigma); inv=(U*e**-.5)@U.T
    relative_norm=max(abs(eigh(inv@exchange@inv,eigvals_only=True)))
    amp=min(.30,.5/relative_norm)
    cases=[('controller_y_rotation',rotate,rotation,.3),
           ('energy_matched_record_preserving',lambda t:sigma+t*exchange,exchange,amp),
           ('stationary_inverse_temperature',lambda t:gibbs(hardware.BETA+t),thermal,.16)]
    return H,sigma,cases,dict(energy_cost_Z0=tr(H,decohere0),energy_cost_Z4=tr(H,decohere4),
                              compensation_ratio=ratio,relative_perturbation_norm=float(relative_norm))


def main():
    H,sigma,cases,exchange_info=root_model()
    geometry=Geometry(); baseline=geometry.observe(sigma)
    source={r:logged(regional(sigma,c)) for r,c in hardware.REGIONS.items()}
    base_energy=tr(H,sigma)
    arrival=Arrival(H); reference_ctrl=hardware.geometry_marginal(sigma)
    thresholds=(.005,.010)
    ref_time={p:arrival.first(reference_ctrl,p) for p in thresholds}
    report=dict(frozen_spec_sha256=hardware.verify_freeze(),beta0=hardware.BETA,
                edges=geometry.edges,baseline_energy=base_energy,baseline=baseline,
                baseline_regional_entropy={r:x[-1] for r,x in source.items()},
                compensated_direction=exchange_info,reference_transfer_times=ref_time,cases={})
    epsilon=1e-4
    for name,prepare,d_sigma,amplitude in cases:
        dq=hardware.geometry_marginal(d_sigma).diagonal().real
        slope=dict(mean_edge_01=float(dq@geometry.lengths[:,0]), mean_hinge_deficit=float(dq@geometry.deficits),
                   mean_volume=float(dq@geometry.vol),energy=tr(H,d_sigma),full_record_L1=float(abs(dq).sum()))
        darms=dq@geometry.arms; c0=baseline['spectral_calibration']
        slope['log2_F01_normalized']=(slope['mean_edge_01']-baseline['log2_F01_normalized']*sum(darms[:4]))/c0
        slope['arrival']={}
        for p in thresholds:
            ref=ref_time[p]; effect,speed=arrival.effect(ref)
            dt=-tr(hardware.geometry_marginal(d_sigma),effect)/tr(reference_ctrl,speed)
            slope['arrival'][p]=dict(measured_derivative=dt,price_predicted_derivative=ref*slope['mean_edge_01']/baseline['mean_edge_01'],
                                     reference_time=ref,reference_probability_slope=tr(reference_ctrl,speed))
        dks={}; tangent={}
        for r,ci in hardware.REGIONS.items():
            vals,vec,k,_=source[r]; direction=regional(d_sigma,ci)
            dk=minus_log_derivative(vals,vec,direction); dks[r]=dk
            reference=regional(sigma,ci)
            q=reference.reshape(16,11,16,11).diagonal(axis1=0,axis2=2).trace(axis1=0,axis2=1).real
            dq_region=direction.reshape(16,11,16,11).diagonal(axis1=0,axis2=2).trace(axis1=0,axis2=1).real
            classical=-float(dq_region@np.log(q)); total=tr(k,direction)
            tangent[r]=dict(dS=total,dS_measured_Z_records=classical,dS_minus_record_entropy=total-classical,
                            dK_fro=float(np.linalg.norm(dk)),baseline_pairing_dK=tr(reference,dk),
                            dRho_fro=float(np.linalg.norm(direction)))
            assert abs(tr(reference,dk))<1e-11
        check_states=[prepare(t) for t in (-epsilon,epsilon)]
        center_obs=[geometry.observe(c) for c in check_states]
        for key in ('mean_edge_01','mean_hinge_deficit','mean_volume','log2_F01_normalized'):
            fd=(center_obs[1][key]-center_obs[0][key])/(2*epsilon)
            np.testing.assert_allclose(fd,slope[key],atol=2e-8,rtol=2e-6)
        for p in thresholds:
            t0,t1=[arrival.first(hardware.geometry_marginal(c),p) for c in check_states]
            np.testing.assert_allclose((t1-t0)/(2*epsilon),slope['arrival'][p]['measured_derivative'],atol=1e-9)
        for r,ci in hardware.REGIONS.items():
            l0,l1=[logged(regional(c,ci)) for c in check_states]
            tangent[r]['dK_centered_difference_abs_error']=float(np.linalg.norm((l1[2]-l0[2])/(2*epsilon)-dks[r]))
            tangent[r]['dS_centered_difference_abs_error']=abs((l1[3]-l0[3])/(2*epsilon)-tangent[r]['dS'])
            assert tangent[r]['dK_centered_difference_abs_error'] < 5e-7
            assert tangent[r]['dS_centered_difference_abs_error'] < 2e-8
        records=[]
        for t in (-amplitude,-amplitude/2,amplitude/2,amplitude):
            actual=prepare(t); g=geometry.observe(actual)
            reg={}
            for r,ci in hardware.REGIONS.items():
                local=regional(actual,ci); reference=regional(sigma,ci)
                _,_,k0,s0=source[r]; ev,_,k,s=logged(local)
                predicted=tr(local-reference,k0); delta=s-s0
                relative=tr(local,k0-k)
                assert relative>=-2e-11 and abs(predicted-delta-relative)<2e-11
                reg[r]=dict(delta_S=delta,delta_K_fro=float(np.linalg.norm(k-k0)),state_min_eigenvalue=float(ev.min()),
                            delta_expectation_reference_K=predicted,relative_entropy=relative)
            ent=eigh(actual,eigvals_only=True)[0]
            assert ent>0
            flight={p:dict(measured=arrival.first(hardware.geometry_marginal(actual),p),
                           price_predicted=ref_time[p]*g['mean_edge_01']/baseline['mean_edge_01']) for p in thresholds}
            records.append(dict(parameter=t,parent_min_eigenvalue=float(ent),delta_energy=tr(actual-sigma,H),
                                commutator_with_fixed_H=float(np.linalg.norm(H@actual-actual@H)),
                                geometry=g,delta={key:float(g[key]-baseline[key]) for key in ('mean_edge_01','mean_hinge_deficit','hinge_deficit_of_mean_lengths','mean_l_deficit','mean_volume','log2_F01_normalized')},
                                total_variation_records=float(.5*np.abs(np.array(g['records'])-baseline['records']).sum()),
                                transfer_times=flight,regions=reg))
        report['cases'][name]=dict(step=amplitude,derivatives=slope,regions=tangent,finite=records)
    independent=report['cases']['energy_matched_record_preserving']; ortho=report['cases']['controller_y_rotation']
    assert abs(independent['derivatives']['energy'])<1e-14
    assert independent['regions']['R0']['dS']>1e-5 and independent['derivatives']['full_record_L1']==0
    assert abs(ortho['regions']['R0']['dS'])<1e-13 and abs(ortho['derivatives']['mean_hinge_deficit'])>1e-4
    dest=ROOT/'results/controller_states.json'; dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print('reference',baseline['mean_edge_01'],baseline['mean_hinge_deficit'])
    for name,c in report['cases'].items():
        print(name,c['derivatives'],c['regions']['R0'],c['finite'][-1]['delta'],c['finite'][-1]['regions']['R0'])


if __name__=='__main__':
    with threadpool_limits(limits=1):
        main()
