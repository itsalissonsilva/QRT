"""Compare the measured regional modular operator with two independently normalized lapses."""
import argparse
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits

from vacuum import restrict
from geometry import geometry_field
from rod_ball import ball_points


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/'results'
J0 = 1.3
PAULI = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
ALPHA = [np.kron(PAULI[0],m) for m in PAULI]


def tag(P,T,A,R):
    return f'P{P}_T{T}_R{R:g}_A{A:+g}'


def probes(points, R, width):
    x = points / (J0*R)
    bell = np.maximum(1 - (x*x).sum(axis=1)/width**2,0.)**3
    scalar = np.column_stack([bell, x*bell[:,None]])
    q,tri = np.linalg.qr(scalar)
    q *= np.sign(tri.diagonal())
    return np.kron(q,np.eye(4))


def pack(z):
    return dict(real=z.real.tolist(),imag=z.imag.tolist())


def links(points):
    ids = {tuple(p):j for j,p in enumerate(points)}
    edges = []
    for i,p in enumerate(points):
        for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)):
            j = ids.get(tuple(p+v))
            if j is not None:
                edges.append((i,j))
    return np.array(edges).T


def check_probe(K_action, kg, basis, slope):
    exact = K_action(basis)
    geom = kg@basis
    m = basis.conj().T @ exact
    g = basis.conj().T @ geom
    diff = np.linalg.norm(m-g)
    return dict(obs=pack(m),trace_prediction=pack(g),unit_slope_prediction=pack(g/slope),
                projected_relative_error=float(diff/np.linalg.norm(m)),
                projected_unit_slope_relative_error=float(np.linalg.norm(m-g/slope)/np.linalg.norm(m)),
                action_relative_error=float(np.linalg.norm(exact-geom)/np.linalg.norm(exact)))


def center_velocities(points,K_action,kg,R):
    f = probes(points,R,.93)[:,:4]
    kf = K_action(f)
    gf = kg@f
    rows = []
    for i in range(3):
        coord = np.repeat(points[:,i],4)[:,None]
        exact = f.conj().T@(1j*(K_action(coord*f)-coord*kf))
        pred = f.conj().T@(1j*(kg@(coord*f)-coord*gf))
        scale = -8*np.pi
        rows.append([float(np.trace(ALPHA[i]@matrix).real/scale) for matrix in (exact,pred)])
    return rows


