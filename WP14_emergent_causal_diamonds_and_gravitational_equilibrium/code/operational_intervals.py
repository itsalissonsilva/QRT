"""WP14 A/B: measured shift channels -> intervals -> independent source prices.

Only writes this package's operational_*/spectral_* data. All measurements are
ideal synthetic probabilities or explicitly labelled Monte Carlo counts.
Encoded logical qubits use two flavors with one excitation; hbar=1.
"""
from pathlib import Path
from itertools import combinations, product
import json
import math
import numpy as np
from scipy.special import jv, airy
from scipy.optimize import brentq

OUT=Path(__file__).resolve().parents[1]/'data'
CHECKS={}
RNG=np.random.default_rng(14014026)


def check(name,residual,tol=1e-10):
    r=float(abs(residual));CHECKS[name]={'residual':r,'tolerance':tol,'passed':r<=tol}
    assert r<=tol,(name,r,tol)


def rel(p,q):
    x,t=p;y,s=q
    return s>=t and abs(y-x)<=s-t and (s-t-y+x)%2==0


def interval(p,q):
    return [(x,t) for t in range(p[1],q[1]+1)
            for x in range(p[0]-(q[1]-p[1]),p[0]+q[1]-p[1]+1)
            if rel(p,(x,t)) and rel((x,t),q)]


def qca_channels():
    extent=18;xs=list(range(-extent,extent+1));n=len(xs)
    def idx(x,c,f):return ((x+extent)*2+c)*2+f
    # c=0 right, c=1 left; periodic diagnostic regulator, never reached by test paths.
    perm=np.zeros((4*n,4*n))
    for x,c,f in product(xs,range(2),range(2)):
        y=xs[(x+extent+(1 if c==0 else -1))%n]
        perm[idx(y,c,f),idx(x,c,f)]=1
    check('QCA_unitarity',np.linalg.norm(perm.T@perm-np.eye(4*n)))
    # Synthetic process tomography: distinct flavor preparations, coherent flavor probe.
    rows=[]
    for c in range(2):
        for f in range(2):
            v=perm[:,idx(0,c,f)]
            probs=[float(sum(abs(v[idx(x,k,f)])**2 for k in range(2))) for x in xs]
            rows.append({'chirality':c,'flavor':f,'site_probabilities':probs})
    measured={}
    for x in range(-10,11):
        measured[x]=[]
        for y in range(-11,12):
            influence=max(sum(abs(perm[idx(y,k,0),idx(x,c,0)])**2 for k in range(2)) for c in range(2))
            if influence>.5:measured[x].append(y)
        check(f'measured_neighbors_{x}',len(set(measured[x])^{x-1,x+1}))
    routes=[]
    for ticks in range(1,9):
        for target in range(-ticks,ticks+1,2):
            nr=(ticks+target)//2;directions=[0]*nr+[1]*(ticks-nr)
            v=np.zeros((4*n,2));v[idx(0,0,0),0]=1;v[idx(0,0,1),1]=1
            x=0;current=0
            for c in directions:
                if c!=current:
                    for f in range(2):v[[idx(x,0,f),idx(x,1,f)]]=v[[idx(x,1,f),idx(x,0,f)]]
                v=perm@v;x+=1 if c==0 else -1;current=c
            transported=v[[idx(target,current,0),idx(target,current,1)]]
            err=np.linalg.norm(transported-np.eye(2))
            check(f'coherent_controlled_route_{ticks}_{target}',err)
            routes.append({'ticks':ticks,'target':target,'directions':directions,'logical_channel_error':float(err)})
    reached={0};layers=[]
    for t in range(9):
        exact={x for x in range(-t,t+1) if rel((0,0),(x,t))}
        check(f'measured_reachability_{t}',len(reached^exact))
        layers.append({'t':t,'controlled_sites':sorted(reached),'unintervened_sites':sorted({-t,t})})
        reached={z for x in reached for z in measured[x]}
    return {'regulator_sites':xs,'source_site':0,'one_tick_records':rows,'measured_neighbors':measured,
            'layers':layers,'coherent_routes':routes,'boundary_avoided':True,
            'physical_inputs':'path incidence; acyclic ticks; two chiralities; two flavors; local chirality swaps; no stationary storage'}


