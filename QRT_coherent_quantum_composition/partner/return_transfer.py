"""Read exterior polar transport by coherent charge exchange and comparison of actual Fock banks."""
from pathlib import Path
import json

import numpy as np
from scipy.linalg import polar
from scipy.special import xlogy


ROOT = Path(__file__).resolve().parent


def fock_modes(n):
    modes = np.zeros((n,2**n,2**n), complex)
    for i in range(n):
        for bits in range(2**n):
            if bits & (1<<i):
                modes[i,bits^(1<<i),bits] = (-1)**((bits%2**i).bit_count())
    return modes


def setup():
    cs = np.array([.24,.5,.77])
    n = len(cs)
    modes = fock_modes(2*n)
    w = np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    orbitals = np.vstack([np.diag(np.sqrt(cs)),w@np.diag(np.sqrt(1-cs))])
    psi = np.eye(2**(2*n),dtype=complex)[:,0]
    for column in orbitals.T:
        psi = np.tensordot(column,modes.conj().transpose(0,2,1),axes=1)@psi
    hop = (modes[3].conj().T@modes[0]+.6*modes[4].conj().T@modes[2])
    num0,num4 = (modes[i].conj().T@modes[i] for i in (0,4))
    generator = 1j*(hop-hop.conj().T)+.47*num0@num4
    energies, basis = np.linalg.eigh(generator)
    def state(t):
        return basis@(np.exp(-1j*t*energies)*(basis.conj().T@psi))
    exchange = np.array([modes[j]@modes[i].conj().T for j in range(n,2*n) for i in range(n)])/n
    return cs,modes,exchange,state


def read(psi, modes, exchange, n):
    split = psi.reshape(2**n,2**n)
    rho = split.T@split.conj()
    eigen = np.maximum(np.linalg.eigvalsh(rho),0)
    entropy = -np.sum(xlogy(eigen,eigen))
    tapped = exchange@psi
    kraus = tapped@psi.conj()
    raw = tapped@tapped.conj().T
    comparison_states = np.array([(np.outer(b,psi)+np.outer(psi,b)).ravel()/2 for b in tapped])
    one = comparison_states@comparison_states.conj().T
    recovered = 2*one-raw
    ideal = np.outer(kraus,kraus.conj())
    assert max(abs((recovered-ideal).flatten())) < 2e-15
    outcome = n*n*np.real(np.diag(recovered)).reshape(n,n).sum(axis=0)
    annihilated = modes@psi
    density = annihilated@annihilated.conj().T
    x = density[n:,:n]
    assert np.max(abs(n*kraus.reshape(n,n)+x))<2e-15
    w,h = polar(x)
    return dict(entropy=float(entropy), outcome=outcome, x=x, w=w, h=h, density=density,
                one_comparison_error=float(np.max(abs(recovered-ideal))))


def return_test():
    cs,modes,exchange,state = setup()
    n = len(cs)
    center = read(state(0),modes,exchange,n)
    np.testing.assert_allclose(center["outcome"],cs*(1-cs),atol=3e-15)
    # p=1/2 is the removable singularity of the score.
    weights = np.full(n,2.)
    use = cs!=.5
    weights[use] = np.log((1-cs[use])/cs[use])/(1-2*cs[use])
    records = []
    for step in (.002,.0005,.000125):
        rows = [read(state(t),modes,exchange,n) for t in (-step,step)]
        dprob = (rows[1]["outcome"]-rows[0]["outcome"])/(2*step)
        completion = -(rows[1]["entropy"]-rows[0]["entropy"])/(2*step)
        wp = (rows[1]["w"]-rows[0]["w"])/(2*step)
        proj = rows[1]["density"]
        records.append(dict(step=step, completion=float(completion), from_return=float(-weights@dprob),
                            component_probability_slopes=dprob.tolist(),partner_rotation=float(np.linalg.norm(wp)),
                            outside_Slater_manifold=float(np.linalg.norm(proj@proj-proj)),
                            tomography_error=max(r["one_comparison_error"] for r in rows)))
    assert abs(records[-1]["completion"]-records[-1]["from_return"])<1e-7
    assert records[-1]["partner_rotation"]>.05 and abs(records[-1]["completion"])>.05
    assert records[0]["outside_Slater_manifold"]>1e-9
    return dict(reference_occupations=cs.tolist(), normalized_reference_return=center["outcome"].tolist(),
                reference_scores=weights.tolist(), records=records)


if __name__ == "__main__":
    result = return_test()
    print(result["records"][-1])
    (ROOT/"return_transfer.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
