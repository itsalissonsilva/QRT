"""Reciprocal beam collision, coherent records, and repeated-contact response.

Run with Python and NumPy. Output is written beside this script.
"""
import json
from pathlib import Path

import numpy as np


def centroids(n, p, width, offsets):
    box, a, gamma_q, distance = 16.0, 1.2, 0.14, 2.0
    coord = (np.arange(n) - n // 2) * box / n
    x, y = np.meshgrid(coord, coord, indexing="ij")
    k = 2 * np.pi * np.fft.fftfreq(n, d=box / n)
    kx, ky = np.meshgrid(k, k, indexing="ij")
    W = np.exp(-(x*x + y*y) / (2*a*a))
    free = np.exp(-0.5j * distance * (kx*kx + ky*ky) / p)
    lens = np.exp(1j * p * gamma_q * W)
    rows = []
    for center in offsets:
        center = np.asarray(center)
        psi = np.exp(-((x-center[0])**2 + (y-center[1])**2) / (4*width**2))
        arrivals = []
        for encounter in (1, lens):
            out = np.fft.ifft2(free * np.fft.fft2(psi * encounter))
            prob = abs(out)**2
            arrivals.append(np.array([np.sum(prob * x), np.sum(prob * y)]) / prob.sum())
        kick = (arrivals[1] - arrivals[0]) / distance
        ss = a*a + width**2
        avg_W = a*a / ss * np.exp(-center@center / (2*ss))
        pred = -gamma_q * center * avg_W / ss
        rows.append(dict(center=center.tolist(),centroid=arrivals[1].tolist(),
                         kick=kick.tolist(),predicted=pred.tolist(),
                         free=arrivals[0].tolist(),max_error=float(max(abs(kick-pred)))))
    return rows


def wave_test():
    b, h = np.array([0.64, 0.31]), .03
    a, gamma_q, distance = 1.2, .14, 2.
    offsets = [b, b+[h,0], b-[h,0], b+[0,h], b-[0,h]]
    results = []
    for n, p, width in [(96,40,.18),(144,40,.18),(216,40,.18),(216,70,.18),
                         (216,40,.12)]:
        rows = centroids(n, p, width, offsets)
        hits = np.array([r["centroid"] for r in rows])
        jac = np.column_stack(((hits[1]-hits[2])/(2*h),(hits[3]-hits[4])/(2*h)))
        ss = a*a + width**2
        avg_W = a*a / ss * np.exp(-b@b / (2*ss))
        hessian = avg_W*(np.outer(b,b)/ss**2 - np.eye(2)/ss)
        pred = np.eye(2) + distance*gamma_q*hessian
        results.append(dict(n=n,p=p,width=width,beam_data=rows,
            screen_J=jac.tolist(),screen_J_pred=pred.tolist(),area_ratio=np.linalg.det(jac),
            area_ratio_pred=np.linalg.det(pred),trace_impulse=np.trace(np.eye(2)-jac)/distance,
            principal_impulses=np.linalg.eigvalsh((np.eye(2)-jac)/distance).tolist(),
            max_kick_error=max(row["max_error"] for row in rows)))
    return results


def entropy(weights):
    p, q = np.array([1.,3.]), np.array([1.,2.,3.])
    phase = .7
    coeff = np.exp(1j * phase * p[:,None] * q) * np.sqrt(np.array(weights)[None,:]/2)
    rho = coeff @ coeff.conj().T
    eig = np.linalg.eigvalsh(rho)
    red = -eig @ np.log(eig)
    return dict(weights=weights,mean_q=float(q@weights),entropy_R=red,
                pure_conditional_entropy=-red,left_boost_exchange=phase * np.mean(p) * (q@weights),
                right_boost_exchange=phase * np.mean(p) * (q@weights),
                coherence=abs(2*rho[0,1]),spectrum=eig.tolist())


def clock_test():
    # Arrival time is read by Fourier transforming the full outgoing frequency envelope.
    n, dp = 4096,.035
    f = dp*np.arange(n)
    t = np.fft.fftshift(2*np.pi*np.fft.fftfreq(n,d=dp))
    W = np.exp(-(.64**2+.31**2)/(2*1.2**2))
    rows = []
    for energy,source in ((40.,100.),(60.,100.),(100.,40.)):
        envelope = np.exp(-(f-energy)**2/(4*.9**2))
        times = []
        for interaction in (0.,.0014):
            psi = np.fft.fftshift(np.fft.fft(envelope*np.exp(1j*interaction*f*source*W)))
            times.append((t@abs(psi)**2)/np.sum(abs(psi)**2))
        rows.append(dict(energy=energy,source=source,received_delay=times[1]-times[0],
                         predicted=.0014*source*W))
    return rows


def boost_test():
    # A normalized Gaussian in log energies; the Jacobian is absorbed in psi.
    records = []
    for n in [80,160,320]:
        x = np.linspace(-3.,3.,n,endpoint=False)
        dx = 6./n
        X,Y = np.meshgrid(x,x,indexing="ij")
        psi = np.exp(-(X**2 + Y**2)/(4*.35**2)) * np.exp(1j*(.2*X-.3*Y))
        psi /= np.linalg.norm(psi)
        phase = .32*np.exp(X+Y)
        out = np.exp(1j*phase)*psi
        impulses = []
        for axis in (0,1):
            def dilation(state):
                derivative = np.gradient(state,dx,axis=axis,edge_order=2)
                return float(np.vdot(state,-1j*derivative).real)
            impulses.append(dilation(out)-dilation(psi))
        obs = float(np.sum(abs(psi)**2*phase))
        records.append(dict(n=n,right=impulses[0],left_unsigned=impulses[1],
                            expected_per_beam=obs,signed_total=sum([impulses[0],-impulses[1]])))
    return records


def gauss_nodes(count, sigma, center):
    nodes, weights = np.polynomial.hermite.hermgauss(count)
    points = np.array(np.meshgrid(nodes,nodes,indexing="ij")).reshape(2,-1).T
    return center + 2**.5*sigma*points, np.outer(weights,weights).ravel()/np.pi


def full_packet_test():
    # Both transverse coordinates and both energy registers belong to the state.
    p, q = np.array([40.,60.]), np.array([50.,100.,150.])
    gamma, a = .0014, 1.2
    center = np.array([.64,.31])
    step = .0001
    tangents = [-step,0.,step]
    spectrum = []
    for order in (5,7,9,11):
        right, wr = gauss_nodes(order,.18,center)
        left, wl = gauss_nodes(order,.10,np.zeros(2))
        W = np.exp(-np.sum((right[:,None,:]-left[None,:,:])**2,axis=2)/(2*a*a))
        angle = gamma*p[:,None,None,None]*q[None,None,:,None]*W[None,:,None,:]
        series = []
        for t in tangents:
            wq = np.array([.25+t,.5-2*t,.25+t])
            state = np.exp(1j*angle)*np.sqrt(wr[None,:,None,None]*wl[None,None,None,:]
                                               * wq[None,None,:,None]/2)
            coeff = state.reshape(2*order**2,3*order**2)
            eig = np.linalg.eigvalsh(coeff@coeff.conj().T)
            eig = eig[eig > 1e-15]
            S = -np.sum(eig*np.log(eig))
            overlap = np.sqrt(wq*np.array([.25,.5,.25])).sum()
            series.append(dict(t=t,mean_q=q@wq,conditional=-S,
                   input_preparation_energy_in_gaps=1-overlap**2,trace_kept=sum(eig),
                   boost_exchange=gamma*np.mean(p)*(q@wq)*np.sum(wr[:,None]*wl*W)))
        spectrum.append(dict(order=order,data=series,completion_derivative=(series[2]["conditional"]
                                                -series[0]["conditional"])/(2*step)))

    # The unconditioned screen intensity is an incoherent sum over final energies
    # and source-coordinate records. Source-side free evolution drops out on tracing.
    n, box, distance, h = 144,16.,2.,.03
    u = (np.arange(n)-n//2)*box/n
    x,y = np.meshgrid(u,u,indexing="ij")
    k = 2*np.pi*np.fft.fftfreq(n,d=box/n)
    kx,ky = np.meshgrid(k,k,indexing="ij")
    left, wl = gauss_nodes(3,.10,np.zeros(2))
    offsets = np.array([[h,0],[-h,0],[0,h],[0,-h]])
    q_hits = np.zeros((3,4,2))
    for j,point in enumerate(center+offsets):
        incoming = np.exp(-((x-point[0])**2+(y-point[1])**2)/(4*.18**2))
        for pe in p:
            free = np.exp(-.5j*distance*(kx*kx+ky*ky)/pe)
            for (sx,sy),weight in zip(left,wl):
                W = np.exp(-((x-sx)**2+(y-sy)**2)/(2*a*a))
                for i,qe in enumerate(q):
                    out = np.fft.ifft2(free*np.fft.fft2(incoming*np.exp(1j*gamma*pe*qe*W)))
                    prob = abs(out)**2
                    q_hits[i,j] += weight*np.array([np.sum(x*prob),np.sum(y*prob)])/prob.sum()/2
    areas = []
    for t in tangents:
        hits = np.tensordot([.25+t,.5-2*t,.25+t],q_hits,axes=1)
        J = np.column_stack((hits[0]-hits[1],hits[2]-hits[3]))/(2*h)
        areas.append(dict(t=t,area=np.linalg.det(J),jacobian=J.tolist()))
    return dict(entropy_convergence=spectrum,screen=areas,screen_grid=n,
                slope_area=(areas[2]["area"]-areas[0]["area"])/(2*step))


def walk(state):
    neighbors = sum(np.roll(state,step,axis=axis) for axis in (0,1) for step in (-1,1))
    return state/2 + neighbors/8


def contact_test():
    results = []
    # Summing visits in position space tests the transfer formula independently.
    for L in (12,20,32,48,64):
        k = 2*np.pi/L
        symbol = 2*(1-np.cos(k))
        mu = 1-symbol/8
        # For the first transverse moment one can sum the y-coordinate exactly.
        density = np.zeros(L)
        density[0] = 1
        accumulated = np.zeros(L)
        cosine = np.cos(k*np.arange(L))
        for N in range(1,L*L+1):
            accumulated += density
            density = .75*density + .125*(np.roll(density,1) + np.roll(density,-1))
            if N in (1,L,2*L,L*L):
                response = symbol*(accumulated @ cosine)
                results.append(dict(L=L,rounds=N,integrated_transfer=response,
                    fraction_of_plateau=response/8,closed_form=8*(1-mu**N)))
    # Retain path records and compare interferometer visibility with visit cumulants.
    size, rounds, phi = 27, 11, .05
    amp = np.zeros((size,size),complex)
    amp[0,0] = 1
    zeroth, first, second = amp.real.copy(), amp.real*0., amp.real*0.
    hit = np.zeros((size,size))
    hit[0,0] = 1
    for _ in range(rounds):
        amp = walk(amp*np.exp(1j*phi*hit))
        second = walk(second + 2*hit*first + hit*zeroth)
        first = walk(first + hit*zeroth)
        zeroth = walk(zeroth)
    variance = second.sum()-first.sum()**2
    vis = abs(amp.sum())
    return dict(transfer=results,coherent_record=dict(size=size,rounds=rounds,phi=phi,
                expected_visits=first.sum(),variance=variance,
                visibility=vis,second_cumulant_log_visibility=-(phi**2)*variance/2,
                log_visibility=np.log(vis)))


def main():
    wave = wave_test()
    stats = [entropy([v,1-2*v,v]) for v in (.20,.2499,.25,.2501,.30)]
    diff = (stats[3]["pure_conditional_entropy"]-stats[1]["pure_conditional_entropy"])/.0002
    boost = boost_test()
    clocks = clock_test()
    full = full_packet_test()
    contacts = contact_test()
    assert max(row["max_kick_error"] for row in wave[1:]) < 1e-4
    assert max(abs(row["area_ratio"]-row["area_ratio_pred"]) for row in wave[1:]) < .0002
    assert abs(boost[-1]["right"]-boost[-1]["expected_per_beam"]) < .0003
    assert max(abs(r["received_delay"]-r["predicted"]) for r in clocks)<1e-10
    assert abs(diff) > 0.1 and np.ptp([row["mean_q"] for row in stats]) < 1e-12
    assert abs(full["slope_area"]) < 1e-4
    assert abs(full["entropy_convergence"][-1]["completion_derivative"]) > .1
    assert max(abs(row["integrated_transfer"]-row["closed_form"]) for row in contacts["transfer"]) < 1e-9
    out = dict(units="hbar=c=transverse_step=1",wave=wave,boost=boost,arrival_clock=clocks,
               energy_bin_states=stats,fixed_mean_conditional_entropy_derivative=diff,
               full_packet=full,repeated_contact=contacts)
    Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(dict(areas=[r["area_ratio"] for r in wave],boost=boost[-1],
                          entropy_derivative=diff,full_slope_area=full["slope_area"],
                          full_entropy_slope=[x["completion_derivative"] for x in full["entropy_convergence"]],
                          records=contacts["coherent_record"]),indent=2))


if __name__ == "__main__":
    main()
