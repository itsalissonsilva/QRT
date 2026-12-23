"""State-sensitive graded composition, with an explicit coefficient-monotonicity failure."""
import math
import numpy as np
from common import save

def coefficients(p,kmax=4):
    p=np.asarray(p);p=p[p>0]
    return np.array([np.sum(p*(-np.log(p))**k)/math.factorial(k) for k in range(kmax+1)])

def run():
    p=np.array([.57,.28,.15]);q=np.array([.7,.3])
    cp=coefficients(p);cq=coefficients(q);tensor=coefficients(np.kron(p,q))
    convolution=np.convolve(cp,cq)[:len(cp)]
    direct=coefficients(np.r_[p,q])
    before=np.array([.9,.1]);after=np.array([.5,.5])
    return dict(p=p.tolist(),q=q.tolist(),tensor_coefficients=tensor.tolist(),
      convolution=convolution.tolist(),tensor_error=float(np.max(abs(tensor-convolution))),
      direct_sum_error=float(np.max(abs(direct-cp-cq))),entropy_coefficient=float(cp[1]),
      mixedness_control=dict(before=before.tolist(),after=after.tolist(),
       degree_two_before=float(coefficients(before)[2]),degree_two_after=float(coefficients(after)[2]),
       pointwise=[dict(t=t,before=float(np.sum(before**(1-t))),after=float(np.sum(after**(1-t)))) for t in (.1,.4,.8)]),
      same_filtering_orbit_entropies=[float(cp[1]),float(coefficients(np.ones(3)/3)[1])],
      scope='Positive contractions, ordinary direct sum and tensor product, mixedness preorder; not the original local-restriction tensor spectrum. Coefficients have no derived geometric units.')

if __name__=='__main__':save('graded_invariants',run())
