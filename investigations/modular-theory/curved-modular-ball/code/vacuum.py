"""Vacuum covariance on a finite 3D connected BCC torus, restricted to specified sites."""
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "../emergent-geometry/curved-geometry" / "code"))
from curved_packet import ALPHA, BETA, E, RW


# Matrices from the positive-x site to its four neighbours, in the site row
# and neighbour column convention of the preceding curved propagation run.
POSITIVE_X = E * E[:, 0, None]
BONDS = (1j*np.einsum("ai,ijk->ajk", POSITIVE_X, ALPHA) - RW*BETA)/8


def profile(x, P, A):
    return 1.3 + A*(np.cos(2*np.pi*np.asarray(x)/P) - 1)


def half_box_layers(length):
    return np.arange(length) - length//2


def restricted_hamiltonian(points, P, transverse_period, A, periods_x=1, *, hopping=profile):
    """Direct native-bond restriction; supports the full small-torus cross-check."""
    nx = P*periods_x
    nt = transverse_period
    index = {(x, y % nt, z % nt): i for i, (x,y,z) in enumerate(points)}
    count = len(points)
    mat = np.zeros((count,4,count,4), dtype=complex)
    for i, (x,y,z) in enumerate(points):
        bonds_r = hopping(x+0.5,P,A)
        bonds_l = hopping(x-0.5,P,A)
        mat[i,:,i,:] = RW*(bonds_r+bonds_l)*BETA/2
        for d, T in zip(POSITIVE_X, BONDS):
            xx,yy,zz = np.array([x,y,z])+d
            seam = xx == nx//2
            j = index.get((xx-nx if seam else xx, yy % nt, zz % nt))
            if j is not None:
                block = (-1 if seam else 1)*bonds_r*T
                mat[i,:,j,:] += block
                mat[j,:,i,:] += block.conj().T
    return mat.reshape(4*count,4*count)


def fiber_hamiltonian(ky, kz, layers, P, A, *, hopping=profile):
    n = len(layers)
    links = hopping(layers+0.5,P,A)
    onsite = RW*(links+np.roll(links,1))/2
    phases = np.exp(1j*(POSITIVE_X[:,1]*ky + POSITIVE_X[:,2]*kz))
    hop = np.einsum("a,aij->ij", phases, BONDS)
    mat = np.zeros((n,4,n,4),dtype=complex)
    indices = np.arange(n)
    mat[indices,:,indices,:] = onsite[:,None,None]*BETA
    neighbour = (indices+1)%n
    signed_links = links.copy()
    signed_links[-1] *= -1   # anti-periodic x boundary away from the ball
    off = signed_links[:,None,None]*hop
    mat[indices,:,neighbour,:] = off
    mat[neighbour,:,indices,:] = off.conj().transpose(0,2,1)
    return mat.reshape(4*n,4*n)


