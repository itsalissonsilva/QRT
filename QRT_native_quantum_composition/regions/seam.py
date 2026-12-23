"""Adjacent correlated patches, their transmission costs, and fixed-duration refinement."""
from pathlib import Path
import json
import numpy as np


OUT = Path(__file__).with_suffix(".json")
I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


def partial(matrix, keep):
    n = int(np.log2(len(matrix)))
    omitted = [i for i in range(n) if i not in keep]
    order = list(keep) + omitted
    arranged = matrix.reshape([2] * (2*n)).transpose(order + [i+n for i in order])
    return np.trace(arranged.reshape(2**len(keep), 2**len(omitted),
                                     2**len(keep), 2**len(omitted)), axis1=1, axis2=3)


def entropy(rho, sites):
    vals = np.linalg.eigvalsh(partial(rho, sites))
    return -np.dot(vals, np.log(vals))


def cmi(rho, a, b, cond):
    return (entropy(rho, a+cond)+entropy(rho, b+cond)
            - entropy(rho, cond)-entropy(rho, a+b+cond))


def mutual(rho, a, b):
    return entropy(rho,a)+entropy(rho,b)-entropy(rho,a+b)


def patches(angle):
    """Order M1,E1,M2,E2. E1 feels a contact controlled by the neighboring flag."""
    prob = [[0.43,0.07],[0.12,0.38]]
    exterior1 = [(I2+0.48*X+0.17*Z)/2,(I2-0.35*X+0.20*Y)/2]
    exterior2 = [(I2+0.41*Y)/2,(I2+0.29*Z)/2]
    state = np.zeros((16,16), dtype=complex)
    for i in (0,1):
        for j in (0,1):
            rot = np.cos(j*angle)*I2-1j*np.sin(j*angle)*Z
            factors = (np.diag(I2[i]), rot@exterior1[i]@rot.conj().T,
                       np.diag(I2[j]), exterior2[j])
            state += prob[i][j]*np.kron(np.kron(factors[0],factors[1]),
                                        np.kron(factors[2],factors[3]))
    return state


def record(state):
    full = mutual(state,[0,1],[2,3])
    matter = mutual(state,[0],[2])
    first = [cmi(state,[1],[2],[0]),cmi(state,[3],[0,1],[2])]
    reversed_order = [cmi(state,[3],[0],[2]),cmi(state,[1],[2,3],[0])]
    assert abs(full-matter-sum(first))<5e-14
    assert abs(full-matter-sum(reversed_order))<5e-14
    return {"patch_mutual_information":full,"matter_mutual_information":matter,
            "joining_loss":full-matter,"two_sequential_qubit_rates":
            (np.array(first)/(2*np.log(2))).tolist(),"reversed_qubit_rates":
            (np.array(reversed_order)/(2*np.log(2))).tolist()}


def bkm(state,tangent):
    vals, vecs = np.linalg.eigh(state)
    delta = vals[:,None]-vals[None,:]
    logs = np.log(vals)
    kernel = np.divide(logs[:,None]-logs[None,:],delta,
                       out=np.broadcast_to(1/vals[:,None],delta.shape).copy(),
                       where=abs(delta)>1.e-11)
    return float(np.sum(abs(vecs.conj().T@tangent@vecs)**2*kernel))


def strength(state,tangent):
    vals, vecs = np.linalg.eigh(state)
    inv = (vecs / np.sqrt(vals))@vecs.conj().T
    return float(np.max(abs(np.linalg.eigvalsh(inv@tangent@inv))))


