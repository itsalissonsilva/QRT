"""Independent static three-space Fourier inversion for the separated-source check."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad

HERE=Path(__file__).resolve().parent


def euclidean_tau(q):
    # The integral of the subtracted occupied-empty spectral density on the spacelike axis.
    z=q*q/4.
    static=-np.log(37.)/(24*np.pi**2)
    if z<.001:
        term=z/5-2*z*z/35+8*z**3/315-16*z**4/1155
    else:
        w=np.sqrt(z/(1+z))
        term=np.arcsinh(np.sqrt(z))/w**3-1/w**2-1/3
    return static+term/(12*np.pi**2)


def radial_fourier(r):
    def factor(q):
        # Direct inverse of the static mixed-mass system, on the spacelike axis.
        return .45/((1.15+q*q)*(.68+q*q)-.45**2)*euclidean_tau(q)
    def integral(power,sin_or_cos):
        return quad(lambda q:q**power*factor(q),0,np.inf,weight=sin_or_cos,wvar=r,
                    epsabs=1e-13,limlst=200)[0]
    a=integral(1,"sin")
    b=integral(2,"cos")
    c=integral(3,"sin")
    normal=-2*np.pi*.08/(2*np.pi**2)
    return normal*np.array([a/r,b/r-a/r**2,-c/r-2*b/r**2+2*a/r**3])


def run():
    remote=json.loads((HERE.parent/"selection"/"remote.json").read_text(encoding="utf-8"))
    rows=[]
    for row in remote["profiles"]:
        if row["source"]!="single":
            continue
        d=row["offset"]
        for j in (0,8,16):
            event=row["events"][j]
            x=np.array(event["position"])-np.array([d,0.,0.])
            norm=np.linalg.norm(x)
            costheta=x@row["direction"]/norm
            y0,y1,y2=radial_fourier(norm)
            ordinates=np.array([y0,costheta*y1,costheta**2*y2+(1-costheta**2)*y1/norm])
            archived=np.array(event["completion_slope_curvature"])
            err=max(abs(ordinates-archived))
            assert err<1e-12
            rows.append(dict(offset=d,affine=event["t"],fourier=ordinates.tolist(),
                             pole_and_cut=archived.tolist(),maximum_error=float(err)))
    return rows


if __name__=="__main__":
    out=dict(source_record="../selection/remote.json",points=run())
    (HERE/"audit_remote.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print("Max three-space Fourier residual",max(x["maximum_error"] for x in out["points"]))
