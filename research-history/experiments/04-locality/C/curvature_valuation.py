"""Targeted 4D valuation, scaling, Schlaefli and nonmanifold checks."""
import json, sys
from pathlib import Path
from itertools import combinations
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from geometry import curvature, content, dihedrals, intrinsic_codim2, kuhn_cube, regular_closed


def run():
    rng=np.random.default_rng(20261127)
    cube,cl=kuhn_cube(4)
    closed,sl=regular_closed(4)
    single=[tuple(range(5))]
    one={e:1.0 for e in combinations(range(5),2)}
    curved={e:l*(1+rng.uniform(-.015,.015)) for e,l in cl.items()}
    # Two 4-simplices meeting ONLY on a triangle: disconnected hinge link.
    bad=[(0,1,2,3,4),(0,1,2,5,6)]
    bl={e:1.0 for s in bad for e in combinations(s,2)}
    cases={'regular_4_simplex':(single,one),'flat_4_cube':(cube,cl),
           'curved_ball_with_boundary':(cube,curved),'closed_curved_S4':(closed,sl),
           'nonmanifold_disconnected_link':(bad,bl)}
    out={}
    for name,(ss,ll) in cases.items():
        z=curvature(ss,ll)
        base=z['alternating']
        z['scaling_errors']={str(a):abs(curvature(ss,{e:a*l for e,l in ll.items()})['alternating']-a*a*base)
                             for a in (.3,2.,7.)}
        z.pop('hinge_data')
        out[name]=z
    # Independent closed-form V2 for a unit regular 4-simplex.
    out['regular_4_simplex']['closed_form_V2']=10*np.sqrt(3)/4*(np.pi-np.arccos(.25))/(2*np.pi)
    # Numerical directional derivatives, central differences, common face lengths.
    direction={e:rng.normal() for e in curved}
    var=[]
    base=curvature(cube,curved)
    for step in (1e-3,1e-4,1e-5):
        plus={e:l+step*direction[e] for e,l in curved.items()}
        minus={e:l-step*direction[e] for e,l in curved.items()}
        schl=[]
        for s in cube:
            ap,am=dihedrals(s,plus),dihedrals(s,minus)
            schl.append(abs(sum(content(h,curved)*(ap[h]-am[h])/(2*step) for h in ap)))
        lhs=(curvature(cube,plus)['regge']-curvature(cube,minus)['regge'])/(2*step)
        rhs=sum(r['defect']*(content(tuple(r['hinge']),plus)-content(tuple(r['hinge']),minus))/(2*step)
                for r in base['hinge_data'])
        var.append({'step':step,'max_simplex_schlaefli_residual':max(schl),
                    'variation_lhs':lhs,'variation_rhs':rhs,'absolute_error':abs(lhs-rhs)})
    out['variation']=var
    return out

if __name__=='__main__':
    out=run(); dest=Path(__file__).parent/'results'; dest.mkdir(exist_ok=True)
    (dest/'curvature_valuation.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out,indent=2))
