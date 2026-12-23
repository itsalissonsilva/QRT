"""Critical four-link BCC statics, independent flat information, and absolute area response."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve


HERE=Path(__file__).resolve().parent
CAL=HERE.parents[1]/"../emergent-geometry/stationary-scaling"/"elastic"/"results.json"


def load_response(period, spring, pinning, rod_slope, eta):
    k=2*np.pi/period
    radius=1/k
    source_amplitude=radius**-4
    midpoint=np.arange(period)+.5
    mode=np.cos(k*midpoint)
    stiffness=pinning+16*spring*np.sin(k/2)**2
    # The [100] symmetric orientation sector of the four-link network.
    # Leave one displacement fixed, then remove the arbitrary mean for K=0.
    force=source_amplitude*mode
    mat=diags([-4*spring*np.ones(period-1),(8*spring+pinning)*np.ones(period),
               -4*spring*np.ones(period-1)],[-1,0,1],format="lil")
    mat[0,-1]=mat[-1,0]=-4*spring
    mat=mat.tocsr()
    if pinning==0:
        q=np.r_[0,spsolve(mat[1:,1:],-force[1:])]
        q-=q.mean()
    else:
        q=spsolve(mat,-force)
    amplitude=q@mode/(mode@mode)
    np.testing.assert_allclose(amplitude,-source_amplitude/stiffness,rtol=1e-10,atol=1e-14)
    assert np.linalg.norm(mat@q+force)/np.linalg.norm(force)<1e-8
    # The forward tetrahedron uses two midpoints at x+1/2 and two at x-1/2.
    # Its off-diagonal strain has zero contribution to scalar curvature for this wave.
    rod_amplitude=rod_slope*amplitude*np.cos(k/2)
    sinc=lambda x: np.sinc(x/np.pi)
    avg=lambda t: rod_amplitude*sinc(t)
    shift=3*radius*quad(lambda y:y*y*avg(y),0,1,epsabs=1e-25)[0]
    area=8*np.pi*radius*(shift-radius*avg(1.))
    weighted_load=4*np.pi*quad(lambda y:y*y*(1-y*y)/2*sinc(y),0,1)[0]
    curvature_slope=-4*k*k*rod_amplitude
    area_from_curvature=-.5*weighted_load*radius**4*curvature_slope
    np.testing.assert_allclose(area,area_from_curvature,rtol=2e-12,atol=1e-15)
    nominal_matter=2*np.pi*weighted_load
    return dict(period=period,radius=radius,source_density_peak=source_amplitude,
                spring=spring,pinning=pinning,link_amplitude=amplitude,
                measured_curvature_per_load=curvature_slope/source_amplitude,
                area_fixed_volume=area,area_from_lapse=area_from_curvature,
                true_empty_matter_modular_slope=0.,
                true_empty_port_defect=eta*area,
                hypothetical_conformal_source_modular_slope=nominal_matter,
                defect_if_load_were_conformal_energy=nominal_matter+eta*area)


def run():
    prior=json.loads(CAL.read_text(encoding="utf-8"))
    variance=prior["reference_gain_variance"]
    spring=prior["unpinned"][0]["neighbor_spring"]
    eta=next(x["material_quantum_density"] for x in prior["unpinned"] if x["material_gap"]==8)
    slope=1/(1+variance)
    rows=[load_response(n,spring,0.,slope,eta) for n in (256,512,1024,2048)]
    # Screening control isolates the kernel. A pinned state has different flat entropy.
    screened=[load_response(n,spring,10.,slope,eta) for n in (256,512,1024,2048)]
    # Scaling both the mass and stiffness keeps the acoustic speed fixed, and
    # a product of oscillator squeezes preserves all complete regional entropies.
    scaled=[dict(oscillator_scale=c,flat_density=eta,rod_slope=1/(1+variance/c),
                 curvature_per_load_IR=1/(spring*(c+variance)),
                 required_eta=4*np.pi*spring*(c+variance)) for c in (.5,1.,2.)]
    ir_geometric=-rows[0]["hypothetical_conformal_source_modular_slope"]*eta*slope/(4*np.pi*spring)
    np.testing.assert_allclose(rows[-1]["true_empty_port_defect"],ir_geometric,rtol=1e-6)
    return dict(flat_collar=8,flat_calibration=eta,base_spring=spring,base_mass=prior["mass"],
                base_variance=variance,projection_factor=slope,
                IR_geometric_term=ir_geometric,
                IR_hypothetical_stress_defect=rows[0]["hypothetical_conformal_source_modular_slope"]+ir_geometric,
                unscreened=rows,held_calibration_screening_control=screened,
                same_sound_speed_and_information=scaled)


if __name__=="__main__":
    result=run()
    (HERE/"pole.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(result["flat_calibration"],result["IR_geometric_term"],result["IR_hypothetical_stress_defect"])
