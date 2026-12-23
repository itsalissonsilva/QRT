"""Common station frames on a 4 x 2 x 2 BCC quotient, one Wilson spin copy."""
from argparse import ArgumentParser
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh
from threadpoolctl import threadpool_limits

N = 4
RW = .5
TAU = .075
SIGX = np.array([[0., 1.], [1., 0.]])
SIGZ = np.diag([1., -1.])
CONFIGS = [i for i in range(256) if i.bit_count() == 4]


def fock(one):
    """Number-conserving second quantization, mode order (x, spinor)."""
    out = np.zeros((70, 70), complex)
    positions = {mask: i for i, mask in enumerate(CONFIGS)}
    for a, b in zip(*one.nonzero()):
        for j, occ in enumerate(CONFIGS):
            if not (occ >> b) & 1:
                continue
            rest = occ ^ (1 << b)
            if (rest >> a) & 1:
                continue
            parity = ((occ & ((1 << b) - 1)).bit_count()
                      + (rest & ((1 << a) - 1)).bit_count())
            out[positions[rest | (1 << a)], j] += (-1)**parity * one[a, b]
    return sp.csr_matrix(out)


def bundles():
    hs = []
    for x in range(N):
        y = (x + 1) % N
        s, t = slice(2*x, 2*x+2), slice(2*y, 2*y+2)
        h = np.zeros((8, 8), complex)
        h[s, s] = h[t, t] = RW * SIGZ / 2
        h[s, t] = np.exp(1j*np.pi/N) * (1j*SIGX - RW*SIGZ) / 2
        h[t, s] = h[s, t].conj().T
        hs.append(fock(h))
    return hs


def frame_space(d):
    phases = np.array([(0, *p) for p in product(range(d), repeat=3)])
    momenta = np.fft.fftfreq(d)*d
    kernel = np.fft.ifft(momenta**2).real * TAU
    kinetics = []
    for x in range(N):
        obs = np.zeros((len(phases), len(phases)))
        for col, config in enumerate(phases):
            for shift, amp in enumerate(kernel):
                target = config.copy()
                target[x] += shift
                coords = (target[1:] - target[0]) % d
                row = np.ravel_multi_index(tuple(coords), (d, d, d))
                obs[row, col] += amp
        kinetics.append(sp.csr_matrix(obs))
    c = np.cos(2*np.pi*(np.roll(phases, -1, axis=1)-phases)/d)
    return phases, kinetics, c


class Region:
    """Reorder modes with their fermionic sign before tracing the complement."""

    def __init__(self, phases, d, active):
        other = [i for i in range(N) if i not in active]
        self.shape = (d**len(active), 4**len(active), d**len(other), 4**len(other))
        coords = []
        signs = []
        for shift in range(d):
            for p in phases:
                phi = (p + shift) % d
                r = np.ravel_multi_index(tuple(phi[active]), (d,)*len(active))
                s = np.ravel_multi_index(tuple(phi[other]), (d,)*len(other))
                for mask in CONFIGS:
                    occ = [(mask >> (2*x)) & 3 for x in range(N)]
                    a = sum(occ[x]*4**k for k,x in enumerate(active))
                    b = sum(occ[x]*4**k for k,x in enumerate(other))
                    order = active + other
                    inv = sum(occ[x].bit_count()*occ[y].bit_count()
                              for j,x in enumerate(order) for y in order[j+1:] if y<x)
                    coords.append((r, a, s, b))
                    signs.append((-1)**inv)
        self.coords = tuple(np.array(coords).T)
        self.signs = np.array(signs)/np.sqrt(d)
        self.d = d

    def expand(self, v):
        arr = np.zeros(self.shape, complex)
        arr[self.coords] = self.signs*np.tile(v, self.d)
        return arr

    def module(self, ground):
        base = self.expand(ground)
        axes = ((0, 1), (1,), (0,))
        mats, entropy, support = [], [], []
        for dims in axes:
            perm = dims + tuple(k for k in range(4) if k not in dims)
            nrow = np.prod([self.shape[k] for k in dims])
            a = base.transpose(perm).reshape(nrow, -1)
            u, s, _ = np.linalg.svd(a, full_matrices=False)
            p = s*s
            pos = p > 1e-28
            logp = np.zeros_like(p)
            logp[pos] = -np.log(p[pos])
            ka = (u*logp)@(u.conj().T@a)
            mats.append(ka.reshape([self.shape[k] for k in perm]).transpose(np.argsort(perm)))
            entropy.append(float(p@logp))
            support.append(int(np.count_nonzero(pos)))
        return mats, entropy, support

    def slope(self, v, mats):
        a = self.expand(v)
        full, matter, frame = [float(2*np.vdot(a, k).real) for k in mats]
        return dict(full=full, matter=matter, frames=frame,
                    conditional=full-matter, correlation=full-matter-frame)


