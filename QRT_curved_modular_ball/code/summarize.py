"""Compile no-fit finite-curvature and signed leading-response comparisons."""
import json
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from threadpoolctl import threadpool_limits

from compare import probes, tag
from vacuum import restricted_hamiltonian


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'results'
KEYS = ('obs','trace_prediction','unit_slope_prediction','parabolic_distance')


def unpack(item):
    return np.array(item['real'])+1j*np.array(item['imag'])


def matrices(row,channel,h):
    d = {key:unpack(row[channel][key]) for key in KEYS[:3]}
    x = np.array(row['points']); radius = row['R']
    distance = np.array(row['proper_distances'])
    w = np.repeat((radius**2-distance**2)/(2*radius),4)
    q = probes(x,radius,.93 if channel=='main' else .80)
    product = (q*w[:,None]).conj().T@(h@q)
    d['parabolic_distance'] = np.pi*(product+product.conj().T)
    return d


def norm(x):
    return float(np.linalg.norm(x))


def summary():
    cases = {}
    all_mat = {}
    rows = {}
    for src in sorted(RESULTS.glob('P*.json')):
        row = json.loads(src.read_text(encoding='utf-8'))
        row.setdefault('periods_x',row['vacuum_diagnostics']['number_x_periods'])
        rows[src.stem]=row
        cases[src.stem] = {key:row[key] for key in ('P','T','A','R','periods_x','stations','dimension',
                   'min_occ','max_occ','central_bond_inferred','central_bond_expected','phase_rms_error','phase_rms_motion',
                   'beyond_native_fraction_squared','center_velocities','main' ) if key!='main'}
        cases[src.stem]['mean_boundary_slope'] = row['mean_boundary_slope']
        h=csr_matrix(restricted_hamiltonian(np.array(row['points']),row['P'],row['T'],row['A'],row['periods_x']))
        for c in ('main','compact'):
            matrices_c = matrices(row,c,h)
            all_mat[src.stem,c] = matrices_c
            cases[src.stem][c] = {k:norm(m-matrices_c['obs'])/norm(matrices_c['obs'])
                                   for k,m in matrices_c.items() if k!='obs'}
        base = all_mat[src.stem,'main']['obs']
        cases[src.stem]['regulator_max_relative_shift'] = max(norm(unpack(v['projected'])-base)/norm(base) for v in row['cutoffs'].values())
    signed = []
    for name,row in rows.items():
        A = row['A']; P=row['P']; R=row['R']; T=row['T']; nx=row['periods_x']
        if A<=0: continue
        suffix = f'_X{nx}' if nx>1 else ''
        other = tag(P,T,-A,R)+suffix; zero=tag(P,T,0,R)+suffix
        if other not in rows or zero not in rows: continue
        for channel in ('main','compact'):
            plus = all_mat[name,channel]; minus=all_mat[other,channel]; flat=all_mat[zero,channel]
            d={key:(plus[key]-minus[key])/(2*A) for key in KEYS}
            length=norm(d['obs']); scale=norm(flat['obs'])
            rec = dict(P=P,R=R,T=T,periods_x=nx,A=A,channel=channel,
                       counts_minus_flat_plus=[rows[other]['stations'],rows[zero]['stations'],row['stations']],
                       measured_norm_over_flat=length/scale)
            for key in KEYS[1:]:
                rec[key]=dict(norm_over_flat=norm(d[key])/scale,relative_difference=norm(d[key]-d['obs'])/length,
                              cosine=float(np.vdot(d['obs'],d[key]).real/(norm(d[key])*length)))
            signed.append(rec)
    out=dict(cases=cases,signed=signed)
    (RESULTS/'comparison.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    for s in signed:
        if s['channel']=='main':
            print(s['P'],s['T'],s['A'],s['counts_minus_flat_plus'],
                  *(round(t,4) for t in (s['measured_norm_over_flat'],s['trace_prediction']['norm_over_flat'],
                                          s['unit_slope_prediction']['norm_over_flat'],s['trace_prediction']['cosine'])))


if __name__=='__main__':
    with threadpool_limits(limits=1):
        summary()
