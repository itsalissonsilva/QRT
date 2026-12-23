"""Actual threshold trials for the bounded, rotation-invariant ancillary readout."""
import json
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

from random_cut_rods import ORIGIN, PORT, TARGETS


def main():
    # Distances used by the instrument are word lengths bounding its voltage.
    # The Cartesian comparison below is made after recording all bills.
    chart = np.vstack([ORIGIN, TARGETS])
    projected = chart - chart.mean(axis=1, keepdims=True)
    bound = 3*max(np.abs(n).sum() for n in chart)
    tasks = [(0, i) for i in range(1,len(chart))] + [(0,1,2),(0,1,3,4),(0,2,4,5,7)]
    counts = np.zeros(len(tasks),dtype=np.int64)
    widths = np.zeros(len(tasks))
    total_width = 0.
    admitted = 0
    accepted_draws = 0
    rng = np.random.default_rng(671324)
    batches = 200
    with threadpool_limits(limits=1):
        for _ in range(batches):
            scores = rng.normal(size=(10000,4))  # four identical vacuum quadratures, equal units
            scores = scores[(scores*scores).sum(axis=1) <= 9]
            heights = scores @ projected.T
            accepted_draws += len(scores)
            threshold = rng.uniform(-bound,bound,(len(scores),1))
            bits = heights > threshold
            split = np.any(bits,axis=1) & ~np.all(bits,axis=1)
            admitted += int(split.sum())
            total_width += np.ptp(heights,axis=1).sum()
            for i, subset in enumerate(tasks):
                flags = bits[:,subset]
                counts[i] += int((np.any(flags,axis=1) & ~np.all(flags,axis=1)).sum())
                widths[i] += np.ptp(heights[:,subset],axis=1).sum()
    comparison = []
    for i, subset in enumerate(tasks):
        charge = counts[i]/admitted
        ref = counts[0]/admitted
        # Delta-method upper bound using a paired Bernoulli triangle inequality.
        bound_se = (np.sqrt(charge*(1-charge)/admitted) +
                    charge/ref*np.sqrt(ref*(1-ref)/admitted))/ref
        row = dict(subset=subset,bills=int(counts[i]),chart_split_probability=charge,
                   calibrated_bond_units=charge/ref, normalized_conditional_width=widths[i]/total_width,
                   ratio_standard_error_upper_bound=bound_se)
        if len(subset)==2:
            x=(chart[subset[1]]-chart[subset[0]]) @ PORT
            target=np.linalg.norm(x)/np.sqrt(3)
            row["external_Dirac_bond_units"]=target
            row["absolute_difference"]=charge/ref-target
            assert abs(charge/ref-target)<5*bound_se
        comparison.append(row)
    data=dict(seed=671324,prepared_quadrature_sets=batches*10000,radial_window_accepted=accepted_draws,
              compulsory_chart_split_trials=admitted,threshold_bound=int(bound),chart_ports=chart.tolist(),
              records=comparison)
    dest=Path(__file__).resolve().parents[1]/"results/gaussian_cut_meter.json"
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print("quadrature sets, radial acceptance, admitted tasks:",batches*10000,accepted_draws,admitted)
    print("largest relative sampled pair-price discrepancy:",
          max(abs(r["absolute_difference"])/r["external_Dirac_bond_units"] for r in comparison if "absolute_difference" in r))


if __name__=="__main__":
    main()
