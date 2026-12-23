"""Static, annealed diagonal exchange of equilateral quantum-service triangles."""

from pathlib import Path
import argparse
import json
import math
import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp
from threadpoolctl import threadpool_limits


def build(n, nz, flipped, source_xy=(0, 0)):
    def vertex(x, y):
        return (y % n) * n + x % n

    triangles = []
    for x in range(n):
        for y in range(n):
            a, b = vertex(x, y), vertex(x + 1, y)
            c, d = vertex(x, y + 1), vertex(x + 1, y + 1)
            if flipped and x == 0 and y == 0:
                triangles.extend(((a, b, d), (a, c, d)))
            else:
                triangles.extend(((a, b, c), (b, c, d)))
    degree = np.bincount(np.array(triangles).ravel(), minlength=n*n)
    surface_mass = degree * np.sqrt(3) / 12
    weight = np.zeros((n*n*nz, n*n*nz))
    for z in range(nz):
        offset = z*n*n
        for tri in triangles:
            for k in range(3):
                i, j = tri[k]+offset, tri[(k+1) % 3]+offset
                weight[i, j] += 0.5 / np.sqrt(3)
                weight[j, i] += 0.5 / np.sqrt(3)
        for i in range(n*n):
            j = i + ((z+1) % nz)*n*n
            weight[i+offset, j] += surface_mass[i]
            weight[j, i+offset] += surface_mass[i]
    mass = np.tile(surface_mass, nz)
    grad = np.diag(weight.sum(axis=1)) - weight
    norm = np.sqrt(mass[:, None]*mass[None, :])
    scalar_mass = 0.45
    stiffness = grad/norm + np.eye(len(mass))*scalar_mass**2
    src = vertex(*source_xy)
    local_weight = np.zeros_like(weight)
    local_weight[src, :] = weight[src, :]/2
    local_weight[:, src] = weight[:, src]/2
    local_stiffness = (np.diag(local_weight.sum(axis=1))-local_weight)/norm
    local_stiffness[src, src] += scalar_mass**2
    return dict(stiffness=stiffness, local=local_stiffness, src=src,
                deficit=float(2*np.pi-degree[vertex(1, 0)]*np.pi/3),
                volume=float(mass.sum()))


def oscillator(state, s, beta, windows):
    b = state["stiffness"] + s*state["local"]
    fac = np.ones(len(b))
    fac[state["src"]] = np.sqrt(1+s)
    eig, vec = eigh(fac[:, None]*b*fac[None, :])
    freq = np.sqrt(eig)
    arg = beta*freq/2
    logz = -np.sum(arg + np.log(-np.expm1(-2*arg)))
    thermal = 0.5/np.tanh(arg)
    q = ((vec*(thermal/freq)) @ vec.T)*np.outer(fac, fac)
    p = ((vec*(thermal*freq)) @ vec.T)/np.outer(fac, fac)
    energy = (p[state["src"],state["src"]]+np.sum(state["local"]*q))/2
    modes = []
    for win in windows:
        ix = np.ix_(win, win)
        chol = np.linalg.cholesky(q[ix])
        nu = np.sqrt(np.linalg.eigvalsh(chol.T@p[ix]@chol))
        assert np.min(nu) >= 0.5-1e-12
        modes.append(np.maximum(nu, 0.5))
    return logz, energy, modes


def entropy(modes):
    x = modes-0.5
    keep = x > 0
    return np.sum((x+1)*np.log1p(x)) - np.sum(x[keep]*np.log(x[keep]))


def run(n=5, nz=3, beta=1.6, source_xy=(1, 0)):
    states = [build(n, nz, flag, source_xy) for flag in (False, True)]
    windows = [[0, 1, n, n+1], [0, 1, n, n+1, 2, n+2]]
    step = 1e-4
    def ensemble(s=0.0, u=0.0):
        blocks = [oscillator(st, s, beta, windows) for st in states]
        deficits = np.array([st["deficit"] for st in states])
        logw = np.array([b[0] for b in blocks])-beta*u*deficits
        p = np.exp(logw-logsumexp(logw))
        return p, deficits, blocks
    p0, d, blocks = ensemble()
    h = np.array([b[1] for b in blocks])
    predicted = -beta*(p0@(d*h) - (p0@d)*(p0@h))
    def measured_h(u):
        p, _, blocks = ensemble(u=u)
        return p@np.array([b[1] for b in blocks])
    plus, minus = ensemble(s=step), ensemble(s=-step)
    dp = (plus[0]-minus[0])/(2*step)
    slope = dp@d
    reverse = (measured_h(step)-measured_h(-step))/(2*step)
    assert np.allclose([slope,reverse], predicted, atol=3e-8, rtol=1e-6)
    assert np.allclose(states[0]["volume"],states[1]["volume"])
    rows = []
    for w, win in enumerate(windows):
        cond = np.array([entropy(b[2][w]) for b in blocks])
        shared = -p0@np.log(p0)
        def logtrace(order, probabilities, sectors):
            logs = []
            for prob, b in zip(probabilities,sectors):
                nu = b[2][w]
                moment = -np.sum(np.log((nu+0.5)**order-(nu-0.5)**order))
                logs.append(order*np.log(prob)+moment)
            return logsumexp(logs)
        def replica_entropy(probabilities, sectors):
            return (logtrace(1-step,probabilities,sectors)
                    -logtrace(1+step,probabilities,sectors))/(2*step)
        replica = replica_entropy(p0,blocks)
        exact = shared + p0@cond
        assert abs(replica-exact) < 1e-7
        replica_slope = (replica_entropy(plus[0],plus[2])
                         -replica_entropy(minus[0],minus[2]))/(2*step)
        dcond = np.array([(entropy(b[2][w])-entropy(c[2][w]))/(2*step)
                           for b,c in zip(plus[2],minus[2])])
        flag_slope = -dp@(1+np.log(p0))
        stat_slope = flag_slope + dp@cond + p0@dcond
        assert abs(replica_slope-stat_slope) < 1e-7
        rows.append(dict(material_sites=win, conditional_entropies=cond.tolist(),
                         flag_entropy=shared, full_entropy=exact, replica_entropy=replica,
                         flag_slope=flag_slope, redistribution_slope=dp@cond,
                         intrasector_slope=p0@dcond, full_statistical_slope=stat_slope,
                         replica_slope=replica_slope))
    return dict(size=[n,n,nz], beta=beta, source_xy=source_xy, flip_prob=p0[1],
                deficits=d.tolist(), volumes=[s["volume"] for s in states],
                energy_by_assembly=h.tolist(), curvature_response=slope,
                energy_response_to_deficit_source=reverse,
                mixed_derivative=predicted, regional_entropy=rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    with threadpool_limits(limits=1):
        data = [run(5, 3, 1.6,(1,0)), run(7, 3, 1.6,(1,0)),
                run(7, 3, 1.6,(0,0)), run(7, 3, 1.6,(3,3)), run(7, 3, 3.2,(1,0))]
    out = json.dumps(data, indent=2)
    if args.write:
        Path(__file__).with_name("assembly.json").write_text(out+"\n", encoding="utf-8")
    for row in data:
        print(row["size"], row["beta"], row["source_xy"], row["flip_prob"],
              row["curvature_response"], row["energy_response_to_deficit_source"])


if __name__ == "__main__":
    main()
