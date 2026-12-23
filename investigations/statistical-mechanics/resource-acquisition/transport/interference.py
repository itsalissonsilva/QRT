"""A gauge-invariant loop in the same FCC exchange system at unchanged isolated Bell prices."""
import json
from pathlib import Path
import numpy as np
from contact import GAMMA, LINK, G


def read(angle, wave_number):
    axes = LINK.copy()
    z = np.array([0.,0.,1.])
    axes[0] = np.cos(angle)*LINK[0] + np.sin(angle)*z
    gamma = np.tensordot(axes, GAMMA, axes=1)
    unitaries = 1j*gamma
    u,v = unitaries[[0,2]]
    loop = np.trace(u@v@u.conj().T@v.conj().T)/4
    def energy_squared(k):
        matrix = 2*G*np.tensordot(np.sin(LINK@k),gamma,axes=1)
        return np.linalg.eigvalsh(matrix)[-1]**2
    vectors = np.eye(3)
    inverse = np.diag([energy_squared(wave_number*b)/wave_number**2 for b in vectors])
    for i,j in ((0,1),(0,2),(1,2)):
        directional = energy_squared(wave_number*(vectors[i]+vectors[j]))/wave_number**2
        inverse[i,j] = inverse[j,i] = (directional-inverse[i,i]-inverse[j,j])/2
    gram = (4*G)**2*np.linalg.inv(inverse)
    # Singular values of each isolated hopping are independently unchanged.
    return gram, float(loop.real), np.linalg.svd(unitaries,compute_uv=False)


if __name__ == "__main__":
    b, z = LINK[0], np.array([0.,0.,1.])
    expected = -(np.outer(z,b)+np.outer(b,z))/2
    delta = 1e-5
    rows = []
    for k in (.03,.01,.003,.001):
        plus, lp, sp = read(delta,k)
        minus, lm, sm = read(-delta,k)
        strain = (plus-minus)/(2*delta)
        tilted = [(b+z)/np.sqrt(2),(b-z)/np.sqrt(2)]
        slopes = [(np.trace(strain)-n@strain@n)/2 for n in tilted]
        loop_derivative = (lp-lm)/(2*delta)
        assert abs(loop_derivative-np.sqrt(2))<1e-8
        assert np.max(abs(sp-sm))<2e-14
        rows.append(dict(wave_number=k,loop_derivative=loop_derivative,
                         isolated_link_singular_value_difference=float(np.max(abs(sp-sm))),
                         pole_strain=strain.tolist(),max_strain_error=float(np.max(abs(strain-expected))),
                         tilted_pole_area_slopes=[float(s) for s in slopes],
                         tilted_price_area_slopes=[0.,0.]))
    assert rows[-1]["max_strain_error"]<2e-6
    np.testing.assert_allclose(rows[-1]["tilted_pole_area_slopes"],[.25,-.25],atol=5e-7)
    print("Fixed-price internal rotation:", rows[-1])
    (Path(__file__).resolve().parent/"interference.json").write_text(
        json.dumps(dict(analytic_pole_strain=expected.tolist(),tests=rows),indent=2)+"\n",encoding="utf-8")
