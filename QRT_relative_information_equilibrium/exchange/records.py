"""Compare a number-conserving quantum exchange equilibrium with the collar functional."""
import json
from pathlib import Path

import numpy as np
from scipy.special import entr, gammaln, logsumexp
from threadpoolctl import threadpool_limits


HERE = Path(__file__).resolve().parent


def sector_model(ng, nm):
    total = (ng+nm)//2
    k = np.arange(max(0, total-nm), min(ng, total)+1)
    def log_binomial(n, counts):
        return gammaln(n+1)-gammaln(counts+1)-gammaln(n-counts+1)
    log_g = log_binomial(ng, k)
    log_m = log_binomial(nm, total-k)
    log_w = log_g + log_m
    p = np.exp(log_w-logsumexp(log_w))
    optimum = np.exp(2*log_w/3-logsumexp(2*log_w/3))
    def stats(dist):
        h = entr(dist).sum()
        matter = dist @ log_m + h
        boundary = dist @ log_g + h/2
        return dict(matter=matter, boundary=boundary, functional=matter+boundary,
                    label_entropy=h, variance=dist @ (k-dist@k)**2)
    return dict(geometry_sites=ng, matter_sites=nm, total_excitations=total,
                reference=stats(p), functional_maximum=stats(optimum),
                variance_ratio=stats(optimum)["variance"]/stats(p)["variance"],
                functional_gain=stats(optimum)["functional"]-stats(p)["functional"],
                excess_over_microcanonical_log_count=stats(p)["functional"]-logsumexp(log_w))


def small_specimen(ng=2,nm=4):
    total_sites = ng+nm
    charge = total_sites//2
    labels = np.array([x for x in range(1<<total_sites) if x.bit_count()==charge])
    index = {int(v):i for i,v in enumerate(labels)}
    kg = np.array([(int(x) % (1<<ng)).bit_count() for x in labels])
    initial = np.ones(len(labels))/np.sqrt(len(labels))
    generator = np.zeros((len(labels),len(labels)))
    hamiltonian = np.zeros_like(generator)
    for col,label in enumerate(labels):
        for i in range(total_sites-1):
            if (label>>i ^ label>>(i+1)) & 1:
                other = int(label ^ (3<<i))
                hamiltonian[col,col] += 1
                hamiltonian[index[other],col] -= 1
        # A diagonal control on the site immediately to the left of the
        # geometry/matter interface modulates a reversible exchange there.
        g, m = ng-1, ng
        if ((label>>g)&1)==0 and ((label>>m)&1)==1:
            target = index[int(label ^ (1<<g) ^ (1<<m))]
            sign = 2*((label>>(g-1))&1)-1
            generator[target,col] = sign
            generator[col,target] = -sign
    assert np.linalg.norm(hamiltonian @ initial) < 1e-12
    assert np.linalg.eigvalsh(hamiltonian)[1]>.01
    tangent = generator @ initial
    active = np.any(generator!=0,axis=1)
    def actual(theta):
        # Each connected two-dimensional subspace is rotated exactly.
        amp = initial.copy()
        amp[active] = (np.cos(theta)*initial+np.sin(theta)*tangent)[active]
        np.testing.assert_allclose(amp@amp,1.)
        coeff = np.zeros((1<<ng,1<<nm))
        coeff[labels % (1<<ng),labels>>ng] = amp
        material = amp**2
        sm = entr(np.sum(coeff**2,axis=0)).sum()
        # Physical copy constraint: the matter subset of the second rail
        # carries the same bitstrings. Its joint nonzero spectrum is this Gram.
        matter_joint = entr(np.clip(np.linalg.eigvalsh(coeff.T@coeff),0.,1.)).sum()
        mi_full = 2*entr(material).sum()
        mi_matter = 2*sm-matter_joint
        half_excess = (mi_full-mi_matter)/2
        return dict(theta=theta,mean_k=material@kg,mean_energy=amp@hamiltonian@amp,
                    matter=sm,full_mutual_information=mi_full,matter_mutual_information=mi_matter,
                    boundary=half_excess,functional=sm+half_excess)
    k = np.unique(kg)
    p = np.array([np.sum(initial[kg==i]**2) for i in k])
    dp = np.array([2*initial[kg==i]@tangent[kg==i] for i in k])
    predicted = -.5*dp@np.log(p)
    rows = [actual(t) for t in [-.004,-.002,-.001,0.,.001,.002,.004]]
    slopes = []
    for left,right in zip(rows[:3],reversed(rows[-3:])):
        slopes.append({key:(right[key]-left[key])/(2*right["theta"])
                       for key in ("functional","matter","boundary","mean_energy","mean_k")})
    np.testing.assert_allclose(slopes[-1]["functional"],predicted,atol=8e-6)
    np.testing.assert_allclose(dp@k,0.,atol=2e-14)
    np.testing.assert_allclose(actual(0.)["functional"],sector_model(ng,nm)["reference"]["functional"])
    # Build the full twelve-qubit state independently and trace the two
    # arbitrary-position matter registers by reshaping the state tensor.
    from scipy.linalg import svdvals
    def full_state_entropy(keep, amplitude):
        psi = np.zeros(1<<(2*total_sites))
        psi[labels + (labels<<total_sites)] = amplitude
        site_axes = tuple(2*total_sites-1-i for i in keep)
        remainder = tuple(i for i in range(2*total_sites) if i not in site_axes)
        matrix = psi.reshape((2,)*(2*total_sites)).transpose(site_axes+remainder)
        eig = svdvals(matrix.reshape(1<<len(keep),-1))**2
        return entr(np.minimum(eig,1.)).sum()
    theta = .004
    amplitude = initial.copy()
    amplitude[active] = (np.cos(theta)*initial+np.sin(theta)*tangent)[active]
    am = list(range(ng,total_sites))
    bm = [i+total_sites for i in am]
    s_a = full_state_entropy(range(total_sites),amplitude)
    s_m = full_state_entropy(am,amplitude)
    i_m = s_m+full_state_entropy(bm,amplitude)-full_state_entropy(am+bm,amplitude)
    residual = abs(actual(theta)["functional"] - (s_m+s_a-i_m/2))
    assert residual < 5e-13
    return dict(dimension=len(labels),ground_gap=np.linalg.eigvalsh(hamiltonian)[1],
                distribution=p.tolist(),distribution_slope=dp.tolist(),
                predicted_functional_slope=predicted,raw=rows,central_slopes=slopes,
                full_density_check_error=residual)


def main():
    with threadpool_limits(limits=1):
        result = dict(pulse=small_specimen(),
                      sizes=[sector_model(2*n,4*n) for n in [1,2,4,8,16,32,64,128]])
    (HERE/"results.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(result["pulse"]["predicted_functional_slope"],result["pulse"]["central_slopes"][-1])
    print(result["sizes"][-1])


if __name__ == "__main__":
    main()
