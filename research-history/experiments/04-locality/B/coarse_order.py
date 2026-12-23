"""WP4B-B4 reassessment of WP3A: is the low Myrheim-Meyer dimension of rewriting causal orders a
microscopic artefact that changes under coarse-graining?

Coarse-grainings of a causal order C (transitively closed):
  (a) random decimation: keep each element with probability q, induced order (for a Poisson
      sprinkling this is again a sprinkling at lower density, so MM dimension is invariant);
  (b) late-time restriction: keep only events of the last generations (removes the narrow
      'trunk' of an exponentially growing history).
Compared with sprinklings of 2D and 3D Minkowski diamonds.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "03-causal-rewriting"))
from common import causal as cz  # noqa: E402
from common.rewriting import run, R_WOLFRAM2D, R_ALT2  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(8)


def mm_stats(C, nmin=20, nmax=300):
    M = cz.interval_interiors(C)
    st = cz.interval_statistics(C, M, rng, n_samples=150, nmin=nmin, nmax=nmax)
    return None if st is None else {"mm_median": st["mm_dim_median"], "mm_iqr": st["mm_dim_iqr"], "n": st["n_intervals"]}


res = {}
cases = {}
for rule, G in ((R_WOLFRAM2D, 13), (R_ALT2, 12)):
    H = run([rule], [(0, 0), (0, 0)], G, seed=1)
    par = H.causal_parents()
    C = cz.closure_from_edges(len(par), par)
    cases[f"rewriting:{rule.name} (N={len(par)})"] = (C, np.array(H.ev_gen))
cases["sprinkle Minkowski 2D (N=3000)"] = (cz.sprinkle_diamond_md(3000, 2, rng), None)
cases["sprinkle Minkowski 3D (N=3000)"] = (cz.sprinkle_diamond_md(3000, 3, rng), None)
for name, (C, gen) in cases.items():
    row = {}
    for q in (1.0, 0.5, 0.25):
        keep = np.nonzero(rng.random(C.shape[0]) < q)[0]
        row[f"decimation q={q}"] = mm_stats(C[np.ix_(keep, keep)], nmin=max(10, int(20 * q)), nmax=int(300 * q) + 20)
    if gen is not None:
        late = np.nonzero(gen >= gen.max() - 3)[0]
        row["last 4 generations only"] = mm_stats(C[np.ix_(late, late)], nmin=10, nmax=300)
        # in-degree of the Hasse diagram (links) before and after decimation
        M = cz.interval_interiors(C)
        Lk = cz.links(C, M)
        row["mean_link_in_degree"] = float(Lk.sum(0).mean())
        keep = np.nonzero(rng.random(C.shape[0]) < 0.25)[0]
        Cs = C[np.ix_(keep, keep)]
        Lks = cz.links(Cs, cz.interval_interiors(Cs))
        row["mean_link_in_degree_after_q=0.25"] = float(Lks.sum(0).mean())
    res[name] = row
    print(name, json.dumps(row, default=float)[:700], flush=True)
json.dump(res, open(os.path.join(OUT, "coarse_order.json"), "w"), indent=2, default=float)
