"""Independent leaf ground states, resource rods, and routed-source subdivision.

Two input ports, four deterministic daughters, a two-dimensional aperture.
This is a finite composition-sector test. All logarithms are natural.
"""
import json
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent
X = (.2, .4)
W = (.25, .75)
ROUTE = ((0, 0, 0, 1), (0, 0, 1, 1))
PI = (2/3, 1/3)


def ground_population(x, bias):
    # H = I-|psi><psi| - bias*n_left on span(00,11).
    z = 1 - 2*x - bias
    return (1-z/math.hypot(z, 2*math.sqrt(x*(1-x))))/2


def binary_entropy(p):
    return -p*math.log(p)-(1-p)*math.log1p(-p)


def read_port(port, bias):
    pops = [ground_population(x, bias if i == port else 0.) for i,x in enumerate(X)]
    complete = -sum(binary_entropy(p) for p in pops)
    calibration = 1-sum(w*x for w,x in zip(W,X))
    width = (1-sum(w*p for w,p in zip(W,pops)))/calibration
    return complete,width


def derivative(port, step):
    plus,minus = read_port(port,step),read_port(port,-step)
    return [(p-m)/(2*step) for p,m in zip(plus,minus)]


def routed_species(seed,depth):
    nodes=[seed]
    for _ in range(depth):
        nodes=[child for parent in nodes for child in ROUTE[parent]]
    return nodes


def main():
    x_slopes=[2*x*(1-x) for x in X]
    p0=1-sum(w*x for w,x in zip(W,X))
    analytic_c=[-b*math.log((1-x)/x) for x,b in zip(X,x_slopes)]
    analytic_a=[-w*b/p0 for w,b in zip(W,x_slopes)]
    eta=sum(p*c for p,c in zip(PI,analytic_c))/sum(p*a for p,a in zip(PI,analytic_a))
    delta=[derivative(i,1.e-5) for i in range(2)]
    check=max(max(abs(d[0]-c),abs(d[1]-a)) for d,c,a in zip(delta,analytic_c,analytic_a))
    assert check<1e-9
    initial=max(abs(c-eta*a) for c,a in zip(analytic_c,analytic_a))
    levels=[]
    for depth in range(8):
        screens=[]
        for seed in range(2):
            nodes=routed_species(seed,depth)
            c=math.fsum(delta[node][0] for node in nodes)/len(nodes)
            a=math.fsum(delta[node][1] for node in nodes)/len(nodes)
            screens.append(dict(entrance=seed,completion=c,area=a,defect=c-eta*a))
        expected=initial*(.25**depth)
        assert abs(max(abs(r["defect"]) for r in screens)-expected)<1.e-9
        levels.append(dict(depth=depth,leaves=4**depth,ports=screens,
                           predicted_maximum_defect=expected))
    result=dict(flat_occupations=X,gate_weights=W,daughter_map=ROUTE,
                stationary_port_fractions=PI,flat_completion_slopes=analytic_c,
                flat_area_slopes=analytic_a,eta=eta,leaf_numerical_error=check,
                leaf_ratios=[c/a for c,a in zip(analytic_c,analytic_a)],levels=levels)
    (HERE/"refinement_test.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print("eta",eta,"leaf ratios",result["leaf_ratios"],"defects",initial,expected)


if __name__=="__main__":
    main()
