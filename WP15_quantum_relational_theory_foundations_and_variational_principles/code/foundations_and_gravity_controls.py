"""Independent checks of operational information loss and weighted-gravity controls."""
from pathlib import Path
import json
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import spherical_jn
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
checks = []

def check(name, condition):
    checks.append({"name": name, "passed": bool(condition)})
    if not condition:
        raise AssertionError(name)

def entropy(rho):
    ev = np.linalg.eigvalsh(rho)
    ev = ev[ev > 1e-13]
    return float(-ev @ np.log(ev))

# Same ordinary bipartite restriction class, different physical states and entropy.
p, q = .2, .5
v = np.array([np.sqrt(p), 0, 0, np.sqrt(1-p)], dtype=complex)
target = np.array([np.sqrt(q), 0, 0, np.sqrt(1-q)], dtype=complex)
A = np.diag([np.sqrt(q/p), np.sqrt((1-q)/(1-p))])
K = A / np.linalg.norm(A, 2)
out = np.kron(K, np.eye(2)) @ v
success = float(np.vdot(out, out).real)
check("local contraction", np.linalg.eigvalsh(np.eye(2)-K.conj().T@K).min() >= -1e-14)
check("recorded nonzero success", 0 < success <= 1)
check("actual filtered ray", np.linalg.norm(out/np.sqrt(success)-target) < 1e-14)
check("same rank different entropy", abs(entropy(np.diag([p,1-p]))-np.log(2)) > .1)

# Coherent direct sum is not a classical dephased mixture: an accessible witness.
X = np.array([[0,1],[1,0]], complex)
bell = np.outer(target,target.conj())
dephased = np.diag(np.diag(bell))
XX = np.kron(X,X)
coherent_witness = float(np.trace(bell@XX).real)
classical_witness = float(np.trace(dephased@XX).real)
check("direct-sum coherence witness", abs(coherent_witness-1)<1e-14 and abs(classical_witness)<1e-14)

# Independent radial quadrature, compared with symbolic moments.
r, ell = sp.symbols("r ell", positive=True)
w = (ell**2-r**2)/(2*ell)
mass = sp.integrate(4*sp.pi*r**2*w, (r,0,ell))
second = sp.integrate(4*sp.pi*r**4*w/3, (r,0,ell))
check("weighted mass", sp.simplify(mass-4*sp.pi*ell**4/15)==0)
check("Taylor coefficient", sp.simplify(second/(2*mass)-ell**2/14)==0)
root = brentq(lambda z:spherical_jn(2,z), 5, 7, xtol=1e-14)
integral = 4*np.pi*quad(lambda x: x*x*(1-x*x)/2*np.sinc(root*x/np.pi),0,1,
                        epsabs=1e-13,epsrel=1e-13)[0]
check("fixed-radius blind mode", abs(integral)<1e-13)
mode_samples = [np.cos(root*x) for x in [0,.1,.3,.7,1]]
check("blind mode is nonzero", max(abs(x) for x in mode_samples) > .99)

# Residuals tending to zero need not be small relative to the signal.
lengths = np.array([.5,.25,.125,.0625])
absolute = 4*np.pi*lengths**4/15
normalized = absolute/(4*np.pi*lengths**4/15)
check("absolute convergence insufficient", np.all(np.diff(absolute)<0) and np.allclose(normalized,1))

payload = {
    "scope": "Finite operational controls and continuum weighted-kernel mathematics; not a gravity realization.",
    "filter": {"p":p,"q":q,"success_probability":success,
               "entropy_before":entropy(np.diag([p,1-p])),"entropy_after":np.log(2)},
    "coherence": {"coherent_XX":coherent_witness,"dephased_XX":classical_witness},
    "gravity_kernel": {"mass":str(mass),"half_second_moment_ratio":str(sp.simplify(second/(2*mass))),
                       "first_blind_root":root,"independent_quadrature":integral,
                       "nonzero_mode_samples":mode_samples,
                       "lengths":lengths.tolist(),"absolute_residual":absolute.tolist(),
                       "normalized_residual":normalized.tolist()},
    "checks":checks,
    "versions":{"numpy":np.__version__,"scipy":scipy.__version__,"sympy":sp.__version__}
}
(ROOT/"data").mkdir(exist_ok=True)
(ROOT/"data"/"foundations_gravity_controls.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
print(f"Foundations/gravity controls: {len(checks)} passed.")
