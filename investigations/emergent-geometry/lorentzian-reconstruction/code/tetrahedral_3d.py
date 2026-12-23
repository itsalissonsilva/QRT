"""Independent directional, local resource and fluctuation tests for the archived tetrahedral hoppings."""
from pathlib import Path
import hashlib
import json

import numpy as np
from scipy.linalg import eigvalsh

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT.parent / "../microscopic-models/relational-qca/code/verify_bottom_up_qrt.py"
E = np.array([(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)], float)
RW = 0.5
pauli = np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
ALPHA = np.array([np.kron(pauli[0], s) for s in pauli])
BETA = np.kron(pauli[2], np.eye(2))
I4 = np.eye(4)
ROT = np.array([[0,1,0], [0,0,-1], [-1,0,0]])


def bands(k, j):
    phases = E @ k
    d = -((j*np.sin(phases)) @ E)
    mass = RW*np.sum(2*j*np.sin(phases/2)**2)
    return eigvalsh(np.einsum("i,ijk->jk", d, ALPHA) + mass*BETA)


def group_velocity(k, j):
    step = np.linalg.norm(k)*1e-5
    return np.array([(bands(k+step*v, j)[-1]-bands(k-step*v, j)[-1])/(2*step) for v in np.eye(3)])


def coherent_hop(j, size, ticks):
    """Unswitched single-particle propagator. Fourier-average the complete four-spinor Bloch evolution."""
    q = 2*np.pi*np.fft.fftfreq(size)
    k = np.array(np.meshgrid(q,q,q,indexing="ij")).reshape(3,-1).T
    phase = k @ E.T
    d = -(np.sin(phase)*j) @ E
    mass = (2*np.sin(phase/2)**2) @ (RW*j)
    energy = np.sqrt((d*d).sum(axis=1)+mass**2)
    factor = -1j*ticks*np.sinc(ticks*energy/np.pi)
    coefficients = np.column_stack([np.cos(ticks*energy), factor[:,None]*d, factor*mass])
    basis = np.array([I4,*ALPHA,BETA])
    blocks = np.einsum("ai,ijk->ajk", np.exp(1j*phase).T@coefficients/len(k), basis)
    singular = np.linalg.svd(blocks, compute_uv=False)
    # Two independently selectable input spinors form the logical qubit.
    # Local receiver filtering equalizes its two singular transmissions if required.
    herald_probability = singular[:,1]**2
    return herald_probability, (singular**2).mean(axis=1)


def covariance(j):
    vectors = j[:,None]*E
    residuals = vectors-vectors.mean(axis=0)
    return 4*residuals.T @ residuals


def test_shear():
    shear = np.array([1., -1., .5, -.5])
    delta = 1e-5
    data = []
    for signed in (delta, -delta):
        j = 1+signed*shear
        triad = E.T @ np.diag(j) @ E
        times = np.linalg.norm(np.linalg.solve(triad,E.T),axis=0)
        # The fully native, fixed-duration heralded service has its own link price.
        probability, _ = coherent_hop(j, 24, .25)
        data.append((np.log(times), -np.log(j), -np.log(probability)))
    slopes = (np.array(data[0])-np.array(data[1]))/(2*delta)
    np.testing.assert_allclose(slopes[0], -(2/3)*shear, atol=1e-9)
    np.testing.assert_allclose(slopes[1], -shear, atol=1e-9)
    return {"shear":shear.tolist(),"matter_link_time_log_slopes":slopes[0].tolist(),
            "assumed_inverse_hopping_or_controlled_swap_log_slopes":slopes[1].tolist(),
            "native_Bell_attempt_price_log_slopes":slopes[2].tolist()}


def directional():
    j = np.ones(4)
    p, _ = coherent_hop(j, 24, .25)
    p2, _ = coherent_hop(j, 32, .25)
    np.testing.assert_allclose(p, p2, atol=1e-14)
    np.testing.assert_allclose(p, p[0], atol=1e-14)
    # One body-diagonal hop fixes the conversion of expected attempts to travel times.
    unit = np.sqrt(3)/4*p[0]
    dirs = [(2,2,2), (2,0,0), (0,2,0), (0,0,2), (2,2,0), (4,2,0), (2,4,6)]
    # Unweighted breadth-first distances on the actual tetrahedral graph.
    neighbours = np.concatenate((E, -E)).astype(int)
    lengths = {(0,0,0):0}
    frontier = set(lengths)
    for depth in range(1,7):
        new = {tuple(np.asarray(site)+dv) for site in frontier for dv in neighbours}-lengths.keys()
        lengths.update({x:depth for x in new})
        frontier = new
    rows = []
    for point in dirs:
        x = np.array(point, dtype=float)
        n = x/np.linalg.norm(x)
        k = 1e-3*n
        speed = group_velocity(k,j)
        crossings = lengths[point]
        assert crossings == max(map(abs,point))
        rows.append({"direction":point,"shortest_hops":crossings, "matter_group_speed":float(np.linalg.norm(speed)),
                     "phase_speed":float(bands(k,j)[-1]/np.linalg.norm(k)),
                     "route_vs_infrared_time_ratio":float(unit*(crossings/p[0])/(np.linalg.norm(x)/4)),
                     "expected_elementary_attempts":float(crossings/p[0])})
    return {"native_herald_probability":p.tolist(),"pulse_time":.25,"calibration":float(unit),
            "band_norm_k":1e-3,"measurements":rows}