def case(P,T,A,R,save_matrix=False,periods_x=1):
    started = time.perf_counter()
    points = np.asarray(ball_points(P,A,R=R),dtype=int)
    field = geometry_field(P,R,A)
    dist,w = field.evaluate(points)
    slope = float(field.boundary_slope_mean)
    C,h,diagnostics = restrict(points,P,T,A,return_info=True,periods_x=periods_x)
    h = h.toarray() if hasattr(h,'toarray') else np.asarray(h)
    e,V = eigh(C,driver='evd',check_finite=False)
    assert e.min()>-2e-12 and e.max()<1+2e-12
    W = np.repeat(w,4)
    kg = csr_matrix(np.pi * ((W[:,None]+W[None,:])*h))
    # A smooth geometry-derived Dirichlet lapse can be very slightly negative at
    # stations within the tomography-vs-smooth boundary error. Record these sites.
    eig = np.clip(e,1e-12,1-1e-12)
    logs = np.log1p(-eig)-np.log(eig)
    def action(arr):
        return V @ (logs[:,None]*(V.conj().T@arr))

    basis = probes(points,R,.93)
    reduced = check_probe(action,kg,basis,slope)
    secondary = check_probe(action,kg,probes(points,R,.80),slope)
    velocities = center_velocities(points,action,kg,R)
    coeff = V.conj().T@basis
    clips = {}
    for cutoff in (1e-10,1e-12,1e-14):
        ev = np.clip(e,cutoff,1-cutoff)
        energies = np.log1p(-ev)-np.log(ev)
        reduced_k = coeff.conj().T @ (energies[:,None]*coeff)
        clipped = (e<=cutoff)|(e>=1-cutoff)
        clips[str(cutoff)] = dict(projected=pack(reduced_k),clipped_modes=int(clipped.sum()),
                                  probe_clipped_weight=float(np.linalg.norm(coeff[clipped])**2/basis.shape[1]))
    smod = .05
    evolved = V@(np.exp(-1j*smod*logs)[:,None]*coeff)
    local_evolved = expm_multiply(-1j*smod*kg,basis)
    phase_error = np.linalg.norm(evolved-local_evolved)/np.sqrt(basis.shape[1])
    phase_motion = np.linalg.norm(evolved-basis)/np.sqrt(basis.shape[1])

    K = (V*logs)@V.conj().T
    n = len(points)
    kb = K.reshape(n,4,n,4).transpose(0,2,1,3)
    hb = h.reshape(n,4,n,4).transpose(0,2,1,3)
    i,j = links(points)
    hlink,klink = hb[i,j],kb[i,j]
    extracted = np.einsum('eij,eij->e',hlink.conj(),klink).real/(2*np.pi*(abs(hlink)**2).sum(axis=(1,2)))
    expected = (w[i]+w[j])/2
    nearest_squared = np.linalg.norm(klink)**2*2 + np.linalg.norm(kb[np.arange(n),np.arange(n)])**2
    outside_fraction = 1-nearest_squared/(logs@logs)
    assert -1e-12<=outside_fraction<=1
    central_index = next(k for k,p in enumerate(points) if np.all(p==0))
    c_mask = (i==central_index)|(j==central_index)
    assert c_mask.sum()==8
    result = dict(P=P,T=T,A=A,R=R,periods_x=periods_x,stations=n,dimension=len(e),points=points.tolist(),
                  proper_distances=dist.tolist(),trace_lapse=w.tolist(),negative_lapse_sites=int((w<0).sum()),
                  nearest_boundary_distance=float(np.min(abs(R-dist))),mean_boundary_slope=slope,
                  min_occ=float(e[0]),max_occ=float(e[-1]),trace_C=float(np.trace(C).real),
                  main=reduced,compact=secondary,center_velocities=velocities,cutoffs=clips,
                  fixed_modular_time=smod,phase_rms_error=float(phase_error),phase_rms_motion=float(phase_motion),
                  beyond_native_fraction_squared=float(outside_fraction),
                  central_bond_inferred=float(extracted[c_mask].mean()),central_bond_expected=float(expected[c_mask].mean()),
                  link_rms_error_in_R=float(np.sqrt(np.mean((expected-extracted)**2))/R),
                  vacuum_diagnostics=diagnostics,runtime_seconds=time.perf_counter()-started)
    fname=tag(P,T,A,R) + (f'_X{periods_x}' if periods_x!=1 else '')
    if save_matrix:
        np.savez_compressed(RESULTS/(fname+'.npz'),points=points,C=C,K=K,local_hamiltonian=h,
                            trace_lapse=w,occupations=e,clip=1e-12)
    (RESULTS/(fname+'.json')).write_text(json.dumps(result,allow_nan=False,default=lambda v:v.tolist(),separators=(',',':'))+'\n',encoding='utf-8')
    print(fname,n,round(reduced['projected_relative_error'],4),round(outside_fraction,4),round(phase_error,4),
          'seconds',round(time.perf_counter()-started,1),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--P',type=int,default=32); p.add_argument('--T',type=int); p.add_argument('--R',type=float)
    p.add_argument('--A',type=float,nargs='+',default=[0,.15,-.15,.3,-.3]); p.add_argument('--save-matrix',action='store_true')
    p.add_argument('--periods-x',type=int,default=1)
    a=p.parse_args(); RESULTS.mkdir(exist_ok=True,parents=True)
    with threadpool_limits(limits=1):
        for amplitude in a.A:
            case(a.P,a.T or a.P,amplitude,a.R or a.P/8,a.save_matrix,a.periods_x)
