"""Test the anticommutator beam in occupied matter on the native curved BCC branch."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "../gravitation/null-focusing" / "optical"))
from native_beams import BETA, L, matrices, packets, price_split, run


def occupied_beam():
    # Translation symmetry permits a Bloch block. The ambient Hamiltonian still
    # has every native tetrahedral port and two transverse momentum directions.
    n, pz, width, curvature, ticks = 256, 32., .125, .37, 48
    a, dt = L/n, 2*np.pi/ticks
    x = np.arange(n)*a-L/2
    h0, dh = matrices(x, pz, curvature)
    native = h0 + np.cos(.5*dt)*dh
    energies, eig = eigh(native.toarray())
    filled = eig[:, energies < 0]
    assert filled.shape[1] == len(energies)//2
    # A native number-conserving local spin rotation. The ground projector of
    # native-B = U native U* is U P U*, with B supported on these sites and
    # neighboring bonds. These ground states refer to the frozen propagation step.
    envelope = np.maximum(1-(x/.75)**2, 0.)**3
    angle = .65 * envelope[:, None] * np.real(np.diag(BETA))[None, :]
    local_phase = np.exp(1j*angle).ravel()
    altered = local_phase[:, None]*filled
    incoming = packets(x, pz, width, .018)
    def channels(occupied):
        removal = occupied @ (occupied.conj().T @ incoming)
        addition = incoming - removal
        return addition, removal
    channels_0, channels_1 = channels(filled), channels(altered)
    # Propagate all greater, lesser and bare amplitudes as separate RHSs.
    beam = np.concatenate([incoming,*channels_0,*channels_1], axis=1)
    def screen(columns, tick):
        prob = (np.abs(columns.reshape(n, 4, 4))**2).sum(axis=1)
        centers = ((x @ prob)/prob.sum(axis=0)).reshape(2,2).mean(axis=1)
        return float(price_split(centers,a,curvature,(tick+.5)*dt))
    readings = []
    for tick in range(ticks//12+1):
        direct, add0, rem0, add1, rem1 = np.split(beam,5,axis=1)
        readings.append(dict(tick=tick,direct_split=screen(direct,tick),
            retarded_original_split=screen(add0+rem0,tick),
            retarded_altered_split=screen(add1+rem1,tick),
            prepared_addition_only_splits=[screen(add0,tick),screen(add1,tick)],
            change_single_addition_amplitude=float(np.linalg.norm(add1-add0)/np.linalg.norm(direct)),
            max_retarded_amplitude_error=float(max(np.max(abs(z-direct)) for z in (add0+rem0,add1+rem1)))))
        if tick<ticks//12:
            step = h0 + np.cos((tick+.5)*dt)*dh
            beam = expm_multiply(-1j*dt*step,beam,traceA=0.)
    delta_energy = np.trace(altered.conj().T @ (native @ altered)).real-energies[energies<0].sum()
    assert delta_energy > 0 and min(r['change_single_addition_amplitude'] for r in readings) > .1
    assert max(r['max_retarded_amplitude_error'] for r in readings) < 2e-12
    ratio = lambda key: readings[-1][key]/readings[0][key]
    return dict(sites=n,axial_momentum=pz,curvature=curvature,
        frozen_block_gap=min(abs(energies)),frozen_block_energy_excess=delta_energy,
        readings=readings,final_proper_ratios={key:ratio(key) for key in
        ('direct_split','retarded_original_split','retarded_altered_split')})


def curvature_controls():
    rows = []
    for n, pz, width, curvature in ((768,32.,.125,0.),(768,32.,.125,.37),
                                    (1536,64.,.09,.37),(1536,64.,.09,-.14)):
        measurement = run(n,pz,width,curvature,48)
        result = measurement["observations"][-1]
        rows.append(dict(sites=n,pz=pz,width=width,curvature=curvature,
                         material_ratio=result["separation_ratio"],priced_ratio=result["price_ratio"],
                         geometric_limit=measurement["geometry_ratio"]))
    assert abs(rows[0]['priced_ratio']-1) < 1e-10
    assert rows[2]['priced_ratio']<rows[1]['priced_ratio']<1<rows[3]['priced_ratio']
    return rows


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        result = dict(occupied_beam=occupied_beam(),curvature_controls=curvature_controls())
    output = HERE / "branch_optics.json"
    output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(result["occupied_beam"]["final_proper_ratios"],result["curvature_controls"])