def positive_control():
    samples=[]
    for j in [np.ones(4), np.array([1.17,.81,1.09,.94]), np.array([.66,1.42,.85,1.36])]:
        triad = E.T @ np.diag(j) @ E
        target = triad.T@triad
        exact = covariance(j)
        z = E.T @ j
        uncentered = 4*E.T @ np.diag(j**2) @ E
        np.testing.assert_allclose(target, exact, atol=1e-12)
        np.testing.assert_allclose(uncentered-target, np.outer(z,z), atol=1e-12)
        errors=[]
        metric=None
        for t in (.02, .01, .005, .0025):
            _, spin_average = coherent_hop(j,24,t)
            inferred = np.sqrt(4*spin_average/((3+RW**2)*t**2))
            metric = covariance(inferred)
            errors.append({"pulse_t":t,"relative_matrix_error":float(np.linalg.norm(metric-target)/np.linalg.norm(target)),
                           "max_absolute_link_amplitude_error":float(np.max(abs(inferred-j)))})
        dirs=np.array([(1.,0,0), (0,1.,0), (0,0,1.), (1.,2.,3.), (-3.,1.,2.), (1.,-3.,2.)])
        dirs=dirs/np.linalg.norm(dirs,axis=1)[:,None]
        rows=[]
        for n in dirs:
            s1=bands(1e-3*n,j)[-1]/1e-3
            s2=np.sqrt(n@metric@n)
            vg=group_velocity(1e-3*n,j)
            predicted_group=metric@n/s2
            rows.append({"direction":n.tolist(),"band_phase":float(s1),"pulse_phase":float(s2),
                         "group_vector_relative_error":float(np.linalg.norm(vg-predicted_group)/np.linalg.norm(vg))})
        # ROT permutes the four oriented physical arms and is orthogonal and proper.
        np.testing.assert_allclose(np.linalg.det(ROT),1)
        perm=[np.flatnonzero(np.all(E==v,axis=1))[0] for v in E@ROT.T]
        jr=np.empty(4); jr[perm]=j
        np.testing.assert_allclose(covariance(jr), ROT@exact@ROT.T, atol=1e-12)
        samples.append({"hoppings":j.tolist(),"centered_metric":exact.tolist(),
                        "uncentered_relative_error":float(np.linalg.norm(uncentered-target)/np.linalg.norm(target)),
                        "tomography":errors,"directional_holdouts":rows})
    return samples


def structural_controls():
    # The translations and the Clifford couplings serve distinct physical roles.
    # Their coordinate matrices happen to have equal entries in the archived basis.
    j = np.array([1.17,.81,1.09,.94])
    spin_matrices = np.einsum("ai,ijk->ajk", E, ALPHA)
    gram = np.einsum("aij,bji->ab", spin_matrices, spin_matrices).real/4
    np.testing.assert_allclose(gram, 4*np.eye(4)-np.ones((4,4)), atol=1e-15)
    # Change the lab translation coordinates without rotating the physical spinors.
    basis_change = np.array([[1.,1,0],[0,1.,1],[0,0,1.]])
    changed_translation = E @ basis_change.T
    marked = j[:,None]*changed_translation
    centered = marked-marked.mean(axis=0)
    true_dual = marked.T @ gram @ marked
    np.testing.assert_allclose(4*centered.T@centered, true_dual, atol=1e-13)
    # Modify a single internal hopping spin orientation, preserving all four spin-averaged
    # leading local transfer probabilities while breaking the Clifford Gram criterion.
    angle = np.pi/6
    rotation = np.array([[np.cos(angle),-np.sin(angle),0],[np.sin(angle),np.cos(angle),0],[0,0,1]])
    changed_spin = E.copy()
    changed_spin[0] = rotation @ E[0]
    np.testing.assert_allclose(np.linalg.norm(changed_spin,axis=1),np.linalg.norm(E,axis=1))
    new_velocity = changed_spin.T @ np.diag(j) @ E
    changed_dual = new_velocity.T @ new_velocity
    mismatch = np.linalg.norm(covariance(j)-changed_dual)/np.linalg.norm(changed_dual)
    assert mismatch > .03
    return {"clifford_trace_gram":gram.tolist(), "nonorthogonal_lab_basis":basis_change.tolist(),
            "changed_basis_residual":float(np.linalg.norm(4*centered.T@centered-true_dual)),
            "single_spin_rotation_degrees":30,
            "relative_error_with_mismatched_spinors":float(mismatch)}


def main():
    output={"source_sha256":hashlib.sha256(OLD.read_bytes()).hexdigest(), "r_W":RW,
            "group_and_routing":directional(), "shear":test_shear(), "positive_moment_test":positive_control(),
            "frame_controls":structural_controls()}
    dest=ROOT/"results/tetrahedral_3d.json"
    dest.parent.mkdir(exist_ok=True, parents=True)
    dest.write_text(json.dumps(output,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(output["group_and_routing"]["native_herald_probability"],output["shear"])
    for x in output["positive_moment_test"]:
        print(x["hoppings"],x["uncentered_relative_error"],x["tomography"][-1],max(v["group_vector_relative_error"] for v in x["directional_holdouts"]))


if __name__=="__main__":
    main()
