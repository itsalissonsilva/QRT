"""Exact finite protected-spin model and geometric negative controls for WP12.

Run from any directory: python spin_geometry.py. Units hbar=1; area/action
conversion kappa=1 is a choice of units, never a derived Newton constant.
Only numpy/scipy are required. All assertions test substantive identities.
"""
from pathlib import Path
import json
import itertools
import numpy as np
from scipy.linalg import expm, null_space

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def comm(a, b):
    return a @ b - b @ a


def kron_all(items):
    ans = np.array([1.0])
    for item in items:
        ans = np.kron(ans, item)
    return ans


def spin_half_model():
    pauli = [np.array([[0, 1], [1, 0]], complex),
             np.array([[0, -1j], [1j, 0]], complex),
             np.diag([1., -1.]).astype(complex)]
    spins = [[kron_all([pauli[a] / 2 if k == i else np.eye(2)
                       for k in range(4)]) for a in range(3)] for i in range(4)]
    total = [sum(spins[i][a] for i in range(4)) for a in range(3)]
    up, down = np.eye(2)
    singlet = (np.kron(up, down) - np.kron(down, up)) / np.sqrt(2)
    tplus, tminus = np.kron(up, up), np.kron(down, down)
    tzero = (np.kron(up, down) + np.kron(down, up)) / np.sqrt(2)
    basis = np.column_stack([np.kron(singlet, singlet),
        (np.kron(tplus, tminus) - np.kron(tzero, tzero)
         + np.kron(tminus, tplus)) / np.sqrt(3)])
    full_q = {(i, j): sum(spins[i][a] @ spins[j][a] for a in range(3))
              for i in range(4) for j in range(i+1, 4)}
    q = {ij: basis.conj().T @ mat @ basis for ij, mat in full_q.items()}
    triple = np.zeros((16, 16), complex)
    for perm in itertools.permutations(range(3)):
        inv = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
        triple += (-1)**inv * spins[0][perm[0]] @ spins[1][perm[1]] @ spins[2][perm[2]]
    tq = basis.conj().T @ triple @ basis
    return pauli, spins, total, basis, full_q, q, triple, tq


def equal_area_normals(d, phi, area=1.):
    """Four closing face normals, |E_i|=area; 0<d<2, sin(phi)!=0."""
    a, z = np.sqrt(1-d*d/4), d/2
    return area*np.array([[a, 0, z], [-a, 0, z],
                          [a*np.cos(phi), a*np.sin(phi), -z],
                          [-a*np.cos(phi), -a*np.sin(phi), -z]])


def tetra_from_area_normals(normals):
    """Reconstruct intrinsic tetrahedral data; translation/orientation immaterial."""
    triple = float(np.dot(normals[0], np.cross(normals[1], normals[2])))
    volume = np.sqrt(2*abs(triple)/9)
    if volume < 1e-12:
        raise ValueError("Degenerate normals have no nondegenerate tetrahedron")
    lengths = {f"{i+1}{j+1}": float(2*np.linalg.norm(np.cross(normals[i], normals[j]))/(3*volume))
               for i in range(4) for j in range(i+1, 4)}
    a = 2*np.cross(normals[1], normals[2])/(3*volume)
    b = 2*np.cross(normals[2], normals[0])/(3*volume)
    c = 2*np.cross(normals[0], normals[1])/(3*volume)
    vertices = np.vstack([np.zeros(3), a, b, c])
    # Face 1 is (0,b,c), face 2 (0,c,a), face 3 (0,a,b), face 4 (a,b,c).
    faces = [(0,2,3),(0,3,1),(0,1,2),(1,2,3)]
    areas = [np.linalg.norm(np.cross(vertices[j]-vertices[i],vertices[k]-vertices[i]))/2
             for i,j,k in faces]
    reconstructed_volume = abs(np.linalg.det(np.column_stack([a,b,c])))/6
    assert np.max(np.abs(np.asarray(areas)-np.linalg.norm(normals,axis=1))) < 1e-10
    assert abs(reconstructed_volume-volume) < 1e-10
    return {"oriented_triple": triple, "volume": float(volume),
            "face_areas": list(map(float,areas)), "edge_by_face_pair": lengths,
            "vertices": vertices.tolist()}


def serial_complex(mat):
    return {"real": np.real(mat).tolist(), "imag": np.imag(mat).tolist()}


