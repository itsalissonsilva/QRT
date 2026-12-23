"""WP9 shared routines (re-uses the audited WP8 core for Choi states and divergences)."""
import sys
from pathlib import Path
import json
import itertools
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "WP8_spectral_relational_theory" / "code"))
from spectral_core import (Process, haar, embed, ptrace, insert_identity, matrix_units, kron,  # noqa: E402,F401
                           sandwiched_D, dmax, g_metric, choi_vector, schmidt_weights, X, Y, Z, I2, PAULIS, expm)

RESULTS = HERE / "results"


def save(name, data):
    RESULTS.mkdir(exist_ok=True)
    p = RESULTS / f"{name}.json"
    p.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(p)


def psd_power(a, p, tol=1e-12):
    w, v = np.linalg.eigh((a + a.conj().T) / 2)
    keep = w > tol
    wp = np.zeros_like(w)
    wp[keep] = w[keep] ** p
    return (v * wp) @ v.conj().T


def petz_Q(rho, sigma, alpha):
    """Petz quantity Tr rho^alpha sigma^(1-alpha) (powers on supports)."""
    return float(np.real(np.trace(psd_power(rho, alpha) @ psd_power(sigma, 1 - alpha))))


def petz_D(rho, sigma, alpha):
    if abs(alpha - 1) < 1e-12:
        return sandwiched_D(rho, sigma, 1.0)
    return float(np.log(petz_Q(rho, sigma, alpha)) / (alpha - 1))


def choi_group(proc, J):
    """Normalised Choi state of the channel to the output set J (R ordered like inputs, then K_J)."""
    d = proc.d_in
    keep = sorted(J)
    dJ = int(np.prod([proc.out_dims[k] for k in keep]))
    out = np.zeros((d * dJ, d * dJ), complex)
    for k in range(proc.d_out):
        pass
    # Heisenberg images of matrix units of the grouped output
    dims_out = proc.out_dims
    for e in matrix_units(dJ):
        # embed e on the grouped factors (in order) with identities elsewhere
        idx_rest = [k for k in range(len(dims_out)) if k not in keep]
        perm = keep + idx_rest
        dr = int(np.prod([dims_out[k] for k in idx_rest])) if idx_rest else 1
        big = np.kron(e.conj().T, np.eye(dr))
        # reorder from (keep, rest) to natural order
        n = len(dims_out)
        sh = [dims_out[k] for k in perm]
        t = big.reshape(sh + sh)
        inv = np.argsort(perm)
        t = t.transpose(list(inv) + [n + i for i in inv])
        Do = proc.d_out
        op = t.reshape(Do, Do)
        out += np.kron(proc.heis(op).T, e)
    return out / d


def erase_group(proc, I, J):
    """Choi state of Phi_J o D_I = (I_{R_I}/d_I) (x) Tr_{R_I} J(Phi_J)."""
    Jm = choi_group(proc, J)
    dJ = int(np.prod([proc.out_dims[k] for k in J]))
    dims = proc.in_dims + [dJ]
    keep = [k for k in range(len(dims)) if k not in I]
    red = ptrace(Jm, dims, keep)
    # insert identities on R_I (in order)
    out = red
    cur_dims = [dims[k] for k in keep]
    for k in sorted(I):
        pos = sum(1 for kk in keep if kk < k) + sum(1 for kk in sorted(I) if kk < k)
        cur = cur_dims[:]
        cur.insert(pos, dims[k])
        out = insert_identity(out, pos, cur) / dims[k]
        cur_dims = cur
    return out


def jv_f(lams, beta):
    lams = np.asarray(lams)
    lams = lams[lams > 1e-14]
    if beta == 0:
        return float(len(lams))
    return float(np.sum(lams ** beta))


def cut_IJ(n, I, J):
    """Factors of the Choi vector (R_1..R_n, K_1..K_n) on the R_{bar I} (x) K_J side of C_IJ."""
    return [k for k in range(n) if k not in I] + [n + j for j in J]
