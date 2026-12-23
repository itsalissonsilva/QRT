"""Spin-trace test of a six-component stress preparation and the separate screen algebra."""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


ROOT = Path(__file__).resolve().parent
I3 = np.eye(3)
I4 = np.eye(4)
axes = [np.eye(3)[i] for i in range(3)]
axes += [(a+b)/np.sqrt(2) for i,a in enumerate(np.eye(3)) for b in np.eye(3)[i+1:]]


def gamma_matrices():
    pauli = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
    blank = np.zeros((2,2))
    return [np.diag([1,1,-1,-1])] + [np.block([[blank,s],[-s,blank]]) for s in pauli]


gamma = gamma_matrices()


def slash(v):
    return gamma[0]*v[0] - sum(g*x for g,x in zip(gamma[1:],v[1:]))


def transverse(axis):
    pivot = np.eye(3)[np.argmin(abs(axis))]
    first = np.cross(axis,pivot)
    first /= np.linalg.norm(first)
    return np.array([first,np.cross(axis,first)])


def tensor_components(T):
    return np.array([T[0,0],T[1,1],T[2,2],np.sqrt(2)*T[1,2],
                     np.sqrt(2)*T[0,2],np.sqrt(2)*T[0,1]])


def native_stress(axis, mass, energy, aperture, smooth_quadrupole=False):
    """Direct matrix elements. Unit scalar density amplitude fixes the input convention."""
    nodes,weights = leggauss(6)
    scalar_density = 0.
    stress = np.zeros((4,4))
    e1,e2 = transverse(axis)
    relative = np.sqrt(energy**2/4-mass**2)
    for xi,weight in zip(nodes,weights):
        cos_theta = xi*aperture
        amplitude = (9-15*cos_theta**2)/4 if smooth_quadrupole else 1.
        for phi in np.arange(8)*np.pi/4:
            n = cos_theta*axis + np.sqrt(1-cos_theta**2)*(np.cos(phi)*e1+np.sin(phi)*e2)
            p = np.r_[energy/2,relative*n]
            q = np.r_[energy/2,-relative*n]
            spin = (slash(p)+mass*I4)@(slash(q)-mass*I4)
            current = np.array([np.trace(spin@g).real for g in gamma])
            contribution = np.outer(p-q,current)
            w = amplitude*weight/16
            scalar_density += w*np.trace(spin).real
            stress += w*(contribution+contribution.T)/4
    return stress/scalar_density


def optical_algebra(spatial_strain, launch):
    """Independent kinematic formula once a homogeneous synchronous metric has been read."""
    E = transverse(launch)
    block = E@spatial_strain@E.T
    s = 1e-4
    plus = np.sqrt(np.linalg.det(np.eye(2)+s*block))
    minus = np.sqrt(np.linalg.det(np.eye(2)-s*block))
    return float((plus-minus)/(2*s)),block/2


def main():
    mass = 1.
    energy = 2.7
    ring = []
    regular = []
    for axis in axes:
        T = native_stress(axis,mass,energy,0.)
        T_regular = native_stress(axis,mass,energy,1.,True)
        Q = np.outer(axis,axis)
        assert np.max(abs(T[1:,1:]+mass*(I3-Q)/2)) < 3e-14
        assert np.max(abs(T_regular-T)) < 3e-14
        assert np.max(abs(T[0,:])) < 3e-14
        ring.append(T[1:,1:])
        regular.append(T_regular[1:,1:])

    widths=[]
    for width in [0.,.10,.25,.50,1.]:
        T = native_stress(axes[2],mass,energy,width)
        widths.append(dict(cosine_half_width=width,aligned_stress=float(T[3,3]),
                           transverse_stress=float(T[1,1])))
        assert abs(T[3,3]+mass*width**2/3) < 3e-14
    measured = np.stack([tensor_components(t) for t in regular])
    singular = np.linalg.svd(measured,compute_uv=False)
    assert singular[-1]>.2

    # This block validates a conditional linear algebra theorem, not native source-to-metric response.
    rows = []
    for amplitude in ([1.,-.4,.25,.7,-.5,.3],[0,0,0,1,-1,0]):
        amplitude = np.asarray(amplitude)
        h = sum(a*np.outer(u,u) for a,u in zip(amplitude,axes))
        T = sum(a*t for a,t in zip(amplitude,regular))
        assert np.max(abs(T+mass*(np.trace(h)*I3-h)/2))<3e-14
        max_error = 0.
        shear_peak = 0.
        for n in [*axes,*[v/np.linalg.norm(v) for v in np.array([[1.,2.,-.3],[-1.,.3,2.]])]]:
            d,distortion = optical_algebra(h,n)
            max_error = max(max_error,abs(-n@T@n/mass-d))
            shear_peak = max(shear_peak,np.linalg.norm(distortion-I3[:2,:2]*np.trace(distortion)/2))
        assert max_error<1e-8
        rows.append(dict(source_weights=amplitude.tolist(),max_determinant_difference=max_error,
                         max_tracefree_screen_norm=float(shear_peak)))
    archive = dict(fermion_mass=mass,invariant_pair_mass=energy,axes=[a.tolist() for a in axes],
                   signed_full_sphere_stresses=[t.tolist() for t in regular],
                   stress_singular_values=singular.tolist(),aperture_controls=widths,
                   conditional_rank_one_metric_examples=rows)
    (ROOT/"tensor_check.json").write_text(json.dumps(archive,indent=2)+"\n",encoding="utf-8")
    print("Stress singular values:", singular)
    print("Conditional screen determinant errors:", [x["max_determinant_difference"] for x in rows])


if __name__=="__main__":
    main()
