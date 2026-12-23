"""Fast independent geometry, covariance, output and normalizations audit."""
import json
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

from curved_ball import check_real_space
from stationary_ball import balls
from radial_check import stationary_geometry


HERE=Path(__file__).resolve().parent


def verify():
    radius,gap,B=2.5,2.,.24
    direct,radial=balls(B,radius,gap,1.,0.,257)
    exact=stationary_geometry(radius,gap,B)
    np.testing.assert_allclose([direct['volume'],direct['area']],[exact['volume'],exact['area']],rtol=1e-8)
    mu=np.linspace(-1,1,409)
    a=gap/2
    mask_error=0.
    for f,s in zip(radial,[direct['proper_radius']-a,direct['proper_radius']+a]):
        center=(np.cosh(B*s)-1)/B
        r=np.sinh(B*s)/B
        rr=center*mu+np.sqrt(r*r-center*center*(1-mu**2))
        mask_error=max(mask_error,np.max(abs(f(mu)-rr)))
    assert mask_error<1e-6
    read=lambda name:json.loads((HERE/name).read_text(encoding='utf-8'))
    stationary=read('stationary.json')
    data=np.array(stationary['replicate_means'])
    change=data-data[:,:1]
    for i,row in enumerate(stationary['rows']):
        np.testing.assert_allclose(row['paired_change'],change[:,i].mean(),atol=1e-14)
        np.testing.assert_allclose(row['paired_replicate_SE'],change[:,i].std(ddof=1)/np.sqrt(len(change)),atol=1e-14)
    plane_eta=read('plane.json')[-1]['material_quantum_density']
    s=stationary['rows']
    assert s[-1]['paired_change']+4*s[-1]['paired_replicate_SE']<plane_eta*(s[-1]['area']-s[0]['area'])
    tangent=read('refined.json')
    assert abs(tangent['actual_slope']['mean']/tangent['area_prediction']['mean']-tangent['actual_over_prediction'])<1e-12
    exact_masks=read('fixed_masks.json')
    assert np.ptp([r['MI_half'] for r in exact_masks['rows']])<1e-12
    np.testing.assert_allclose(exact_masks['flat_weighted_curvature_slope'],exact_masks['area_slope'],rtol=3e-6)
    tests=read('radial.json')['partial_waves']
    for row in tests[-2:]:
        assert abs(row['ratio']-row['continuum_ratio'])<.0011
    print('Independent BCC covariance error',check_real_space())
    print('Analytic hyperbolic ball surface error',mask_error)
    print('Checked registration errors, independent flat predictions, curvature integral and radial controls.')


if __name__=='__main__':
    with threadpool_limits(limits=1):
        verify()