def response(angle):
    h = 1.e-5
    state = patches(angle)
    tangent = (patches(angle+h)-patches(angle-h))/(2*h)
    g = bkm(state,tangent)
    b = strength(state,tangent)
    data = record(state)
    slope = (record(state+h*tangent)["joining_loss"]-
             record(state-h*tangent)["joining_loss"])/(2*h)
    delta = max(0.,data["joining_loss"])
    u = min(np.sqrt(delta/g), 0.5/b)
    bound = delta/u+u*g if u else 0.
    data.update(angle=angle,log_score_susceptibility=g,relative_tangent_bound=b,
                joining_derivative=slope,derivative_upper_bound=bound,
                frobenius_state_derivative=float(np.linalg.norm(tangent)),
                frobenius_matter_derivative=float(np.linalg.norm(partial(tangent,[0,2]))))
    assert abs(slope)<bound+2e-9
    return data


def fixed_duration():
    """Bloch representation of physical isotropic depolarization plus z precession."""
    def transfer(duration, rate, frequency):
        angle = frequency*duration
        rot = np.array([[np.cos(angle),-np.sin(angle),0],
                        [np.sin(angle),np.cos(angle),0],[0,0,1]])
        return np.exp(-rate*duration)*rot
    total, rate, frequency = 1.2,0.44,0.73
    initial = np.array([0.7,0.,0.])
    coarse = transfer(total,rate,frequency)@initial
    output = []
    eps = 1.e-5
    for subdivisions in (1,2,8,64,512):
        def evolved(r,f):
            step = transfer(total/subdivisions,r,f)
            return np.linalg.matrix_power(step,subdivisions)@initial
        slopes = np.column_stack(((evolved(rate+eps,frequency)-evolved(rate-eps,frequency))/(2*eps),
                                  (evolved(rate,frequency+eps)-evolved(rate,frequency-eps))/(2*eps)))
        output.append(dict(subdivisions=subdivisions,
                           error=float(np.linalg.norm(evolved(rate,frequency)-coarse)),
                           slope_singular_values=np.linalg.svd(slopes,compute_uv=False).tolist()))
    return output


def three_patches():
    rng = np.random.default_rng(91207)
    factor = rng.normal(size=(64,64))+1j*rng.normal(size=(64,64))
    state = factor@factor.conj().T + 8*np.eye(64)
    state /= np.trace(state)
    tangent = np.diag(np.linspace(-.012,.012,64)).astype(complex)
    matter = [0,2,4]
    all_sites = list(range(6))
    def total_loss(state):
        return (sum(entropy(state,[i,i+1])-entropy(state,[i]) for i in matter)
                + entropy(state,matter)-entropy(state,all_sites))
    rates = []
    for order in [[0,2,4],[4,2,0],[2,4,0]]:
        released = []
        path = []
        for i in order:
            other = [m for m in matter if m!=i]+released
            path.append(cmi(state,[i+1],other,[i])/(2*np.log(2)))
            released.append(i+1)
        assert abs(2*np.log(2)*sum(path)-total_loss(state)) < 4e-14
        rates.append(path)
    def sub_bkm(sites):
        return bkm(partial(state,sites),partial(tangent,sites))
    g = sub_bkm(all_sites)
    curvature = g-sub_bkm(matter)-sum(sub_bkm([i,i+1])-sub_bkm([i]) for i in matter)
    # Five-point derivative permits a wider step for the nearly cancelling entropy sums.
    step = 1e-3
    values = [total_loss(state+j*step*tangent) for j in (-2,-1,0,1,2)]
    finite = (-values[0]+16*values[1]-30*values[2]+16*values[3]-values[4])/(12*step**2)
    assert abs(curvature-finite)<5e-6 and curvature <= g+1e-12
    return dict(joining_loss=total_loss(state),rates_qubits=rates,
                susceptibility=g,seam_curvature=curvature,finite_difference_curvature=finite)


if __name__ == "__main__":
    records = {"correlated_seams":[response(a) for a in (0.,0.03,0.2,0.55)],
               "three_quantum_patches":three_patches(),
               "same_channel_subdivision":fixed_duration()}
    print("seam at reference",records["correlated_seams"][0])
    print("perturbed seam",records["correlated_seams"][-1])
    print("finest subdivision",records["same_channel_subdivision"][-1])
    OUT.write_text(json.dumps(records,indent=2)+"\n",encoding="utf-8")
