"""Core finite-dimensional tools for spectral influence of quantum processes (WP8).

Conventions
-----------
* A process is given in the Heisenberg picture by a function ``heis(O_full)`` mapping an
  operator on the full output space to an operator on the full input space, or by a unitary
  W (then heis(O) = W^dag O W) or a list of Kraus operators K (heis(O) = sum K^dag O K).
* Ports are tensor factors; ``in_dims`` and ``out_dims`` list their dimensions.
* Normalised Choi state of a channel Psi: J(Psi) = (id_R (x) Psi)(|Omega><Omega|),
  |Omega> = d^{-1/2} sum_k |k>_R |k>, with the reference R ordered like the input.
  For an output port j: J(Phi_j) = (1/d) sum_a Phi_j^*(E_a^dag)^T (x) E_a over matrix units E_a.
* Input erasure D_i(rho) = I_i/d_i (x) Tr_i rho; its Heisenberg dual E_i is the trace-preserving
  conditional expectation onto I_i (x) B(H_rest).
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm, sqrtm

RESULTS = Path(__file__).resolve().parent / "results"
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1.0 + 0j, -1.0])
PAULIS = (X, Y, Z)


def save(name, data):
    RESULTS.mkdir(exist_ok=True)
    p = RESULTS / f"{name}.json"
    p.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(p)


def kron(*ops):
    out = np.array([[1.0 + 0j]])
    for o in ops:
        out = np.kron(out, o)
    return out


def haar(d, rng):
    z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def embed(op, site, dims):
    """Operator on factor `site` of a tensor product with dimensions `dims`."""
    return kron(*[op if k == site else np.eye(dims[k], dtype=complex) for k in range(len(dims))])


def ptrace(m, dims, keep):
    """Partial trace keeping factors `keep` (sorted order preserved)."""
    n = len(dims)
    keep = sorted(keep)
    t = m.reshape(list(dims) * 2)
    cur = n
    for k in sorted([k for k in range(n) if k not in keep], reverse=True):
        t = np.trace(t, axis1=k, axis2=k + cur)
        cur -= 1
    dk = int(np.prod([dims[k] for k in keep])) if keep else 1
    return t.reshape(dk, dk)


def insert_identity(t, site, dims):
    """I_site (x) t, where t acts on the remaining factors in order."""
    rest = [dims[k] for k in range(len(dims)) if k != site]
    n = len(dims)
    tt = t.reshape(rest * 2)
    full = np.multiply.outer(np.eye(dims[site]), tt)
    out_axes = list(range(2, n + 1))
    in_axes = list(range(n + 1, 2 * n))
    out_axes = out_axes[:site] + [0] + out_axes[site:]
    in_axes = in_axes[:site] + [1] + in_axes[site:]
    d = int(np.prod(dims))
    return full.transpose(out_axes + in_axes).reshape(d, d)


def cond_exp(m, site, dims):
    """E_i(M) = I_i/d_i (x) Tr_i M (HS-orthogonal projection onto the commutant of B(H_i))."""
    rest = [k for k in range(len(dims)) if k != site]
    return insert_identity(ptrace(m, dims, rest), site, dims) / dims[site]


def matrix_units(d):
    for k in range(d):
        for l in range(d):
            e = np.zeros((d, d), complex)
            e[k, l] = 1
            yield e


# ---------------------------------------------------------------- processes
class Process:
    """Channel from input ports (in_dims) to output ports (out_dims) given by Kraus operators."""

    def __init__(self, kraus, in_dims, out_dims):
        self.kraus = [np.asarray(k, complex) for k in kraus]
        self.in_dims = list(in_dims)
        self.out_dims = list(out_dims)
        self.d_in = int(np.prod(in_dims))
        self.d_out = int(np.prod(out_dims))

    @classmethod
    def unitary(cls, w, dims):
        return cls([w], dims, dims)

    def heis(self, o):
        return sum(k.conj().T @ o @ k for k in self.kraus)

    def apply(self, rho):
        return sum(k @ rho @ k.conj().T for k in self.kraus)

    def heis_port(self, e, j):
        return self.heis(embed(e, j, self.out_dims))


def choi_port(proc, j):
    """Normalised Choi state J(Phi_j) on R (x) out_j, R ordered like the input ports."""
    d, dj = proc.d_in, proc.out_dims[j]
    J = np.zeros((d * dj, d * dj), complex)
    for e in matrix_units(dj):
        J += np.kron(proc.heis_port(e.conj().T, j).T, e)
    return J / d


def choi_port_erased(proc, i, j):
    """Normalised Choi state of Phi_j o D_i:  (I_{R_i}/d_i) (x) Tr_{R_i} J(Phi_j)."""
    J = choi_port(proc, j)
    dims = proc.in_dims + [proc.out_dims[j]]
    keep = [k for k in range(len(dims)) if k != i]
    return insert_identity(ptrace(J, dims, keep), i, dims) / proc.in_dims[i]


def chi_gen(proc, i, j):
    """g_{sigma_0}(Delta J, Delta J) = (d_j/d) sum_a ||(1 - E_i) Phi_j^*(G_a)||_2^2 (orthonormal basis)."""
    d, dj = proc.d_in, proc.out_dims[j]
    tot = 0.0
    for e in matrix_units(dj):
        m = proc.heis_port(e, j)
        tot += np.linalg.norm(m - cond_exp(m, i, proc.in_dims)) ** 2
    return dj * tot / d


def chi_qubit_commutator(proc, i, j):
    """WP7 measure (1/(24 d)) sum_{P,Q} ||[Phi_j^*(P_j), Q_i]||_2^2 for qubit ports."""
    d = proc.d_in
    tot = 0.0
    for p in PAULIS:
        m = proc.heis_port(p, j)
        for q in PAULIS:
            qq = embed(q, i, proc.in_dims)
            tot += np.linalg.norm(m @ qq - qq @ m) ** 2
    return tot / (24 * d)


# ---------------------------------------------------------------- divergences
def _psd_power(a, p, tol=1e-13):
    w, v = np.linalg.eigh((a + a.conj().T) / 2)
    w = np.where(w > tol, w, 0.0)
    wp = np.zeros_like(w)
    nz = w > 0
    wp[nz] = w[nz] ** p
    return (v * wp) @ v.conj().T


def sandwiched_Q(rho, sigma, alpha):
    if np.isinf(alpha):
        raise ValueError("use dmax")
    g = (1 - alpha) / (2 * alpha)
    s = _psd_power(sigma, g)
    w = np.linalg.eigvalsh((s @ rho @ s + (s @ rho @ s).conj().T) / 2)
    w = np.clip(w, 0, None)
    return float(np.sum(w ** alpha))


def sandwiched_D(rho, sigma, alpha):
    """Sandwiched Renyi divergence (natural log); alpha=1 gives Umegaki relative entropy."""
    if alpha == 1:
        wr, vr = np.linalg.eigh(rho)
        ws, vs = np.linalg.eigh(sigma)
        lr = (vr * np.log(np.clip(wr, 1e-300, None)) * (wr > 1e-14)) @ vr.conj().T
        ls = (vs * np.log(np.clip(ws, 1e-300, None))) @ vs.conj().T
        return float(np.real(np.trace(rho @ (lr - ls))))
    if np.isinf(alpha):
        return dmax(rho, sigma)
    return float(np.log(sandwiched_Q(rho, sigma, alpha)) / (alpha - 1))


def dmax(rho, sigma):
    s = _psd_power(sigma, -0.5)
    return float(np.log(np.max(np.linalg.eigvalsh(s @ rho @ s))))


def g_metric(x, sigma):
    s = _psd_power(sigma, -0.5)
    return float(np.real(np.trace(x @ s @ x @ s)))


def spectral_influence(proc, i, j, alpha):
    return sandwiched_D(choi_port(proc, j), choi_port_erased(proc, i, j), alpha)


# ---------------------------------------------------------------- pure Choi preparations
def choi_vector(w, dims):
    """Normalised Choi vector (I (x) W)|Omega> with factor order (R_1..R_n, out_1..out_n)."""
    d = w.shape[0]
    vec = np.zeros((d, d), complex)            # rows: R basis k, cols: output
    for k in range(d):
        vec[k] = w[:, k]
    return vec.reshape(-1) / np.sqrt(d)


def schmidt_weights(psi, dims, left):
    """Normalised Schmidt weights of psi across (left | complement) for factors with dims."""
    n = len(dims)
    right = [k for k in range(n) if k not in left]
    t = psi.reshape(dims).transpose(list(left) + right)
    dl = int(np.prod([dims[k] for k in left]))
    s = np.linalg.svd(t.reshape(dl, -1), compute_uv=False)
    w = s ** 2
    return w[w > 1e-14] / w.sum()


def influence_cut(n, i, j):
    """Factors of the Choi vector (R_1..R_n,out_1..out_n) on the R_{bar i} out_j side of C_ij."""
    return [k for k in range(n) if k != i] + [n + j]