def run():
    pauli, spins, total, basis, fq, q, triple, tq = spin_half_model()
    invariant_error = max(np.linalg.norm(j@basis) for j in total)
    commutator_error = np.linalg.norm(comm(fq[0,1],fq[0,2])-1j*triple)
    lindblad = np.zeros((256,256),complex)
    for j in total:
        ad = np.kron(np.eye(16), j)-np.kron(j.T, np.eye(16))
        lindblad -= ad@ad/2
    protected_dim = int(np.sum(np.abs(np.linalg.eigvalsh(lindblad))<1e-9))
    physical_algebra_dim = int(np.linalg.matrix_rank(np.column_stack(
        [o.reshape(-1) for o in [np.eye(2),q[0,1],q[0,2],tq]])))
    vals, vecs = np.linalg.eigh(tq)
    volume = vecs@np.diag(np.sqrt(2*np.abs(vals)/9))@vecs.conj().T
    assert invariant_error < 1e-12 and commutator_error < 1e-12
    assert protected_dim == 14 and physical_algebra_dim == 4
    assert np.linalg.norm(volume-np.eye(2)*np.sqrt(np.sqrt(3)/18)) < 1e-12
    # Hamiltonian coefficient is an input; it is independently chosen exchange dynamics.
    h = q[0,1]+0.7*q[0,2]
    psi0 = np.array([np.sqrt(.65), np.exp(.7j)*np.sqrt(.35)])
    rows = []
    for t in np.linspace(0,12,121):
        psi = expm(-1j*t*h)@psi0
        rows.append([t, np.vdot(psi,q[0,1]@psi).real,
                     np.vdot(psi,q[0,2]@psi).real,
                     np.vdot(psi,tq@psi).real,
                     np.vdot(psi,h@psi).real,
                     np.vdot(psi,volume@psi).real])
    rows=np.asarray(rows)
    assert np.ptp(rows[:,1]) > .1 and np.ptp(rows[:,4]) < 1e-12
    # Bracket closure of a subsystem Bloch vector does not imply autonomous dynamics.
    obs = [np.kron(p,np.eye(2)) for p in pauli]
    hcouple = np.kron(pauli[2],pauli[2])
    plus_y=np.array([1,1j])/np.sqrt(2)
    states=[np.kron(plus_y,np.eye(2)[i]) for i in range(2)]
    collective=[[float(np.vdot(s,o@s).real) for o in obs] for s in states]
    derivatives=[[float(np.vdot(s,comm(o,hcouple)@s).imag) for o in obs] for s in states]
    assert np.max(np.abs(np.array(collective[0])-collective[1]))<1e-12
    assert abs(derivatives[0][0]-derivatives[1][0])>3.9
    # Shape coordinates q12,q13 alone lose the sign of triple: same q, different bracket.
    p, ph = .37, .8
    mirror_states=[np.array([np.sqrt(1-p),np.exp(s*1j*ph)*np.sqrt(p)]) for s in [1,-1]]
    mirror=[{"q12": float(np.vdot(s,q[0,1]@s).real),
             "q13": float(np.vdot(s,q[0,2]@s).real),
             "bracket_q12_q13":float(np.vdot(s,tq@s).real)} for s in mirror_states]
    assert abs(mirror[0]["q13"]-mirror[1]["q13"])<1e-12
    assert abs(mirror[0]["bracket_q12_q13"]-mirror[1]["bracket_q12_q13"])>.1
    # Exact Q12-only evolution provides a transparent canonical shape rotation.
    # Protection alone neither chooses a graph nor a spatial interpretation.
    # Area matched, shape mismatched pair: every face area, including overlap, is 1.
    geometries=[tetra_from_area_normals(equal_area_normals(d,ph))
                for d,ph in [(1.1,.8),(1.7,.3)]]
    shared_edges=[[g["edge_by_face_pair"][f"{i}4"] for i in [1,2,3]] for g in geometries]
    mismatch=np.linalg.norm(np.sort(shared_edges[0])-np.sort(shared_edges[1]))
    assert mismatch>.1
    mirrored=tetra_from_area_normals(equal_area_normals(1.1,-.8))
    matched_edges=[mirrored["edge_by_face_pair"][f"{i}4"] for i in [1,2,3]]
    matched_error=float(np.linalg.norm(np.array(matched_edges)-shared_edges[0]))
    assert matched_error<1e-12
    assert abs(mirrored["oriented_triple"]+geometries[0]["oriented_triple"])<1e-12
    out={"units":{"hbar":1,"kappa_area_per_action":1},
         "singlet_dimension":2,"protected_algebra_dimension":protected_dim,
         "physical_algebra_dimension":physical_algebra_dim,
         "invariance_error":float(invariant_error),"full_commutator_error":float(commutator_error),
         "Q12":serial_complex(q[0,1]),"Q13":serial_complex(q[0,2]),"T123":serial_complex(tq),
         "volume_eigenvalues":np.linalg.eigvalsh(volume).tolist(),
         "bloch_poisson_rank_nonzero":2,"bloch_poisson_rank_origin":0,
         "shape_dynamics":{"Q12_range":float(np.ptp(rows[:,1])),"Q13_range":float(np.ptp(rows[:,2])),
                           "energy_drift":float(np.ptp(rows[:,4])),"volume_range":float(np.ptp(rows[:,5]))},
         "nonprojectable_pair_observables":mirror,
         "closed_bracket_nonautonomous_dynamics":{"same_collective_values":collective,"different_derivatives":derivatives},
         "area_matching_negative_control":{"tetrahedra":geometries,"shared_face_edges":shared_edges,
                                            "unordered_edge_mismatch_norm":float(mismatch)},
         "shape_matching_positive_control":{"mirrored_tetrahedron":mirrored,
                                            "shared_face_edges":matched_edges,
                                            "edge_match_error":matched_error},
         "canonical_gravity":{"supplied_internal_constraints":3,"independent_extrinsic_pairs":0,
                              "hypersurface_deformation_algebra_derived":False}}
    DATA.mkdir(parents=True,exist_ok=True)
    (DATA/"spin_exact.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
    np.savetxt(DATA/"spin_shape_dynamics.csv",rows,delimiter=",",
               header="t,Q12,Q13,T123,energy,positive_volume",comments="")
    print(json.dumps({k:out[k] for k in ["singlet_dimension","protected_algebra_dimension","full_commutator_error","shape_dynamics"]},indent=2))
    return out


if __name__ == "__main__":
    run()