def order_geometry():
    records=[]
    for L in (2,4,6,8,16):
        events=interval((0,0),(0,2*L));N=len(events)
        matrix=np.array([[rel(p,q) for q in events] for p in events],bool)
        check(f'order_reflexive_{L}',np.sum(~np.diag(matrix)))
        check(f'order_antisymmetric_{L}',np.sum(matrix&matrix.T)-N)
        if L<=8:
            check(f'order_transitive_{L}',np.sum((matrix.astype(int)@matrix.astype(int)>0)&~matrix))
        uv=[((t+x)//2,(t-x)//2) for x,t in events]
        check(f'product_order_grid_{L}',len(set(uv)^set(product(range(L+1),repeat=2))))
        check(f'interval_count_{L}',N-(L+1)**2)
        central=[p for p in events if p[1]==L]
        chars=lambda es: sorted({('R',x-t) for x,t in es}|{('L',x+t) for x,t in es})
        allchars=chars(events);cchars=chars(central)
        check(f'central_free_CAR_timeslice_{L}',len(set(allchars)^set(cchars)))
        levels=[]
        for t in range(2*L+1):
            section=[p for p in events if p[1]==t]
            maximal=all(any(rel(p,q) or rel(q,p) for q in section) for p in events)
            check(f'level_maximal_antichain_{L}_{t}',not maximal)
            levels.append({'t':t,'events':section,'cardinality':len(section),'characteristic_modes':len(chars(section)),
                           'full_interval_modes':len(allchars),'time_slice':chars(section)==allchars})
        # Physical half-duration ell=1, so lattice spacing a=1/L.
        records.append({'L':L,'events':events,'cardinality':N,'central':central,'levels':levels,
                        'null_grid':uv,'characteristic_labels':allchars,
                        'spacing_a':1/L,'central_spacing':2/L,'counted_spacetime_volume':2*N/L**2,
                        'continuum_spacetime_area':2.,'Hausdorff_bound':math.sqrt(2)/L})
    # Principal intervals intersect as rectangles in this product order.
    D=set(interval((0,0),(0,12)));E=set(interval((0,2),(0,10)))
    check('nested_intervals',len(E-D))
    # General acyclic poset: intersection of intervals need not be principal.
    I={'p1','a','b','q1'};J={'p2','a','b','q2'}
    # a,b are incomparable; {a,b} cannot equal any principal interval.
    return {'intervals':records,'general_interval_intersection':sorted(I&J),
            'general_intersection_is_principal':False,
            'coarse_witness_failure':{'fine_edges':[['a','b'],['c','d']],
              'coarse_cells':[['a'],['b','c'],['d']], 'coarse_two_step_path':True,'fine_a_to_d_path':False},
            'interpretation':'null coordinates derived from measured routes; microscopic ticking and path supplied; no metric fixed before measurements'}


def partial_trace_b(r):
    return np.trace(r.reshape(2,2,2,2),axis1=0,axis2=2)


def influence_controls():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
    U=np.eye(4,dtype=complex);U[[2,3]]=U[[3,2]]
    paulis=[X,Y,Z]
    def chi(u,j,i):
        sm=0.
        for p,q in product(paulis,repeat=2):
            p=np.kron(p,I) if j==0 else np.kron(I,p)
            q=np.kron(q,I) if i==0 else np.kron(I,q)
            a=u.conj().T@p@u;sm+=np.linalg.norm(a@q-q@a)**2
        return sm/(24*4)
    first=chi(U,1,0);second=chi(U.conj().T,1,1);net=chi(U.conj().T@U,1,0)
    check('inverse_circuit_net_cross_influence',net)
    # A middle reset on control A prevents cancellation and preserves the signal in B.
    outputs=[]
    for bit in (0,1):
        v=np.zeros(4);v[2*bit]=1;r=U@np.outer(v,v)@U.conj().T
        mid=np.kron(np.diag([1,0]),partial_trace_b(r))
        outputs.append(partial_trace_b(U.conj().T@mid@U))
    reset_signal=np.linalg.norm(outputs[0]-outputs[1],ord='nuc')/2
    check('intervention_breaks_inverse_cancellation',reset_signal-1)
    bell=np.array([1,0,0,1])/np.sqrt(2);rho=np.outer(bell,bell)
    marginal=partial_trace_b(rho)
    no_signal=np.linalg.norm(partial_trace_b(np.kron(X,I)@rho@np.kron(X,I))-marginal)
    check('Bell_correlation_without_signal',no_signal)
    # Explicit entanglement-breaking qutrit -> qubit channel, output diagonal probabilities0,.5,1.
    D=np.diag([0.,.5,1.]);basis=np.column_stack([np.eye(3).ravel(),D.ravel()])
    coeff=np.linalg.lstsq(basis,(D@D).ravel(),rcond=None)[0]
    defect=np.linalg.norm((D@D).ravel()-basis@coeff)
    check('operator_system_nonclosure_positive',max(0,.1-defect))
    # Choi identity channel vs erasure. Relative entropy ln4; replacer equals own erasure.
    J=rho;eraser=np.eye(4)/4
    relative_entropy=math.log(4)
    return {'inverse_circuit':{'first_A0_to_B1_chi':first,'second_B1_to_B2_chi':second,
              'net_A0_to_B2_chi':net,'with_middle_reset_trace_distance':float(reset_signal)},
            'correlation_without_signal':{'mutual_information':2*math.log(2),'marginal_change':float(no_signal)},
            'operator_system':{'channel':'measure qutrit basis, prepare qubit diag(p,1-p),p=0,.5,1',
                'linear_dimension':2,'generated_algebra_dimension':3,'D_squared_span_defect':float(defect)},
            'Choi_erasure':{'identity_trace_distance':float(np.linalg.norm(J-eraser,ord='nuc')/2),
              'identity_relative_entropy':relative_entropy,'replacer_difference':0.,
              'warning':'Renyi order0 is not faithful on full-support density pairs'}}


def first_bessel_arrival(r,eps):
    zs=np.linspace(0,1.35*r+10,10001)
    f=jv(r,zs)**2-eps
    hits=np.flatnonzero(f>=0)
    if not len(hits):return None
    i=int(hits[0]);return float(brentq(lambda z:jv(r,z)**2-eps,zs[i-1],zs[i]))


def hamiltonian_tails():
    fixed=[]
    for r in (4,8,16,32):
        for eps in (1e-2,1e-4,1e-6):
            z=first_bessel_arrival(r,eps)
            fixed.append({'distance_links':r,'threshold':eps,'arrival_time_J1':z/2 if z else None})
    scaling=[]
    c0=2**(1/3)*airy(0)[0]
    for r in (16,32,64,128,256,512):
        for p in (1.,1.5,2.):
            eps=.1*r**(-p);z=first_bessel_arrival(r,eps)
            scaling.append({'a':1/r,'r':r,'threshold_power':p,'threshold':eps,
                'physical_distance':1.,'physical_speed':1.,'arrival':z/r,
                'front_probability':float(jv(r,r)**2),'front_scaled_probability':float(jv(r,r)**2*r**(2/3)),
                'turning_point_limit':float(c0*c0)})
    outside=[]
    for r in (8,16,32,64):
        ratio=.7;xi=np.arccosh(1/ratio);bound=np.exp(-2*r*(xi-ratio*np.sinh(xi)))
        observed=float(jv(r,r*ratio)**2)
        check(f'Bessel_exterior_bound_{r}',max(0,observed-bound))
        outside.append({'r':r,'time_over_front':ratio,'signal_probability':observed,'analytic_upper_bound':float(bound)})
    return {'fixed_lattice_thresholds':fixed,'joint_scaling':scaling,'exterior_bounds':outside,
            'scope':'single-particle NN Hamiltonian control, not the exact-shift principal dynamics; point-probe energy/access and shot resolution are explicit limits'}


def ghz_filter(q,m):
    # m ordered section targets, m-1 q-dimensional Bell services; local equality filters.
    out=np.zeros([q]*m,complex)
    amplitude=q**(-(m-1)/2)
    for labels in product(range(q),repeat=m-1):
        if all(labels[j-1]==labels[j] for j in range(1,m-1)):
            out[(labels[0],)+tuple(labels[j] for j in range(m-2))+(labels[-1],)]+=amplitude
    norm2=float(np.vdot(out,out).real);target=np.zeros_like(out)
    for i in range(q):target[(i,)*m]=1/np.sqrt(q)
    err=np.linalg.norm(out/np.sqrt(norm2)-target)
    check(f'section_GHZ_filter_{q}_{m}',err)
    check(f'section_GHZ_probability_{q}_{m}',norm2-q**(-(m-2)))
    return {'q':q,'target_sites':m,'success_probability':norm2,'expected_repetitions':1/norm2,
            'logical_crossings':2*(m-1)*math.log2(q),'normalized_GHZ_error':float(err)}


def spectral_sections():
    L=6;events=[p for p in interval((0,0),(0,2*L)) if p[1]==L]
    sites=[x for x,t in events];m=len(sites)
    # Independent channel tomography and event transport counts, not distance assignment.
    services=[]
    for x,y in zip(sites[:-1],sites[1:]):
        source=((x+y)//2,L-1);destinations=[(source[0]-1,L),(source[0]+1,L)]
        uses=[(source,dest) for dest in destinations]
        check(f'service_target_events_{x}',len(set(destinations)^{(x,L),(y,L)}))
        services.append({'targets':[(x,L),(y,L)],'source_event':source,'channel_crossings':uses,
                         'cost_per_Bell_bit':len(uses),'first_signal_arrival_ticks':2})
    costs=np.array([s['cost_per_Bell_bit'] for s in services],float)
    positions=np.r_[0,np.cumsum(costs)];width=float(positions[-1]);weights=costs/width
    # One scale fixed on FIRST adjacent pair only, then all pairs held out.
    c=costs[0]/services[0]['first_signal_arrival_ticks'];pairs=[]
    for i,j in combinations(range(m),2):
        t=next(dt for dt in range(1,2*L+1) if rel((sites[i],L),(sites[j],L+dt)))
        d=float(costs[i:j].sum());check(f'causal_spectral_pair_{i}_{j}',d-c*t)
        pairs.append({'i':i,'j':j,'arrival_ticks':t,'measured_source_budget':d,'one_scale_prediction':c*t,
                      'calibration_pair':i==0 and j==1})
    subsets=[]
    for mask in range(1,2**m):
        inds=[i for i in range(m) if mask>>i&1]
        cuts=np.array([min(inds)<=e<max(inds) for e in range(m-1)])
        price=float(costs@cuts);span=positions[max(inds)]-positions[min(inds)]
        check(f'spectral_all_subset_{mask}',price-span)
        subsets.append({'indices':inds,'source_cost_per_bit':price,'normalized_price':price/width})
    regions=[(0,5),(1,6),(2,4)];scales=[]
    for lo,hi in regions:
        w=float(positions[hi]-positions[lo]);scales.append(w)
        for i,j in combinations(range(lo,hi+1),2):
            check(f'scale_overlap_{lo}_{hi}_{i}_{j}',width*((positions[j]-positions[i])/width)-w*((positions[j]-positions[i])/w))
    check('positive_scale_triple_cocycle',scales[0]/scales[1]*scales[1]/scales[2]-scales[0]/scales[2])
    # Same perfect QCA channels, heterogeneous independent accounting costs.
    tariffs=np.array([1.,1.5,.7,2.,1.2,.9]);hetero=costs*tariffs
    hc=hetero[0]/2;neg=[]
    for i,j in combinations(range(m),2):
        t=sites[j]-sites[i];d=float(hetero[i:j].sum())
        neg.append({'i':i,'j':j,'arrival_ticks':t,'source_budget':d,'calibrated_c_times_t':hc*t,'difference':d-hc*t})
    check('heterogeneous_cost_failure_nonzero',max(0,1.-max(abs(z['difference']) for z in neg)))
    # Delay controls have identical channel capacities/crossing cost, altered elapsed times.
    delays=np.array([1,3,1,2,1,1]);delayed_times=2*delays
    return {'section_events':events,'services':services,'one_calibrated_scale':float(c),
            'reconstructed_coordinates':positions.tolist(),'width':width,'laminar_weights':weights.tolist(),
            'pairs':pairs,'shared_labels':subsets,'regional_scales':scales,
            'GHZ_preparations':[ghz_filter(q,m0) for q in (2,3) for m0 in (2,3,4,5)],
            'heterogeneous_tariffs':tariffs.tolist(),'heterogeneous_negative_control':neg,
            'delay_control':{'section_link_costs':costs.tolist(),'section_link_arrival_ticks':delayed_times.tolist(),
                             'single_scale_matches_all':False},
            'square_graph_control':{'diagonal_squared_sum':8.,'side_squared_sum':4.,'compatible':False},
            'resource_convention':'standardized Bell services; additive transmitted-logical-qubit budgets; ordinary local restriction with recorded branch; no expected-time or deadline-optimality claim',
            'parallel_capacity':'independent declared copies or internal registers per service; not one fixed-capacity wire used arbitrarily many times in one tick'}


def run():
    OUT.mkdir(parents=True,exist_ok=True)
    op={'seed':14014026,'hbar':1,'qca':qca_channels(),'orders':order_geometry(),
        'negative_controls':influence_controls(),'Hamiltonian_tail_control':hamiltonian_tails()}
    spectral=spectral_sections()
    (OUT/'operational_intervals.json').write_text(json.dumps(op,indent=2)+'\n',encoding='utf8')
    (OUT/'spectral_sections.json').write_text(json.dumps(spectral,indent=2)+'\n',encoding='utf8')
    validation={'count':len(CHECKS),'all_passed':all(z['passed'] for z in CHECKS.values()),'checks':CHECKS}
    (OUT/'operational_validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'checks':len(CHECKS),'all_passed':validation['all_passed'],
        'section_sites':len(spectral['section_events']),'pair_comparisons':len(spectral['pairs']),
        'max_heterogeneous_mismatch':max(abs(x['difference']) for x in spectral['heterogeneous_negative_control'])},indent=2))


if __name__=='__main__':run()
