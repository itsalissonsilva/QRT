"""Finite check of native permutation and sign transport on a panel of balanced records.

Every output is a six-port response. No geometric instrument, stress or entropy
coefficient is defined in this algebraic check of the averaging theorem.
"""
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh,expm


def main():
    size = 6
    shift = np.roll(np.eye(size),1,axis=0)
    flip = np.diag([-1.]+[1.]*(size-1))
    eye = np.eye(size**2)
    cycle = np.kron(shift,shift)
    reversal = np.kron(flip,flip)
    seed = np.random.default_rng(457921)
    bare = seed.normal(size=(size,size))+2*np.eye(size)
    expected = np.trace(bare)*np.eye(size)/size
    result = []
    for flip_rate in (0.,.001,.01,.25,1.):
        generator = cycle+cycle.T-2*eye+flip_rate*(reversal-eye)
        eigenvalues,vec = np.linalg.eigh(-generator)
        null = abs(eigenvalues)<1.e-12
        projected = ((vec[:,null]@vec[:,null].T)@bare.ravel()).reshape(size,size)
        if flip_rate:
            np.testing.assert_allclose(projected,expected,atol=1e-12)
        assert np.sum(null)==(1 if flip_rate else size)
        gap = eigenvalues[~null].min()
        trajectory = []
        for t in (0.,1.,5.,15.):
            propagated = (expm(t*generator)@bare.ravel()).reshape(size,size)
            remaining = np.linalg.norm(propagated-projected)/np.linalg.norm(bare-projected)
            assert remaining<=np.exp(-gap*t)+2.e-14
            trajectory.append(dict(time=t,transient_fraction=remaining))
        result.append(dict(flip_rate=flip_rate,invariant_maps=int(np.sum(null)),
                           relaxation_gap=gap,projected_rank=int(np.linalg.matrix_rank(projected)),
                           release=trajectory))
    scaling = []
    for length in (8,16,32,64,128):
        shift_l = np.roll(np.eye(length),1,axis=0)
        laplacian = 2*np.eye(length)-shift_l-shift_l.T
        flip_rate = 1.
        diagonal_gap = 4*np.sin(np.pi/length)**2
        gap = diagonal_gap
        for offset in range(1,length//2+1):
            killed = laplacian.copy()
            killed[0,0] += 2*flip_rate
            killed[offset,offset] += 2*flip_rate
            gap = min(gap,eigvalsh(killed,subset_by_index=[0,0])[0])
        lower = min(diagonal_gap,1/max(length/flip_rate,2*length**2))
        assert lower-1.e-12<=gap<=diagonal_gap+1.e-12
        scaling.append(dict(panel_size=length,gap=gap,rescaled_gap=gap*length**2,
                            lower_bound=lower,upper_bound=diagonal_gap))
    assert abs(result[1]["relaxation_gap"]/.001-4/size)<.003
    output=dict(panel_dimension=size,clockwise_and_anticlockwise_rates=1.,
                interpretation="Permutation and sign-reversal transport of labeled differences.",
                results=result,finite_size=scaling)
    Path(__file__).with_name("transport.json").write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print([(x["invariant_maps"],x["relaxation_gap"],x["projected_rank"]) for x in result])


if __name__=="__main__":
    main()
