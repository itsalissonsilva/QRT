"""Matrix elements of two physical normal transformations on soft incoming excitations."""
import json
from pathlib import Path

import numpy as np

from pulse import J, PORT, WILSON, band


def measure(p, stiffness_over_inertia):
    # The locally linear lapse limit is forward scattering: q/p tends to zero.
    # At fixed q/p, scalar and spinor momentum-density form factors differ.
    q = p*p/4
    ex = PORT[:,0]
    a, b = band(np.array([(p-q/2)*ex, (p+q/2)*ex]))
    ea, eb = np.linalg.norm(a), np.linalg.norm(b)
    na, nb = a/ea, b/eb
    w = np.cos(q*ex/2)
    u = np.r_[-(np.sin(p*ex)*w) @ PORT/4, WILSON*np.mean((w-np.cos(p*ex))*w)]
    # Spin-averaged forward matrix element, divided by the identically
    # transported number-density matrix element of the incoming spinor.
    vertex_m = J * ((na + nb) @ u)/(1+na@nb)
    current_m = J*(eb-ea)*vertex_m/(q*p)

    da = 2*np.sin((p-q/2)*ex/2)
    db = 2*np.sin((p+q/2)*ex/2)
    wa, wb = [np.sqrt(stiffness_over_inertia * (d@d)) for d in (da, db)]
    root = np.sqrt(wa*wb)
    vertex_r = (root + stiffness_over_inertia * (da*w)@db/root)/2
    current_r = (wb-wa)*vertex_r/(q*p)
    return dict(p=p, lapse_momentum=q, matter_current_over_p=current_m,
                frame_current_over_p=current_r, frame_to_matter=current_r/current_m)


def main():
    results = {}
    for name, ratio in [('matched',J**2/4), ('slower_frame',J**2/16)]:
        rows = [measure(p,ratio) for p in (.4,.2,.1,.05,.025,.0125)]
        target = 4*ratio/J**2
        assert abs(rows[-1]['frame_to_matter']-target)<1e-4
        results[name] = rows
        print(name, rows[0]['frame_to_matter'], rows[-1]['frame_to_matter'])
    Path(__file__).with_name("normal_charge.json").write_text(json.dumps(results,indent=2)+"\n")


if __name__ == "__main__":
    main()

