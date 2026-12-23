"""Check a collective record operation using its finite Fock-space implementation.

This is an information receiver. No optical area or gravitational equation is
implemented. The second calculation measures the conditioning of the cyclic
orientation test; its inputs are only the independently specified routing maps.
"""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm


def annihilation(j,n):
    sign = np.diag([1.,-1.])
    lower = np.array([[0.,1.],[0.,0.]])
    result = np.ones((1,1))
    for i in range(n):
        result = np.kron(result,sign if i<j else lower if i==j else np.eye(2))
    return result


def read_covariance(rho,ports):
    return np.array([[np.trace(rho@a.T@b).real for b in ports] for a in ports])


def measured_flag(rho,n,ports):
    port = sum(x*a for x,a in zip(n,ports))
    return float(np.trace(rho@port.T@port).real)


def route(rho,n,r,p):
    ports = [annihilation(j,4) for j in range(4)]
    mode = sum(x*a for x,a in zip(n,ports[:3]))
    anc = ports[-1]
    unitary = expm(np.arccos(r)*(mode.T@anc-anc.T@mode))
    both = unitary@np.kron(rho,np.diag([1-p,p]))@unitary.T
    system = np.trace(both.reshape(8,2,8,2),axis1=1,axis2=3)
    total_n = sum(c.T@c for c in ports)
    assert np.linalg.norm(unitary.T@total_n@unitary-total_n)<1e-13
    return system


def tensor_basis():
    elements = [np.diag(row) for row in np.eye(3)]
    for i,j in ((0,1),(1,2),(0,2)):
        a = np.zeros((3,3))
        a[i,j] = a[j,i] = 1/np.sqrt(2)
        elements.append(a)
    return np.array(elements)


def main():
    d0,d1 = 2,5
    p = d1/(d0+d1)
    one = np.diag([1-p,p])
    ref = np.kron(np.kron(one,one),one)
    ports = [annihilation(j,3) for j in range(3)]
    charges = sum(c.T@c for c in ports).diagonal()
    def equilibrate(rho):
        return rho*(charges[:,None]==charges[None,:])
    rng = np.random.default_rng(48512)
    # Positive tests include arbitrary coherences and correlations across all
    # number sectors before native phase averaging.
    raw = rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
    other = raw@raw.conj().T
    other /= np.trace(other)
    state = equilibrate(.8*ref+.2*other)
    u = np.array([1.,-2.,3.])/np.sqrt(14.)
    n = np.array([2.,2.,1.])/3.
    q = read_covariance(state-ref,ports)
    assert abs(measured_flag(state-ref,u,ports)-u@q@u)<1e-13
    slope = np.log(d1/d0)
    def optimal_completion(flag):
        probabilities = np.r_[np.full(d0,(1-flag)/d0),np.full(d1,flag/d1)]
        s_total = -probabilities@np.log(probabilities)
        return s_total + flag*np.log(flag)+(1-flag)*np.log1p(-flag)
    rows = []
    golden = (1+np.sqrt(5))/2
    normals = np.array([[0,1,golden],[0,1,-golden],[1,golden,0],[1,-golden,0],
                        [golden,0,1],[golden,0,-1]],float)/np.sqrt(1+golden**2)
    basis = tensor_basis()
    for r in (.25,.5,.9,.99,1.):
        g = np.eye(3)-(1-r)*np.outer(n,n)
        out = route(state,n,r,p)
        out_ref = route(ref,n,r,p)
        assert np.linalg.norm(out_ref-ref)<1e-13
        observed = read_covariance(out-out_ref,ports)
        err = np.linalg.norm(observed-g@q@g.T)
        assert err<1e-13
        pu = measured_flag(out,u,ports)
        # Receiver is a measured classical flag with an exterior determined by
        # its address space. Read C from the entropy of its actual optimizer.
        paid = optimal_completion(pu)-optimal_completion(p)
        predicted = slope*(g.T@u)@q@(g.T@u)
        assert abs(paid-predicted)<1e-13
        orbit = np.array([(np.eye(3)-(1-r*r)*np.outer(v,v))/np.sqrt(3) for v in normals])
        gram = np.einsum("aij,nij->an",basis,orbit)
        sv = np.linalg.svd(gram,compute_uv=False)
        expected = [np.sqrt(2/3)*(2+r*r)]+[2*abs(1-r*r)/np.sqrt(15)]*5
        np.testing.assert_allclose(sv,expected,rtol=1e-13,atol=1e-15)
        rows.append(dict(amplitude_gain=r,frame_singular_values=sv.tolist(),
                         frame_rank=int(np.linalg.matrix_rank(gram)),covariance_error=err,
                         incremental_merging_nats=paid,transport_prediction_nats=predicted))
    record = dict(flag_probability=p, reference_completion_nats=optimal_completion(p),
                  marginal_conversion_nats=slope, native_fixed_algebra_dimension=20,
                  tested_screen_record_dimension=6, routing=rows,
                  scope="Statistical receiver and accessible directional probes only.")
    Path(__file__).with_name("receiver.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    print("Merging slope",slope,"nats per unit flag probability; singular values",rows[1]["frame_singular_values"])


if __name__=="__main__":
    main()
