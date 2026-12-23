"""Independent small-system ground-state entropy check and bulk coefficient comparisons."""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits
from all_ports import contractions, product_rule
from angle_bulk import matrices, one_edge, fourier_symbols, weights_in_time, propagators


ROOT = Path(__file__).resolve().parent


def check_angular_likelihood():
    # A two-level transition of gap 2 with unit matrix element on two rotor ports.
    # Its connected imaginary-time correlation is exp(-2t).
    delta, level = .5, 2.
    q = .5*((delta+level)**-2+1/(delta*(delta+level)))
    k = np.arange(-3,4)
    dim = len(k)
    identity = np.eye(dim)
    flip = np.array([[0.,1.],[1.,0.]])
    rotor = np.diag(.5*np.ones(dim-1),1)+np.diag(.5*np.ones(dim-1),-1)
    h0 = (np.kron(np.diag((delta*(k[:,None]**2+k[None,:]**2)).ravel()),np.eye(2))
          +np.kron(np.eye(dim**2),np.diag([0.,level])))
    v = np.kron(np.kron(rotor,identity)+np.kron(identity,rotor),flip)
    angles = 2*np.pi*np.arange(48)/48
    transform = np.exp(1j*angles[:,None]*k)/np.sqrt(len(angles))
    result = []
    for coupling in (.08,.04,.02):
        _, vec = eigh(h0+coupling*v,subset_by_index=(0,0))
        psi = np.einsum("xi,yj,ijs->xys",transform,transform,vec.reshape(dim,dim,2))
        p = np.sum(abs(psi)**2,axis=-1)
        assert abs(p.sum()-1)<2e-13
        product = p.sum(axis=1)[:,None]*p.sum(axis=0)[None,:]
        half_mi = .5*np.sum(p*np.log(p/product))
        cos = np.cos(angles)
        cov = cos@(p-product)@cos
        result.append(dict(coupling=coupling, covariance_over_g2=float(cov/coupling**2),
                           half_angle_mi_over_g4=float(half_mi/coupling**4)))
    assert abs(result[-1]["covariance_over_g2"]/q-1)<.002
    assert abs(result[-1]["half_angle_mi_over_g4"]/q**2-1)<.004
    return dict(spectral_covariance_coefficient=q,expected_half_mi_coefficient=q*q, runs=result)


def read(name):
    return json.loads((ROOT/(name+".json")).read_text(encoding="utf8"))


def check_mixed_orientation():
    size, delta = 4,.5
    energy, coeff, twist = fourier_symbols(size,0.)
    shape = energy.shape
    nsite = np.prod(shape)
    q = np.stack(np.meshgrid(*[2*np.pi*(np.arange(n)+.5)/n for n in shape],
                             indexing="ij"),axis=-1).reshape(-1,3)
    d = np.einsum("aijk,abc->ijkbc",np.array(coeff),matrices()[1:])
    _, eig = np.linalg.eigh(d.reshape(-1,4,4))
    def vertex(v):
        primitive = [1,(v[1]-1)//2,(v[2]-1)//2]
        phase = np.exp(1j*q@primitive)[:,None,None]
        w = np.concatenate((eig,eig*phase),axis=1)
        return np.einsum("kxa,xy,lyb->klab",w[:,:,:2].conj(),one_edge(v),w[:,:,2:])
    direction = [1,-1,1]
    a, b = vertex([1,1,1]), vertex(direction)
    den = delta+energy.ravel()[:,None]+energy.ravel()[None,:]
    p = np.exp(1j*q@np.array([2,1,0]))
    spectral = (np.sum(a*b.conj(),axis=(-1,-2))*(p[:,None]*p.conj()[None,:])
                *(den**-2+1/(delta*den))).sum().real/(2*nsite**2)
    numerical = 0.
    rule=contractions(direction)
    for t,w in weights_in_time(14,delta):
        green=propagators(energy,coeff,twist,t,4)
        for i,g in enumerate(green):
            y = np.concatenate((-g[:,-1:,:],g),axis=1)
            green[i]=np.concatenate((-y[:,:,-1:],y),axis=2)
        numerical += w*product_rule(green,2,rule)[1,1,0]
    assert abs(spectral-numerical)<2e-13,(spectral,numerical)
    return dict(direct_occupied_empty_sum=float(spectral),fft_quadrature=float(numerical))


def main():
    with threadpool_limits(1):
        benchmark = check_angular_likelihood()
        mixed = check_mixed_orientation()
    data = {name:read(name) for name in ("massless64","time64","massless128",
                                         "massless192","massive80")}
    measure = lambda r: {x["gap"]:x["half_angle_mi_per_area_g4"] for x in r["slabs"]}
    def changes(l,r):
        a,b=measure(data[l]),measure(data[r])
        return {k:float(a[k]/b[k]-1.) for k in sorted(a.keys()&b.keys())}
    rates = measure(data["massless192"])
    powers = [{"first_width":a,"second_width":b,
               "observed_exponent":float(-np.log(rates[b]/rates[a])/np.log(b/a))}
              for a,b in zip(rates,list(rates)[1:])]
    all_results={side:read("all"+str(side)) for side in (96,128,160)}
    angle_table = lambda r: {row["gap"]:row for row in r["slabs"]}
    single = measure(data["massless128"])
    all128 = angle_table(all_results[128])
    matched = [abs(row["orientation_pair_values"][0]/single[u]-1)
               for u,row in all128.items() if u in single]
    assert max(matched)<2e-12
    all160 = angle_table(all_results[160])
    agreement = {u:row["all_angle_half_mi_per_area_g4"]/all160[u]["all_angle_half_mi_per_area_g4"]-1
                 for u,row in all128.items() if u in all160}
    wide_ratios = {row["gap"]:row["half_angle_mi_per_area_per_interface_g4"]/
                  all160[row["gap"]]["all_angle_half_mi_per_area_g4"]
                  for row in all_results[160]["periodic_two_collar_slabs"]}
    summary = dict(small_ground_state_entropy_check=benchmark, mixed_orientation_check=mixed,
                   local_log_slopes=powers, all_ports_matched_orientation_error=max(matched),
                   all_ports_period128_vs160=agreement,broad_over_equal_width_at_160=wide_ratios,
                   quadrature_order8_vs14=changes("massless64","time64"),
                   period64_vs128=changes("massless64","massless128"),
                   period128_vs192=changes("massless128","massless192"),
                   massive_over_massless_minus_one=changes("massive80","massless128"))
    (ROOT/"checks.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))


if __name__=="__main__":
    main()
