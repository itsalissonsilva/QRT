"""Exact finite controls for the norm bound, approximation defects and preparation."""
from common6 import *
def run():
    bell=np.array([1,0,0,1])/np.sqrt(2);b=np.outer(bell,bell)
    basis=[kron(v,I2) for v in hermitian_basis(2)]
    rows=[]
    for lam in (0.,.02,.1,.4,.8,.99):
        rho=lam*b+(1-lam)*np.eye(4)/4
        root=matrix_function(rho,np.sqrt);x=kron(Z,Z)
        epsilon=np.linalg.svd(rho-np.eye(4)/4,compute_uv=False).sum()
        q=np.column_stack([vec(v@root) for v in basis])
        coeff=np.linalg.lstsq(q,vec(x@root),rcond=None)[0]
        y=sum(c*v for c,v in zip(coeff,basis));z=x
        a=np.linalg.norm(z@root);dist=np.linalg.norm((z-y)@root)
        cross=abs(np.trace(rho@y.conj().T@z))
        rows.append(dict(lambda_=lam,epsilon=float(epsilon),distance=float(dist),
           analytic_distance=float(np.sqrt(1-lam*lam)),a=float(a),y_norm=float(np.linalg.norm(y,2)),
           cross=float(cross),cross_bound=float(epsilon*np.linalg.norm(y,2)),
           quadratic_bound=float(epsilon*np.linalg.norm(y,2)+dist*a),
           cyclic_rank=int(np.linalg.matrix_rank(q)),ambient_dimension=16))
    defects=[]
    # F_q = D_q on the A factor after exact tracial expectation.
    for q in (0.,.3,.8,1.):
        f=lambda x:q*depolarize_factor(x,(2,2),1)+(1-q)*np.trace(x)*np.eye(4)/4
        x=y=kron(X,I2);z=x-f(x)
        defects.append(dict(q=q,state_error=0.,inner=float(abs(np.trace(y@z)/4)),
             bimodule_witness=float(np.linalg.norm(f(y@x)-y@f(x),2)),
             projection_witness=float(np.linalg.norm(f(f(x))-f(x),2)),
             fixing_witness=float(np.linalg.norm(f(x)-x,2))))
    resources=[dict(epsilon=e,target_norm=1.,vector_error=.1,x_norm=1.,
       operator_norm_lower=.9/e,postselection_probability_upper=min(1.,(1.1*e/.9)**2),
       interpretation='Conditional inequality only; no family saturating it is asserted')
       for e in (.1,.03,.01,.003)]
    return dict(exact_expectations=rows,approximate_maps=defects,conditional_resource_bounds=resources,
      scope='Finite controls are not common-standard proper inclusions. The fixed-inclusion gap is proved analytically in WP6A.')
if __name__=='__main__':save6('quantitative_obstruction',run())