def run(d, g):
    phases, kinetic, c = frame_space(d)
    hs = bundles()
    nr = len(phases)
    ident = sp.eye(70, format="csr")
    cs = [sp.diags(c[:, e]) for e in range(N)]
    amps = 1 + g*c
    bond = [sp.kron(sp.diags(amps[:,e]), hs[e], format="csr") for e in range(N)]
    kin = [sp.kron(k, ident, format="csr") for k in kinetic]
    ham = sum(kin) + sum(bond)
    start = np.random.default_rng(2026).normal(size=ham.shape[0])
    energy, vec = eigsh(ham, k=2, which="SA", v0=start, tol=3e-12)
    ids = np.argsort(energy)
    energy, psi = energy[ids], vec[:,ids[0]]
    residual = np.linalg.norm(ham@psi-energy[0]*psi)
    prob = np.sum(np.abs(psi.reshape(nr,70))**2, axis=1)
    J = np.sqrt(prob@(amps**2))
    target = {tag: Region(phases, d, active) for tag,active in
              (("0", [0]), ("01", [0,1]), ("12", [1,2]))}
    mod = {k: reg.module(psi) for k, reg in target.items()}
    regions = {k: dict(entropies_full_matter_frames=m[1], positive_schmidt_weights=m[2])
               for k,m in mod.items()}
    hsplit = [kin[x] + (bond[x]+bond[(x-1)%N])/2 for x in range(N)]
    number0 = sp.kron(sp.eye(nr), fock(np.diag([1.,1.,0,0,0,0,0,0])), format="csr")
    mass0 = sp.kron(sp.eye(nr), fock(np.diag([1.,-1.,0,0,0,0,0,0])), format="csr")
    probes = {}
    for name, f, ext in [
        ("uniform", [1,1,1,1], None), ("lapse0", [1,0,0,0], None),
        ("lapse1", [0,1,0,0], None), ("lapse_alt", [1,-1,1,-1], None),
        ("matter_mass0", None, mass0), ("matter_number0", None, number0)]:
        hf = sum(a*h for a,h in zip(f,hsplit)) if f is not None else ext
        v = ham@(hf@psi)-hf@(ham@psi)
        v -= psi*np.vdot(psi,v)
        dprob = 2*np.real(np.sum(np.conj(v.reshape(nr,70))*psi.reshape(nr,70), axis=1))
        dc = dprob@c
        dj = (dprob@(amps**2))/(2*J)
        # bin the joint diagonal record by the four unsigned cyclic distances
        dif = (np.roll(phases, -1, axis=1)-phases) % d
        folded = np.minimum(dif, d-dif)
        _, group = np.unique(folded, axis=0, return_inverse=True)
        record_speed = .5*np.sum(np.abs(np.bincount(group, weights=dprob)))
        marginal_speeds = [.5*np.sum(np.abs(np.bincount(folded[:,k], weights=dprob)))
                           for k in range(N)]
        # The symmetric eight-port star has isotropic gain (J_left+J_right)/2.
        local_gain = (J + np.roll(J,1)) / 2
        dsurf = -(dj + np.roll(dj,1)) / local_gain**3
        lhs = []
        rhs = []
        if f is not None:
            for e in range(N):
                ce = sp.kron(cs[e], ident, format="csr")
                def yp(vv):
                    return ham@(hf@vv)-hf@(ham@vv)
                lhs.append(yp(ce@psi)-ce@yp(psi))
                acc = np.zeros_like(psi)
                for x in range(N):
                    for a in [x,(x-1)%N]:
                        coeff = (f[a]+f[(a+1)%N])/2 - f[x]
                        if coeff:
                            comm = kinetic[x]@cs[a]-cs[a]@kinetic[x]
                            double = comm@cs[e]-cs[e]@comm
                            acc += (coeff*g)*(sp.kron(double, hs[a], format="csr")@psi)
                rhs.append(acc)
        else:
            for e in range(N):
                ce = sp.kron(cs[e], ident, format="csr")
                w = ce@psi
                lhs.append(ham@(hf@w)-hf@(ham@w)-ce@v)
            rhs = [np.zeros_like(q) for q in lhs]
        probes[name] = dict(tangent_norm=float(np.linalg.norm(v)), mean_cos=dc.tolist(),
            gain_rms=dj.tolist(), station_transverse_area=dsurf.tolist(),
            joint_cos_record_total_variation_speed=float(record_speed),
            one_cos_record_total_variation_speeds=marginal_speeds,
            adjacent_cos_product=(dprob@(c*np.roll(c,1,axis=1))).tolist(),
            modular={key: obj.slope(v, mod[key][0]) for key,obj in target.items()},
            site_energy=[float(2*np.vdot(v,h@psi).real) for h in hsplit],
            price_commutator_vacuum_norm=[float(np.linalg.norm(q)) for q in lhs],
            double_commutator_identity_max=float(max(np.linalg.norm(a-b) for a,b in zip(lhs,rhs))))
    return dict(angle_points=d,coupling=g,kinetic=TAU,wilson=RW,sites=4,
        energy=float(energy[0]),excitation_gap_same_global_sector=float(energy[1]-energy[0]),
        residual=float(residual),dimension=int(ham.shape[0]),mean_cos=(prob@c).tolist(),
        gain_rms=J.tolist(),regions=regions,probes=probes)


if __name__ == "__main__":
    ap = ArgumentParser()
    ap.add_argument("--angles", type=int, default=3)
    ap.add_argument("--coupling", type=float, default=.25)
    args = ap.parse_args()
    with threadpool_limits(limits=1):
        data = run(args.angles, args.coupling)
    path = Path(__file__).with_name(f"station_d{args.angles}_g{args.coupling:g}.json")
    path.write_text(json.dumps(data, indent=2)+"\n", encoding="utf-8")
    print(path.name, data["energy"], data["residual"])
