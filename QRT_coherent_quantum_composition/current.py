"""Released FCC fermion pulse: covariance, induced bond hopping, prices, bands and clocks."""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss


HERE = Path(__file__).resolve().parent
I = np.eye(3)
B = np.array([(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)])/np.sqrt(2.)
S = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ALPHA = np.array([np.kron(S[0],x) for x in S])
BETA = np.kron(S[2],np.eye(2))
AXES = np.vstack([I,B[[0,2,4]]])
HUB = np.vstack([np.zeros(3),B[[0,2,4]]])
M = 0.2
COUPLING = .015


def gamma(x):
    return np.einsum("...i,ijk->...jk",x,ALPHA)


def pack(h):
    return np.r_[np.diag(h),np.sqrt(2)*h[[0,0,1],[1,2,2]]]


def reference_shell(a,omega,order=12):
    # Physical local current drive of fixed frequency. Normalize out the common positive radial DOS.
    z,w = leggauss(order)
    phi = 2*np.pi*np.arange(2*order)/(2*order)
    z,phi = np.broadcast_arrays(z[:,None],phi)
    directions = np.stack([np.sqrt(1-z*z)*np.cos(phi), np.sqrt(1-z*z)*np.sin(phi), z],-1).reshape(-1,3)
    weight = np.repeat(w,2*order)
    projection = directions@B.T
    energy = omega/2
    target = np.sqrt(energy**2-M**2)
    radius = np.full(len(weight),target)
    g = 1/(4*a)
    for _ in range(5):
        phase = a*radius[:,None]*projection
        momentum = 2*g*np.sin(phase)@B
        radial = 2*g*a*(np.cos(phase)*projection)@B
        norm = np.linalg.norm(momentum,axis=1)
        speed = (momentum*radial).sum(axis=1)/norm
        radius -= (norm-target)/speed
    assert np.max(abs(norm-target))<1e-12
    weight *= radius**2*energy/(speed*norm)
    weight /= weight.sum()
    h = gamma(momentum)+M*BETA
    negative = .5*(np.eye(4)-h/energy)
    group_vertex = 2*a*g*np.einsum("nb,bi,bj->nij",np.cos(phase),B,B)
    return directions*radius[:,None],momentum,phase,weight,negative,group_vertex


def sources(a,omega):
    p,kinetic,phase,w,minus,vertex = reference_shell(a,omega)
    plus = np.eye(4)-minus
    out = []
    for u in AXES:
        drive = (kinetic@u)[:,None,None]*gamma(u)
        coherence = plus@drive@minus
        delta = (coherence+coherence.swapaxes(-1,-2).conj())/2
        spin = np.einsum("nij,kji->nk",delta,ALPHA).real
        current = 2*np.sin(phase).T@(w[:,None]*spin)
        # Momentum flux uses the derivative of the actual bare band, not the induced hopping.
        velocity = np.einsum("nij,nj->ni",vertex,spin)
        flux = (w[:,None]*p).T@velocity
        out.append((current,(flux+flux.T)/2))
    for coeff in ([1/3,1/3,1/3,0,0,0],[-.5,0,-.5,0,1,0],[.64,-.21,.34,.58,-.73,-.16]):
        out.append(tuple(np.einsum("i,ijk->jk",coeff,[v[h] for v in out[:6]]) for h in (0,1)))
    return out


def priced(q,g):
    mid = np.zeros((4,4))
    for i in range(4):
        for j in range(i):
            b = np.argmax(abs(B@(HUB[i]-HUB[j])))
            mid[i,j] = mid[j,i] = g**2/(q[b]@q[b])
    gram = (mid[0,1:,None]+mid[0,None,1:]-mid[1:,1:])/2
    inv = np.linalg.inv(HUB[1:])
    return inv@gram@inv.T


def band(k,q,a,m=0.):
    return np.linalg.eigvalsh(gamma(2*np.sin(a*(B@k))@q)+m*BETA)[-1]


def read_pole(q,a,k):
    inverse = np.diag([band(k*b,q,a)**2/k**2 for b in I])
    for i,j in ((0,1),(0,2),(1,2)):
        v = (band(k*(I[i]+I[j]),q,a)**2/k**2-inverse[i,i]-inverse[j,j])/2
        inverse[i,j] = inverse[j,i] = v
    return np.linalg.inv(inverse)


def read_clocks(q,a,rod,pole):
    result=[]
    for mass in (5.,9.):
        for direction in ([1.,.4,-.8],[.4,-.7,1.]):
            k=.32*mass*np.array(direction)
            step=mass*1e-5
            v=np.array([(band(k+step*b,q,a,mass)-band(k-step*b,q,a,mass))/(2*step) for b in I])
            rest=band(np.zeros(3),q,a,mass)
            actual=(band(k,q,a,mass)-v@k)/rest
            result.append([actual,np.sqrt(1-v@rod@v),np.sqrt(1-v@pole@v)])
    return np.array(result)


