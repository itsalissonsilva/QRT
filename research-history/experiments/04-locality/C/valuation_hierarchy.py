"""Independent composition and heat-spectrum controls for the V_k proposal.

These are classical convex geometry/Dirichlet spectrum calculations, NOT
quantum tensor spectral points. Lengths use a fixed reference unit.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad


def box_intrinsic(lengths):
    coefficients = np.array([1.])
    for length in lengths:
        coefficients = np.convolve(coefficients, [1., length])
    return coefficients


def segment_wills(length, t):
    # Integrate the two Gaussian tails separately from the constant interior.
    tail = quad(lambda x: np.exp(-np.pi*x*x), 0, np.inf)[0]
    return t*length + 2*tail


def rectangle_heat(a, b, t, modes=1000):
    j = np.arange(1, modes+1)
    return float(np.exp(-t*(np.pi*j/a)**2).sum()
                 * np.exp(-t*(np.pi*j/b)**2).sum())


def run():
    a,b = 1.3,2.1
    rows=[]
    for t in (.02,.01,.005):
        heat=rectangle_heat(a,b,t)
        area=a*b/(4*np.pi*t)
        boundary=-2*(a+b)/(8*np.sqrt(np.pi*t))
        rows.append({'t':t,'heat_trace':heat,'corner_remainder':heat-area-boundary,
                     'predicted_corner':.25,'error':abs(heat-area-boundary-.25)})
    t=.7
    coeff=box_intrinsic([a,b])
    return {'lengths':[a,b],'box_intrinsic_volumes':coeff.tolist(),
            'wills_parameter':t,'wills_integral_product':segment_wills(a,t)*segment_wills(b,t),
            'wills_polynomial':float(np.polynomial.polynomial.polyval(t,coeff)),
            'V2_additive_price_obstruction':{'sum_segment_V2':0.,'rectangle_V2':a*b},
            'dirichlet_rectangle':rows,
            'interpretation':'graded Cartesian-product law; no tensor-to-body functor supplied'}


if __name__=='__main__':
    out=run()
    (Path(__file__).parent/'results'/'valuation_hierarchy.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out,indent=2))
