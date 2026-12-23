"""Illustrations of Theorem A (spectral prices are blind to time and coupling strength).

(1) Two qubits, H = J (XX + YY + Delta ZZ), psi0 = |01>:  psi(t) = cos(2Jt)|01> - i sin(2Jt)|10>.
    LOCC spectral points (Jensen-Vrana, bipartite): f_alpha = sum_i lambda_i^alpha.
    alpha = 0 (Strassen / SLOCC): log f = 1 bit for every t in (0, pi/4J)  -> a step function.
    alpha > 0: log f = (1-alpha) H_alpha(lambda) grows continuously from 0.
(2) N = 8 XXZ ring from a product (Neel) state: half-chain Schmidt rank (a Strassen spectral
    point, the flattening rank) versus entanglement entropy, as functions of t.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sgeom import hamiltonians as hm  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "results")
J = 1.0
t = np.linspace(1e-4, np.pi / (4 * J), 400)
lam = np.stack([np.cos(2 * J * t) ** 2, np.sin(2 * J * t) ** 2], axis=1)
curves = {}
for a in (0.0, 0.25, 0.5, 0.75, 0.999):
    if a == 0:
        v = np.log2((lam > 0).sum(1))
    else:
        v = np.log2((lam ** a).sum(1))
    curves[a] = v

# ring of 8 from Neel state
N = 8
Jm, _ = hm.ring(N)
H = hm.xxz_hamiltonian(Jm, 0.5, sparse=False)
E, V = np.linalg.eigh(H)
psi0 = np.zeros(2 ** N, complex)
psi0[int("01" * (N // 2), 2)] = 1
ts = np.geomspace(1e-3, 10, 60)
ranks, ents = [], []
for tt in ts:
    psi = V @ (np.exp(-1j * E * tt) * (V.conj().T @ psi0))
    s = np.linalg.svd(psi.reshape(2 ** (N // 2), -1), compute_uv=False)
    p = s ** 2
    ranks.append(int((s > 1e-13).sum()))
    pp = p[p > 1e-16]
    ents.append(float(-(pp * np.log2(pp)).sum()))

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for a, v in curves.items():
    ax[0].plot(t, v, label=f"α = {a:g}" + ("  (Strassen/SLOCC)" if a == 0 else ""))
ax[0].set_xlabel("evolution time t  (J = 1)")
ax[0].set_ylabel("price of the produced pair  log₂ f_α  [bits]")
ax[0].set_title("Two coupled qubits: only α > 0 prices see the coupling")
ax[0].legend(frameon=False, fontsize=8)
ax2 = ax[1]
ax2.semilogx(ts, np.log2(ranks), "o-", ms=3, label="log₂ Schmidt rank (spectral point)")
ax2.semilogx(ts, ents, "s-", ms=3, label="entanglement entropy (continuous)")
ax2.set_xlabel("evolution time t")
ax2.set_ylabel("bits across the half-chain cut")
ax2.set_title("XXZ ring, N = 8, from a Néel state")
ax2.legend(frameon=False, fontsize=8)
plt.tight_layout()
plt.savefig(os.path.join(OUT, "fig_theoremA_time_blindness.png"), dpi=130)
json.dump({"ring_t": ts.tolist(), "log2_rank": np.log2(ranks).tolist(), "entropy": ents},
          open(os.path.join(OUT, "theoremA_demo.json"), "w"), indent=1)
print("first t with numerically detectable full rank:",
      ts[int(np.argmax(np.array(ranks) == max(ranks)))], "max rank", max(ranks))
