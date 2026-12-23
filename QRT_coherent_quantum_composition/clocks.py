"""Integrated moving-clock phases on an autonomous weak matter-coherence background."""
import json
import numpy as np
from current import ALPHA, AXES, B, BETA, COUPLING, HERE, M, gamma, pack, priced, sources


def flight(a, omega, q0, dq, mass, k, sign, steps):
    g=1/(4*a)
    angles=a*(B@k)
    ds0=2*np.sin(angles)@q0
    ds1=2*np.sin(angles)@dq*sign
    vel0=2*a*q0.T@(np.cos(angles)[:,None]*B)
    vel1=2*a*sign*dq.T@(np.cos(angles)[:,None]*B)
    energy, vectors=np.linalg.eigh(gamma(ds0)+mass*BETA)
    incoming=vectors[:,2:]
    packet=incoming.copy()
    tmax=np.pi/omega
    step=tmax/steps
    displacement=np.zeros(3)
    predicted=0.
    for j in range(steps):
        f=np.sin((j+.5)*step*omega)
        d=ds0+f*ds1
        h=gamma(d)+mass*BETA
        e=np.sqrt(d@d+mass**2)
        rotate=np.cos(step*e/2)*np.eye(4)-1j*np.sin(step*e/2)*h/e
        mid=rotate@packet
        spin=np.einsum("ia,kij,ja->k",mid.conj(),ALPHA,mid).real/2
        v=spin@(vel0+f*vel1)
        displacement+=step*v
        metric=priced(q0+f*sign*dq,g)
        predicted+=step*np.sqrt(1-v@metric@v)
        packet=rotate@mid
    overlap=incoming.conj().T@packet
    # The unperturbed evolution fixes the branch continuously at small source amplitude.
    excess=np.angle(np.trace(overlap)*np.exp(1j*energy[-1]*tmax))
    measured=(energy[-1]*tmax-excess-k@displacement)/mass
    return measured, predicted, max(0.,1-(np.linalg.norm(overlap,"fro")**2)/2)


def run():
    a=.0005
    omega=.6
    sources_at_w=sources(a,omega)
    g=1/(4*a)
    q0=g*B
    results=[]
    for index, name in [(7,"xz"),(8,"signed mixture")]:
        slope=COUPLING*sources_at_w[index][0]
        # Apply a centered differential. The original microscopic slope is restored by this factor.
        normalized_step=1e-4/(np.max(np.linalg.norm(slope,axis=1))/g)
        dq=normalized_step*slope
        for m,n in [(5,np.array([1.,.4,-.8])), (14,np.array([.4,-.7,1.]))]:
            k=.32*m*n
            values=[]
            for count in (160,320):
                up=np.array(flight(a,omega,q0,dq,m,k,+1,count))
                down=np.array(flight(a,omega,q0,dq,m,k,-1,count))
                values.append((up-down)/(2*normalized_step))
            phase,clock=values[-1][:2]
            ratio=abs(phase-clock)/abs(clock)
            assert ratio<.0003 and abs(values[0][0]-phase)/abs(phase)<.001
            results.append(dict(preparation=name,mass=m,momentum=k.tolist(),time=np.pi/omega,
                                source_differential=normalized_step,phase_slope=phase,
                                rod_time_slope=clock,relative_error=ratio,
                                time_step_relative_change=abs(values[0][0]-phase)/abs(phase),
                                outgoing_band_loss=max(up[-1],down[-1])))
    return results


def flight_tangents(q0, slopes, a, omega, mass, k, steps):
    """Differentiate the time-ordered transfer at zero source, without rescaling a matter state."""
    angle=a*(B@k)
    d=2*np.sin(angle)@q0
    dd=2*np.einsum("b,sbi->si",np.sin(angle),slopes)
    jac=2*a*q0.T@(np.cos(angle)[:,None]*B)
    djac=2*a*np.einsum("sbi,b,bj->sij",slopes,np.cos(angle),B)
    e=np.sqrt(d@d+mass**2)
    de=dd@d/e
    h=gamma(d)+mass*BETA
    incoming=np.linalg.eigh(h)[1][:,2:]
    time=np.pi/omega
    half=time/(2*steps)
    sn,cs=np.sin(half*e),np.cos(half*e)
    rotate=cs*np.eye(4)-1j*sn*h/e
    drotate=(-half*sn*np.eye(4)-1j*(half*cs/e-sn/e**2)*h)*de[:,None,None]-1j*(sn/e)*gamma(dd)
    v0=(d/e)@jac
    packet=incoming.copy()
    deriv=np.zeros((len(slopes),4,2),complex)
    dx=np.zeros((len(slopes),3))
    for j in range(steps):
        f=np.sin((j+.5)*np.pi/steps)
        mid=rotate@packet
        dmid=rotate@deriv+f*drotate@packet
        dspin=np.einsum("sia,kij,ja->sk",dmid.conj(),ALPHA,mid).real
        dx+=2*half*(dspin@jac+f*np.einsum("i,sij->sj",d/e,djac))
        packet=rotate@mid
        deriv=rotate@dmid+f*drotate@mid
    denom=np.trace(incoming.conj().T@packet)
    dangle=np.trace(incoming.conj().T@deriv,axis1=1,axis2=2)/denom
    dtau=(-dangle.imag-dx@k)/mass
    # Infer the integrated Gram from phase and displacement alone; v0 and rest are flat calibrations.
    reading=(-2*np.sqrt(1-v0@v0)*dtau-2*dx@v0)/(2/omega)
    return pack(np.outer(v0,v0)),reading


def clock_gram():
    a=.0005
    omega=.6
    g=1/(4*a)
    q0=g*B
    slopes=np.array([COUPLING*j for j,_ in sources(a,omega)])
    rod_rows=np.array([pack(np.outer(b,b)) for b in B])
    rods=np.linalg.solve(rod_rows,(-2*np.einsum("bi,sbi->bs",B,slopes)/g)).T
    directions=np.vstack([AXES, np.array([1,-2,1])/np.sqrt(6)])
    report=[]
    for mass in (M,5.,14.):
        for fraction in (.32,.6):
            by_steps=[]
            for steps in (96,384):
                rows,readings=zip(*(flight_tangents(q0,slopes,a,omega,mass,
                                                     mass*fraction*n,steps) for n in directions))
                fitted=np.linalg.lstsq(rows,readings,rcond=None)[0].T
                residual=np.linalg.norm(np.array(rows)@fitted.T-readings)/np.linalg.norm(readings)
                by_steps.append(fitted)
            errors=np.linalg.norm(fitted-rods,axis=1)/np.linalg.norm(rods,axis=1)
            assert max(errors)<2e-5 and residual<2e-5
            report.append(dict(mass=mass,k_over_mass=fraction,source_clock_grams=fitted.tolist(),
                               max_relative_rod_discrepancy=float(max(errors)),
                               relative_redundant_readout_residual=float(residual),
                               relative_step_change=float(np.linalg.norm(fitted-by_steps[0])/np.linalg.norm(fitted))))
    return report


if __name__=="__main__":
    data=dict(interferometer=run(),tensor=clock_gram())
    (HERE/"clocks.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print([(r["mass"],r["k_over_mass"],r["max_relative_rod_discrepancy"]) for r in data["tensor"]])
