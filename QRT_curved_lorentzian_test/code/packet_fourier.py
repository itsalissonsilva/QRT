"""Sparse longitudinal Fourier form of the same sinusoidally modulated bond Hamiltonian."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

from curved_packet import ALPHA, BETA, E, L, RW


def evolve(x, a, p, amp, mass, state, times, cutoff=144, readout_n=None):
    """Return real-space states and cutoff diagnostics; optional subsampling includes currents."""
    ids = np.arange(-cutoff,cutoff+1)
    n = len(x)
    assert n > 2*(cutoff+1) and np.isclose(n*a,2*np.pi*L)
    k = ids/L
    phases = np.exp(1j*k*x[0])
    initial_full = np.fft.fft(state.reshape(n,4),axis=0,norm="ortho")
    initial = initial_full[ids%n]*phases.conj()[:,None]
    outside = np.ones(n,dtype=bool)
    outside[ids%n] = False
    initial_tail = np.linalg.norm(initial_full[outside])
    terms = []
    edges = {}
    for order, strength in ((-1,.5j*amp),(0,1.),(1,-.5j*amp)):
        # A midpoint multiplier shifts k to k+ell and evaluates the odd
        # hopping symbol at k+ell/2. The Wilson diagonal uses the two bond ends.
        ell = order/L
        angles = a*((k[:,None]+ell/2)*E[None,:,0]+(E[:,1:]@p[1:])[None,:])
        d = -strength*(np.sin(angles)@E)/(4*a)
        w = RW*strength*(np.cos(a*ell*E[:,0]/2)-np.cos(angles)).sum(axis=1)/(4*a)
        if order == 0:
            w += mass
        coeffs = [*d.T,w]
        if order:
            at = 0 if order == -1 else -1
            edges[at] = sum(c[at]*gamma for c,gamma in zip(coeffs,(*ALPHA,BETA)))
        for coeff,gamma in zip(coeffs,(*ALPHA,BETA)):
            if order == 1:
                vals = coeff[:-1]
            elif order == -1:
                vals = coeff[1:]
            else:
                vals = coeff
            terms.append(sparse.kron(sparse.diags(vals,-order),gamma,format="csr"))
    h = sum(terms).tocsr()
    assert abs((h-h.getH()).data).max(initial=0.)<1e-12
    assert times[0]==0 and np.allclose(np.diff(times),times[1])
    series = expm_multiply(-1j*h,initial.ravel(),start=0,stop=times[-1],num=len(times),traceA=0.)
    series = series.reshape(len(times),len(k),4)
    boundary = np.sqrt(sum(np.linalg.norm(series[:,i]@g.T,axis=1)**2 for i,g in edges.items()))
    nout = n if readout_n is None else readout_n
    assert n%nout==0 and nout>2*cutoff+1
    output = np.empty((len(times),4*nout),dtype=complex)
    field = np.zeros((nout,4),dtype=complex)
    shift_phase = np.exp(1j*k*a)
    strength_plus = 1+amp*np.sin((x[::n//nout]+a/2)/L)
    ports = E*E[:,0,None]
    phase = np.exp(1j*a*(ports[:,1:]@p[1:]))
    blocks = (1j*np.einsum("ai,ikl->akl",ports,ALPHA)-RW*BETA)/(8*a)
    derivative = np.einsum("v,vi,vkl->ikl",phase*1j*a,ports,blocks)
    currents = []
    for i, coefficients in enumerate(series):
        field[ids%nout] = phases[:,None]*coefficients
        psi = np.fft.ifft(field,axis=0,norm="ortho")
        output[i] = psi.ravel()
        if readout_n is not None:
            field[ids%nout] *= shift_phase[:,None]
            shifted = np.fft.ifft(field,axis=0,norm="ortho")
            product = (psi.conj()*strength_plus[:,None]).T@shifted
            currents.append(2*np.einsum("ab,iab->i",product,derivative).real/np.vdot(psi,psi).real)
    stats = dict(longitudinal_mode_cutoff=cutoff,initial_omitted_norm=float(initial_tail),
                       maximum_sampled_boundary_source_norm=float(boundary.max()))
    if readout_n is not None:
        stats["readout_velocities"] = np.asarray(currents)
    return output,stats
