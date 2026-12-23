"""Integer simplicial replicas and analytic continuation of the hinge defect.

Off-shell fixed-wedge covers; this does NOT solve the LM saddle equations.
"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from geometry import replica_join, curvature, content


def run():
    G=.7
    out={'G':G,'units':'hbar=c=k_B=1','cover':'fixed local sectors; cone angle 2*pi*n'}
    for d in (3,4):
        rows=[]
        for n in (1,2,3,4):
            ss,ll,h=replica_join(d,n)
            z=curvature(ss,ll)
            volume=content(h,ll)
            action=-z['alternating']/(4*G)
            if n==1: I1=action
            rows.append({'n':n,'simplices':len(ss),'action':action,
                         'identity_error':z['identity_error'],
                         'replica_excess':action-n*I1,
                         'predicted_excess':(n-1)*volume/(4*G),
                         'error':abs(action-n*I1-(n-1)*volume/(4*G))})
        # The geometry gives I(n)=n I(1)+(n-1) V/(4G). Do not finite-difference
        # the integer sequence as if that established a unique continuation.
        I=lambda n:n*I1+(n-1)*volume/(4*G)
        step=1e-5
        S=(I(1+step)-I(1-step))/(2*step)-I(1)
        out[str(d)]={'hinge_measure':volume,'entropy':S,'expected':volume/(4*G),
                     'derivative_error':abs(S-volume/(4*G)),'integer_covers':rows}
    # A microscopic density matrix replica identity, independent of geometry.
    p=np.array([.57,.28,.15]); K=-np.log(p)
    zn=lambda n:float(np.sum(p**n))
    h=1e-5
    entropy=float(-p@np.log(p))
    rep=-(np.log(zn(1+h))-np.log(zn(1-h)))/(2*h)
    fisher=(np.log(zn(1+h))-2*np.log(zn(1))+np.log(zn(1-h)))/h**2
    out['microscopic_example']={'probabilities':p.tolist(),'entropy':entropy,
        'replica_entropy':rep,'error':abs(rep-entropy),
        'modular_variance':float(p@K**2-(p@K)**2),'log_Z_second_derivative':fisher,
        'same_rank_different_entropy':[float(-q@np.log(q)) for q in (p,np.ones(3)/3)]}
    return out

if __name__=='__main__':
    out=run(); dest=Path(__file__).parent/'results'; dest.mkdir(exist_ok=True)
    (dest/'replica_bridge.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out,indent=2))
