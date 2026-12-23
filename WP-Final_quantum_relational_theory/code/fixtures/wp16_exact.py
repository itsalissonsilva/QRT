"""Immutable selected exact-arithmetic function extracted for Final-only reproduction."""
from fractions import Fraction
from math import isqrt
CHECKS=[]

def exact_ratio_certificate():
    """Rational enclosures prove the two path ratios differ, without floats.

    exp(x) lies between its degree-N Taylor sum and that sum plus
    t_(N+1)/(1-x/(N+2)): successive positive tail ratios are bounded by
    x/(N+2). Rational outward rounding retains this rigorous enclosure.
    Integer square roots give bounds for the independently reconstructed A.
    """
    def point(a):
        a=Fraction(a)
        return (a,a)
    def add(a,b):
        return (a[0]+b[0],a[1]+b[1])
    def neg(a):
        return (-a[1],-a[0])
    def sub(a,b):
        return add(a,neg(b))
    def mul(a,b):
        values=[x*y for x in a for y in b]
        return (min(values),max(values))
    def div(a,b):
        assert b[1]<0 or b[0]>0
        return mul(a,(1/b[1],1/b[0]))
    def outward(a,places):
        scale=10**places
        lo=(a[0]*scale).__floor__()
        hi=(a[1]*scale).__ceil__()
        return (Fraction(lo,scale),Fraction(hi,scale))
    def exp_bounds(x,degree=40):
        term=Fraction(1);total=term
        for k in range(1,degree+1):
            term=term*x/k
            total+=term
        next_term=term*x/(degree+1)
        assert 0<=x<Fraction(degree+2)
        upper=total+next_term/(1-x/Fraction(degree+2))
        return outward((total,upper),18)
    def sqrt_bounds(a,places=14):
        scale=10**places
        assert a[0]>0
        lo=isqrt((a[0].numerator*scale*scale)//a[0].denominator)
        hi=isqrt((a[1].numerator*scale*scale)//a[1].denominator)+1
        result=(Fraction(lo,scale),Fraction(hi,scale))
        assert result[0]**2<=a[0] and result[1]**2>=a[1]
        return result
    def serialize(a):
        return [str(x) for x in a]
    def exact_check(name,condition):
        CHECKS.append({"name":name,"error":0 if condition else 1,
                       "tolerance":0,"passed":bool(condition),
                       "arithmetic":"exact rational comparisons"})
        if not condition:
            raise AssertionError(name)

    xs=[Fraction(12,25),Fraction(22,25),Fraction(34,25)]
    exponentials=[exp_bounds(x) for x in xs]
    one=point(1);two=point(2)
    # p=1/(1+exp(x)), r=1/(1-p/2)=2(1+exp(x))/(1+2exp(x)).
    rs=[div(mul(two,add(one,e)),add(one,mul(two,e))) for e in exponentials]
    ss=add(add(rs[0],rs[1]),rs[2])
    area=sqrt_bounds(mul(mul(ss,rs[0]),mul(rs[1],rs[2])))
    inverses=[div(one,r) for r in rs]
    ratios=[]
    for first in [0,1]:
        # Fixed-s paths v=e_first-e_2; x_i=beta epsilon_i.
        entropy_numerator=sub(mul(point(xs[first]),mul(inverses[first],inverses[first])),
                              mul(point(xs[2]),mul(inverses[2],inverses[2])))
        ratio=div(mul(point(4),entropy_numerator),
                  mul(area,sub(inverses[first],inverses[2])))
        ratios.append(outward(ratio,10))
    broad=[(Fraction(1474,100),Fraction(1476,100)),
           (Fraction(1718,100),Fraction(1720,100))]
    for j,(actual,target) in enumerate(zip(ratios,broad),1):
        exact_check("rational path ratio enclosure "+str(j),
                    target[0]<actual[0] and actual[1]<target[1])
    exact_check("rational path ratios strictly separated",ratios[0][1]<ratios[1][0])
    return {"method":"Fraction arithmetic; positive exponential Taylor remainder and integer square-root bounds",
            "taylor_degree":40,"beta_times_gaps":[str(x) for x in xs],
            "exp_bounds":list(map(serialize,exponentials)),
            "service_r_bounds":list(map(serialize,rs)),"area_bounds":serialize(area),
            "ratio_enclosures":list(map(serialize,ratios)),
            "broad_certified_intervals":list(map(serialize,broad)),
            "strict_separation":True,
            "scope":"Exact analytic path slopes at t=0; excludes every scalar eta on the common domain."}
