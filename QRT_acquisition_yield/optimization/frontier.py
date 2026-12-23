"""Single-commodity primal/dual, simultaneous terminal labels, and a pure-pair star."""
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse.csgraph import shortest_path
from scipy.stats import binom


ROOT = Path(__file__).resolve().parent
EDGES = [(0, 1), (1, 3), (0, 2), (2, 3), (1, 2)]
RATE = np.array([2., 2.4, 3.2, 1.6, 2.8])
STOCK = np.array([.6, 1.2, .36, .74, .22])
CAP = np.array([10., 12., 10., 10., 4.])
INC = np.zeros((4, len(EDGES)))
for i, (s, t) in enumerate(EDGES):
    INC[s, i], INC[t, i] = 1., -1.
DEMAND = np.array([1., 0., 0., -1.])
D = len(EDGES)
EYE = np.eye(D)


def linear(c, A, b, B=None, d=None, bounds=(0, None)):
    res = linprog(c, A_ub=A, b_ub=b, A_eq=B, b_eq=d, bounds=bounds, method="highs")
    if not res.success:
        raise ValueError(res.message)
    return res


def priced(amount, stock=STOCK):
    res = linear(np.r_[np.zeros(2*D), RATE], np.c_[EYE, EYE, -EYE], stock,
                 np.c_[INC, -INC, 0*INC], amount*DEMAND,
                 [(0, None)]*(2*D)+[(0, x) for x in CAP])
    return res.fun, res.x[2*D:]


def dual(amount, stock=STOCK):
    # Variables are terminal potentials, nonnegative total jumps and cap overflow.
    a = np.block([[INC.T,-EYE,0*EYE],[-INC.T,-EYE,0*EYE],[0*INC.T,EYE,-EYE]])
    res = linear(np.r_[-amount*DEMAND,stock,CAP],a,np.r_[np.zeros(2*D),RATE],
                 bounds=[(None,None)]*3+[(0,0)]+[(0,None)]*(2*D))
    phi = res.x[:4]
    return -res.fun, phi, abs(INC.T @ phi)


def available(budget, stock):
    res = linear(np.r_[np.zeros(3*D),-1.],
                 np.block([[EYE,EYE,-EYE,np.zeros((D,1))],
                           [np.zeros((1,2*D)),RATE[None,:],np.zeros((1,1))]]),
                 np.r_[stock,budget], np.c_[INC,-INC,0*INC,-DEMAND], np.zeros(4),
                 [(0,None)]*(2*D)+[(0,x) for x in CAP]+[(0,None)])
    return -res.fun


def graph():
    rows = []
    for amount in (.5, 1., 1.4, 2., 3., 8., 14.):
        cost, bought = priced(amount)
        lower, phi, jumps = dual(amount)
        np.testing.assert_allclose(cost,lower,atol=2e-11)
        rows.append(dict(amount=amount,cost=float(cost),dual=float(lower),
                         demand_shadow=float(phi[0]),stock_shadow=jumps.tolist(),bought=bought.tolist()))
    d0, step = 2., 1e-5
    p, _ = priced(d0)
    free_change = np.array([.31,-.27,.52,.37,.11])
    delta_p = (priced(d0,STOCK+step*free_change)[0]-priced(d0,STOCK-step*free_change)[0])/(2*step)
    delta_y = (available(p,STOCK+step*free_change)-available(p,STOCK-step*free_change))/(2*step)
    _, phi, jumps = dual(d0)
    delta_length = (dual(d0,STOCK+step*free_change)[1][0]-dual(d0,STOCK-step*free_change)[1][0])/(2*step)
    assert abs(delta_p+phi[0]*delta_y)<1e-7 and abs(delta_p+jumps@free_change)<1e-7
    assert abs(delta_p)>.1 and abs(delta_length)<1e-9
    return dict(edges=EDGES,prices=RATE.tolist(),stocks=STOCK.tolist(),purchase_caps=CAP.tolist(),rows=rows,
                heldout=dict(operating_demand=d0,budget=p,stock_perturbation=free_change.tolist(),
                             cost_change=float(delta_p),yield_change=float(delta_y),
                             marginal_price=float(phi[0]),marginal_price_change=float(delta_length)))