def experiment(a,omega,clock=False):
    g = 1/(4*a)
    reference = g*B
    rows = []
    for index,(current,t) in enumerate(sources(a,omega)):
        dq = COUPLING*current
        # Rescale only the finite difference for numerical conditioning. Restore the source units.
        strength = np.max(np.linalg.norm(dq,axis=1))/g
        step = 1.e-5/strength
        qp,qm=reference+step*dq,reference-step*dq
        hp=(priced(qp,g)-priced(qm,g))/(2*step)
        gram_inf=lambda q:np.linalg.inv((2*a*q.T@B).T@(2*a*q.T@B))
        hv=(gram_inf(qp)-gram_inf(qm))/(2*step)
        hk=(read_pole(qp,a,.012)-read_pole(qm,a,.012))/(2*step)
        # Unrestricted least-squares projection of six current vectors onto a common frame.
        fit=np.linalg.lstsq(B,current,rcond=None)[0]
        relative=lambda x,y: float(np.linalg.norm(x-y)/np.linalg.norm(y))
        scale=4*COUPLING*a/g  # leading h = -scale*T in the chosen material and per-flavor units, v0=1
        row=dict(stress=t.tolist(),microscopic_bond_currents=current.tolist(),price=hp.tolist(),
                 pole=hv.tolist(),resolved_band=hk.tolist(),closure_error=relative(B@fit,current),
                 price_pole_error=relative(hp,hv),band_derivative_error=relative(hk,hv),
                 stress_prediction_error=relative(hp,-scale*t))
        if index==7:
            ns=np.array([B[2],B[3],I[1]])
            row["optical_area"]=[float((np.trace(hv)-n@hv@n)/2) for n in ns]
            row["modular_density"]=[float(2*np.pi*(n@t@n)/omega**2) for n in ns]
        if clock:
            dp=read_clocks(qp,a,priced(qp,g),gram_inf(qp))
            dm=read_clocks(qm,a,priced(qm,g),gram_inf(qm))
            derivative=(dp-dm)/(2*step)
            row["clocks"] = derivative.tolist()
            row["relative_clock_price_error"] = relative(derivative[:,0],derivative[:,1])
            row["relative_clock_pole_error"] = relative(derivative[:,0],derivative[:,2])
        rows.append(row)
    condition=np.linalg.svd([pack(np.array(row["stress"])) for row in rows[:6]],compute_uv=False)
    assert condition[-1]>1e-3
    # A signed scalar/shear comparison eliminates any need to choose or fit eta.
    def signed_ratio(row):
        h=np.array(row["pole"])
        rhs=np.trace(h)*I-h
        t=np.array(row["stress"])
        return float(np.sum(t*rhs)/np.sum(rhs*rhs)*4*np.pi/omega**2)
    ratio=[signed_ratio(rows[i]) for i in (6,7)]
    assert ratio[0]<0<ratio[1]
    return dict(spacing=a,omega=omega,singular_values=condition.tolist(),results=rows,
                max_price_pole_error=max(r["price_pole_error"] for r in rows),
                max_common_frame_residual=max(r["closure_error"] for r in rows),
                required_eta_trace_shear=ratio,eta_trace_over_shear=ratio[0]/ratio[1])


def finite_test():
    # Test the nonlinear kinematic consequence separately from the microscopic source experiment.
    direction=np.array([[.7,.25,0],[.25,-.3,-.45],[0,-.45,.1]])
    result=[]
    for eps in (.1,.05,.025,.0125):
        frame=I+eps*direction
        pole=np.linalg.inv(frame.T@frame)
        rel=np.sqrt(np.einsum("bi,ij,bj->b",B,pole,B))*np.linalg.norm(B@frame.T,axis=1)
        assert np.min(rel)>1
        result.append(dict(epsilon=eps,max_pole_to_price_excess=float(max(rel)-1)))
    return result


if __name__=="__main__":
    data=[experiment(a,w,clock=(a==.001 and w==.6))
          for a in (.8,.2,.05,.001) for w in (.5,.6,.8)]
    assert max(x["max_price_pole_error"] for x in data if x["spacing"]==.001)<2e-8
    assert all(abs(x["eta_trace_over_shear"]+.5)<2e-7 for x in data if x["spacing"]==.001)
    result=dict(mass=M,coupling=COUPLING,units="per normalized momentum shell and per flavor; v0=hbar=1",
                order="linear source, first interaction order, regularized large-flavor limit",
                source_axes=AXES.tolist(),families=data,finite_frame_check=finite_test())
    (HERE/"current.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    for x in data:
        print(x["spacing"],x["omega"],x["max_price_pole_error"],x["eta_trace_over_shear"])
