"""Continuum limit of the densitized curved Dirac operator in the periodic test box."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

from curved_packet import ALPHA, BETA, SEED, X0, L, hopping


def initial_state(x, p, m, amplitude, width):
    gain = hopping(x,amplitude)
    current = sum(k*alpha for k,alpha in zip(p,ALPHA))
    energy = np.sqrt(m*m+gain*gain*(p@p))
    spin = SEED + (m*(BETA@SEED)-gain[:,None]*(current@SEED))/energy[:,None]
    spin /= np.linalg.norm(spin,axis=1)[:,None]
    envelope = np.exp(-((x-X0)/width)**2/4+1j*p[0]*(x-X0))
    psi = envelope[:,None]*spin
    return psi.ravel()/np.linalg.norm(psi)


def evolve(x,p,amplitude,m,state,times,cutoff):
    ids = np.arange(-cutoff,cutoff+1)
    n = len(x)
    mcount = len(ids)
    unit = sparse.identity(mcount,format="csr")
    momentum = sparse.diags(ids/L)
    j = sparse.diags([-.5j*amplitude*np.ones(mcount-1),np.ones(mcount),
                       .5j*amplitude*np.ones(mcount-1)],[-1,0,1],format="csr")
    gen = (sparse.kron(unit,m*BETA)-sparse.kron((momentum@j+j@momentum)/2,ALPHA[0])
           -sparse.kron(j,p[1]*ALPHA[1]+p[2]*ALPHA[2])).tocsr()
    assert abs((gen-gen.getH()).data).max(initial=0.)<1e-14
    phase = np.exp(1j*x[0]*ids/L)
    raw = np.fft.fft(state.reshape(n,4),axis=0,norm="ortho")
    sel = ids%n
    packed = raw[sel]*phase.conj()[:,None]
    raw[sel] = 0
    out = expm_multiply(-1j*gen,packed.ravel(),start=0,stop=times[-1],num=len(times),traceA=0.)
    out = out.reshape(len(times),mcount,4)
    edge_norm2 = 0.
    for sign,edge in ((-1,0),(1,-1)):
        gamma = -.5*amplitude*((ids[edge]+sign*.5)/L*ALPHA[0]+p[1]*ALPHA[1]+p[2]*ALPHA[2])
        edge_norm2 += np.linalg.norm(out[:,edge]@gamma.T,axis=1)**2
    coefficients = phase[None,:,None]*out
    return coefficients, dict(longitudinal_mode_cutoff=cutoff,initial_omitted_norm=np.linalg.norm(raw),
                              maximum_sampled_boundary_source_norm=np.sqrt(edge_norm2.max()))
