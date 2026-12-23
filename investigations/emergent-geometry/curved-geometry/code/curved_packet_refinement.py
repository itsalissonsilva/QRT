"""Continue the midpoint-bond beam measurements at finer spacings in the same box."""
import json

import numpy as np
from threadpoolctl import threadpool_limits

from curved_packet import MASS, PMOVE, ROOT, run


def main():
    cases = [(f"{label}_{n}",n,PMOVE,m,{}) for n in (1024,8192,16384,32768,131072)
             for label,m in (("massless",0.),("massive",MASS))]
    cases += [("rest",16384,np.zeros(3),MASS,{}),("larger_cutoff",16384,PMOVE,MASS,{"cutoff":184}),
              ("more_times",131072,PMOVE,MASS,{"samples":513}),
              ("more_readout_sites",131072,PMOVE,MASS,{"readout_n":1024}),
              ("match_direct_readouts",1024,PMOVE,MASS,{"samples":33}),
              ("x_width_5",16384,PMOVE,MASS,{"width":5.}),
              ("x_width_2p5",16384,PMOVE,MASS,{"width":2.5})]
    results = {}
    with threadpool_limits(limits=1):
        for key,n,p,m,opts in cases:
            row=run(n,p,m,**({"cutoff":144,"samples":257,"readout_n":512}|opts))
            results[key] = row
            print(key, row.get("ray_displacement_relative_error"), row.get("measured_rate"),
                  row.get("metric_rate_along_measured_beam"),flush=True)
    out=ROOT/"results/curved_packet_refinement.json"
    out.write_text(json.dumps(dict(runs=results),indent=2,allow_nan=False)+"\n",encoding="utf8")


if __name__ == "__main__":
    main()