def tripod():
    # Validate the joint three-terminal cut certificate on an irregular graph, not a literal star.
    mat=np.zeros((4,4))
    for (a,b),r in zip(EDGES,RATE):
        mat[a,b]=mat[b,a]=r
    distances=shortest_path(mat,directed=False)
    terminals=(0,2,3)
    lam=[]
    for i in terminals:
        j,k=(n for n in terminals if n!=i)
        lam.append((distances[i,j]+distances[i,k]-distances[j,k])/2)
    heights=np.maximum(0,np.array(lam)[:,None]-distances[np.array(terminals),:])
    use=np.abs(heights@INC).sum(axis=0)
    assert np.all(use<=RATE+1e-12)
    quantities=[.7,1.23,.42]
    routed=bound=0.
    for (i,j),qty in zip(combinations(range(3),2),quantities):
        routed+=qty*distances[terminals[i],terminals[j]]
        bound+=qty*(lam[i]+lam[j])
    np.testing.assert_allclose(routed,bound)
    return dict(terminals=terminals,balanced_cut_lengths=lam,demands=quantities,
                integrated_edge_prices=use.tolist(),routed_cost=float(routed),lower_bound=float(bound))


def H(p):
    return -p*np.log(p)-(1-p)*np.log1p(-p)


def star_outputs(prob,xi=.8,physical_pairs=1):
    entropy=H(prob)
    flows=physical_pairs*entropy/np.log(2)
    end=min(flows.sum()/2,flows.sum()-max(flows))
    arms=xi*np.log(2)/entropy
    l01=arms[0]+arms[1]
    l02=arms[0]+arms[2]
    l12=arms[1]+arms[2]
    cross=(l01*l01+l02*l02-l12*l12)/2
    gram=np.array([[l01*l01,cross],[cross,l02*l02]])
    area=np.sqrt(np.linalg.det(gram))/2
    return np.r_[physical_pairs*entropy.sum(),end,area,gram[0,0],gram[0,1],gram[1,1]]


def finite_pairing(n,p):
    k=np.arange(n+1)
    prob=binom.pmf(k,n,p)
    dprob=prob*(k-n*p)/(p*(1-p))
    # Integer-safe rounding near powers of two, using exact integer combinatorics.
    from math import comb
    bits=np.array([comb(n,int(i)).bit_length()-1 for i in k])
    labels,idx=np.unique(bits,return_inverse=True)
    weights=np.bincount(idx,weights=prob)
    derivatives=np.bincount(idx,weights=dprob)
    b,c=labels[:,None],labels[None,:]
    joint=weights[:,None]*weights[None,:]
    y=dy=0.
    for a,m,dm in zip(labels,weights,derivatives):
        tot=a+b+c
        matched=np.minimum(tot//2,tot-np.maximum(a,np.maximum(b,c)))
        value=(matched*joint).sum()
        y+=m*value
        dy+=dm*value
    return dict(copies=n,destination_bits_per_snapshot=float(y/n),
                double_yield_slope_nats_one_arm=float(2*np.log(2)*dy/n),
                target_slope=float(np.log((1-p)/p)))


def star():
    p=.23
    ref=np.array([p,p,p])
    base=star_outputs(ref)
    eta=base[0]/(2*base[2])
    step=1e-5
    records=[]
    for vec in [*np.eye(3),np.array([1.,-1.,0.]),np.array([.55,-.25,.92])]:
        derivative=(star_outputs(ref+step*vec)-star_outputs(ref-step*vec))/(2*step)
        predicted=float(eta*derivative[2])
        assert abs(predicted+derivative[0])<1e-8
        assert abs(2*np.log(2)*derivative[1]-derivative[0])<1e-8
        records.append(dict(source=vec.tolist(),completion_slope=float(-derivative[0]),
                            terminal_bits_slope=float(derivative[1]),area_slope=float(derivative[2]),
                            calibrated_area_slope=predicted,price_gram_slope=derivative[3:].tolist()))
    broken=np.array([.17,.24,.33])
    separate=[]
    for vec in np.eye(3):
        der=(star_outputs(broken+step*vec)-star_outputs(broken-step*vec))/(2*step)
        separate.append(float(-der[0]/der[2]))
    return dict(reference_p=p,native_length_per_call=.8,physical_pairs_per_arm=1,
                eta_nats_per_area=float(eta),reference_area=float(base[2]),data=records,
                anisotropic_reference=broken.tolist(),anisotropic_source_specific_ratios=separate,
                actual_block_pairing=[finite_pairing(n,p) for n in (16,32,64,128,256,512)])


if __name__=="__main__":
    result=dict(stock_frontier=graph(),three_terminal_cut=tripod(),pure_factory=star())
    (ROOT/"frontier.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(result["stock_frontier"]["heldout"])
    print(result["pure_factory"]["eta_nats_per_area"],result["pure_factory"]["actual_block_pairing"][-1])