def _restrict(points, P, transverse_period, A, *, return_info, periods_x, derivative, hopping):
    """Return the ball restriction of 1_{H<0} and of H, with spin index fastest.

    Integer Cartesian tetrahedral station units, flat speed one at J=1.
    P is the spatial period of the hopping. periods_x periods fill the x box.
    All sites must be on the component x=y=z (mod 2).
    """
    points = np.asarray(points)
    nx, nt = int(P*periods_x), int(transverse_period)
    if nx%2 or nt%2 or min(nx,nt)<4 or P<=0 or not len(points):
        raise ValueError("Expected nonempty region and even BCC coordinate periods >= 4")
    if points.ndim != 2 or points.shape[1]!=3 or np.any(points!=points.astype(int)):
        raise ValueError("points must be integer Cartesian triples")
    points = points.astype(int)
    if np.any((points-points[:,:1])%2) or np.any(abs(points[:,0]+.5) > nx/2):
        raise ValueError("Sites must share parity and lie in the centered x box")
    if len({(x,y%nt,z%nt) for x,y,z in points}) != len(points):
        raise ValueError("Region contains a periodically duplicated station")
    layers = half_box_layers(nx)
    if np.min(hopping(layers+.5,P,A))<=0:
        raise ValueError("All midpoint amplitudes must be positive")
    m = nt//2
    modes = 2*np.pi*np.fft.fftfreq(m,d=2.)
    plane, plane_id = np.unique(points[:,0],return_inverse=True)
    ids = ((plane+nx//2)[:,None]*4+np.arange(4)).ravel()
    parities = plane%2
    width = len(ids)
    bank = np.empty((m,m,width,width),complex)
    derivative_bank = np.empty_like(bank) if derivative else None
    gap, max_occupied, projector_error, commutator_error = np.inf, 0., 0., 0.
    with threadpool_limits(limits=1):
        for iy,ky in enumerate(modes):
            for iz,kz in enumerate(modes):
                ham = fiber_hamiltonian(ky,kz,layers,P,A,hopping=hopping)
                values, vecs = eigh(ham,driver="evd",check_finite=False)
                occ = values<0
                if np.count_nonzero(occ)!=2*nx:
                    raise ArithmeticError("Vacuum is not gapped at half filling")
                gap = min(gap, float(np.min(np.abs(values))))
                max_occupied = max(max_occupied,float(abs(values[occ][-1]+values[~occ][0])))
                # A fixed x plane contains only y,z equal to parity(x) modulo 2.
                # Absorb their common origin into the local Bloch amplitudes.
                gauge = np.repeat(np.exp(1j*(ky+kz)*parities),4)
                selected = vecs[ids][:,occ]*gauge[:,None]
                bank[iy,iz] = selected @ selected.conj().T
                if derivative:
                    # Divided difference of the negative-energy step function.
                    # The gap makes both diagonal blocks of the derivative zero.
                    perturb = fiber_hamiltonian(ky,kz,layers,P,A+1.,hopping=hopping) - ham
                    neg, pos = vecs[:,occ], vecs[:,~occ]
                    mix = (pos.conj().T@perturb@neg)/(values[occ][None,:]-values[~occ][:,None])
                    off = ((pos[ids]*gauge[:,None])@mix)@selected.conj().T
                    derivative_bank[iy,iz] = off+off.conj().T
                if (iy,iz) in ((0,0),(m//3,m//2)):
                    occupied = vecs[:,occ]
                    proj = occupied @ occupied.conj().T
                    projector_error = max(projector_error,float(np.linalg.norm(proj@proj-proj,'fro')/np.linalg.norm(proj,'fro')))
                    commutator_error = max(commutator_error,float(np.linalg.norm(ham@proj-proj@ham,'fro')/np.linalg.norm(ham,'fro')))
    Y,Z = ((points[:,1:]-(points[:,:1]%2))//2).T
    def assemble(table):
        realspace = np.fft.ifft2(table, axes=(0,1)).reshape(m,m,len(plane),4,len(plane),4)
        blocks = realspace[(Y[:,None]-Y[None,:])%m,(Z[:,None]-Z[None,:])%m,
                           plane_id[:,None],:,plane_id[None,:],:]
        return blocks.transpose(0,2,1,3).reshape(4*len(points),4*len(points))
    C = assemble(bank)
    herm = float(np.max(np.abs(C-C.conj().T)))
    C = (C+C.conj().T)/2
    if derivative:
        dC = assemble(derivative_bank)
        return C, (dC+dC.conj().T)/2
    H = restricted_hamiltonian(points,P,nt,A,periods_x,hopping=hopping)
    if return_info:
        diagnostics = dict(volume_sites=nx*m*m,region_sites=len(points),one_particle_gap=gap,
                           transverse_fibers=m*m,occupied_per_fiber=2*nx,number_x_periods=periods_x,
                           projected_hermiticity_max=herm,projector_relative_error=projector_error,
                           h_projector_commutator=commutator_error,inner_band_pairing_error=max_occupied,
                           trace_per_station=float(np.trace(C).real/len(points)))
        return C,H,diagnostics
    return C,H


def restrict(points, P, transverse_period, A, *, return_info=False, periods_x=1,hopping=profile):
    """The exact regional covariance and restricted Hamiltonian, in station order."""
    return _restrict(points, P, transverse_period, A, return_info=return_info,
                     periods_x=periods_x, derivative=False, hopping=hopping)


def covariance_derivative(points, P, transverse_period, A=0., *, periods_x=1,hopping=profile):
    """C and dC/dA for a hopping affine in A, from exact interband matrix elements."""
    return _restrict(points, P, transverse_period, A, return_info=False,
                     periods_x=periods_x, derivative=True, hopping=hopping)


def modular(C,clip=1e-12):
    """One-body modular Hamiltonian with explicit symmetric occupation regulator."""
    if not 0<clip<0.5:
        raise ValueError("clip must lie strictly between zero and 1/2")
    with threadpool_limits(limits=1):
        vals, U = eigh(C,driver="evd",check_finite=False)
        nu = np.clip(vals,clip,1-clip)
        return (U*(np.log1p(-nu)-np.log(nu)))@U.conj().T
