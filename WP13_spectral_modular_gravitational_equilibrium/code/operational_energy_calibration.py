"""Synthetic process tomography independent of all state/modular datasets.

Reference lattice spacing and Ramsey clock are supplied. Coherent one-particle
preparations and readout are charge preserving. The output is a calibration
of the specified network, not an emergent metric or a Strassen evaluation.
"""
from pathlib import Path
import json
import numpy as np
import scipy.linalg as la

ROOT=Path(__file__).resolve().parents[1]


def reconstruct_h(h,time=.07):
    unitary=la.expm(-1j*time*h)
    # The process matrix is known from ideal coherent preparations/readout.
    estimate=1j*la.logm(unitary)/time
    return (estimate+estimate.conj().T)/2


def main():
    s1=np.array([[0,1],[1,0]],complex)
    s2=np.array([[0,-1j],[1j,0]],complex)
    s3=np.diag([1.,-1.])
    alpha=[np.kron(s1,s) for s in (s1,s2,s3)]
    b=np.kron(s3,np.eye(2))
    rows=[]
    errors=[]
    for step in (.2,.1,.05,.025):
        energies=[]
        for sign in (-1,1):
            mom=np.pi/2+sign*step
            h=np.array([[-2*np.cos(mom)]],complex)
            rec=reconstruct_h(h)
            errors.append(float(la.norm(rec-h)))
            energies.append(float(rec[0,0].real))
        rows.append({'dimension':1,'momentum_step':step,'direction':[1],
                     'phase_reconstructed_velocity':(energies[1]-energies[0])/(2*step),'continuum_velocity':2.})
        for direction in (np.array([1.,0,0]),np.array([1.,1,0])/np.sqrt(2),np.ones(3)/np.sqrt(3)):
            mom=step*direction
            h=sum(np.sin(mom[j])*alpha[j] for j in range(3))+np.sum(1-np.cos(mom))*b
            rec=reconstruct_h(h)
            errors.append(float(la.norm(rec-h)))
            en=la.eigvalsh(rec)
            rows.append({'dimension':3,'momentum_step':step,'direction':direction.tolist(),
                         'phase_reconstructed_velocity':float(np.mean(en[2:])/step),'continuum_velocity':1.})
    assert max(errors)<1e-12
    assert max(abs(r['phase_reconstructed_velocity']-r['continuum_velocity']) for r in rows if r['momentum_step']==.025)<.001
    out={'method':'ideal process tomography of exp(-it h); principal logarithm below branch cut',
         'supplied_units':{'lattice_spacing':1.,'hbar':1.,'clock_time':.07},
         'modular_data_used':False,'state_data_used':False,'tomography_max_frobenius_error':max(errors),
         'rows':rows,'scope':'dispersion / causal-cone calibration only, no volume-density or Strassen-fiber selection'}
    (ROOT/'data'/'operational_energy_calibration.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps({'calibration_rows':len(rows),'max_process_reconstruction_error':max(errors)}))


if __name__=='__main__':main()
