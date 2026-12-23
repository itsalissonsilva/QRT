"""Compare native forward beam modes with local field apertures in the flat BCC sea."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, qr
from scipy.sparse.linalg import expm_multiply
from scipy.special import xlogy
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "../modular-theory/curved-modular-ball" / "code"))
from vacuum import restrict, restricted_hamiltonian


def hopping(x, length, contrast):
    # Signed midpoint modulation of the existing four native arms.
    return 1 + contrast*(1 - np.cos(2*np.pi*np.asarray(x)/length))


def spectrum_entropy(values):
    values = np.clip(values, 0, 1)
    return float(-np.sum(xlogy(values, values) + xlogy(1-values, 1-values)))


def spin_indices(index, sites):
    return (4*np.array([index[p] for p in sites])[:, None] + np.arange(4)).ravel()


def planar(length, nx=2, ny=2):
    """The finite detector lives in the z = 0 transverse plane; rays travel along z."""
    xs = [2*(i-nx//2) for i in range(nx)]
    ys = [2*(i-ny//2) for i in range(ny)]
    base = [(x,y,0) for x in xs for y in ys]
    east = [(max(xs)+2,y,0) for y in ys]
    north = [(x,max(ys)+2,0) for x in xs]
    immediate = sorted({(x+dx,y+dy,dz) for x,y,_ in base
                        for dx in (-1,1) for dy in (-1,1) for dz in (-1,1)})
    options = {"east":east, "north":north, "east_and_north":east+north,
               "touching_nearest_neighbors":immediate}
    locations = list(dict.fromkeys(base + east + north + immediate))
    cov, h, diag = restrict(locations, length, length, 0,
                            hopping=hopping, return_info=True)
    index = dict(zip(locations, range(len(locations))))
    m = spin_indices(index, base)
    cm = cov[np.ix_(m,m)]
    nu, modes = eigh(cm)
    ent_m = spectrum_entropy(nu)
    weights = nu*(1 - nu)
    assert min(weights) > 1e-8
    result = {}
    for name, sites in options.items():
        d = spin_indices(index, sites)
        x = cov[np.ix_(d,m)]
        partner = (x @ modes)/np.sqrt(weights)
        captures = np.linalg.eigvalsh(partner.conj().T @ partner)
        mi = np.r_[m,d]
        sd = spectrum_entropy(np.linalg.eigvalsh(cov[np.ix_(d,d)]))
        smd = spectrum_entropy(np.linalg.eigvalsh(cov[np.ix_(mi,mi)]))
        conditional = smd - ent_m
        assert -sd-1e-11 <= conditional <= sd+1e-11
        assert captures[0] >= -1e-12 and captures[-1] <= 1+1e-12
        result[name] = dict(added_stations=len(d)//4,
                            completion_change=-conditional,
                            added_entropy=sd, mutual_information=sd-conditional,
                            partner_fraction=float(np.linalg.norm(x)**2/sum(weights)),
                            weakest_capture=float(captures.min()),
                            strongest_capture=float(captures.max()))
    d = spin_indices(index, immediate)
    x = cov[np.ix_(d,m)]
    neighbor_cov = cov[np.ix_(d,d)]
    coherent = {}
    forward = np.repeat([z>0 for _,_,z in immediate],4)
    backward = np.repeat([z<0 for _,_,z in immediate],4)
    native_transfer = h[np.ix_(d,m)]
    for label, transfer in (("one_native_hopping_step",native_transfer),
                            ("forward_native_hopping",forward[:,None]*native_transfer),
                            ("backward_native_hopping",backward[:,None]*native_transfer),
                            ("restricted_spectral_sign",x)):
        basis, sv, _ = np.linalg.svd(transfer,full_matrices=False)
        assert sv.min() > 1e-8
        cross = basis.conj().T @ x
        cd = basis.conj().T @ neighbor_cov @ basis
        joint = np.block([[cm,cross.conj().T],[cross,cd]])
        sj = spectrum_entropy(np.linalg.eigvalsh(joint))
        sd = spectrum_entropy(np.linalg.eigvalsh(cd))
        partner = (cross @ modes)/np.sqrt(weights)
        captures = np.linalg.eigvalsh(partner.conj().T @ partner)
        coherent[label] = dict(added_modes=basis.shape[1], added_entropy=sd,
                                completion_change=ent_m-sj, mutual_information=ent_m+sd-sj,
                                partner_fraction=float(np.linalg.norm(cross)**2/sum(weights)),
                                weakest_capture=float(captures.min()),
                                strongest_capture=float(captures.max()))
    seams = {}
    for axis,width in enumerate((nx,ny)):
        if width % 2:
            continue
        coordinate = np.repeat([s[axis] for s in base],4)
        first = coordinate <= np.median(coordinate)
        for name,transfer in (("bilateral",native_transfer),("forward",forward[:,None]*native_transfer)):
            qa,_ = qr(transfer[:,first],mode="economic")
            qb,_ = qr(transfer[:,~first],mode="economic")
            overlaps = np.linalg.svd(qa.conj().T@qb,compute_uv=False)
            seams[f"{name}_{axis}"] = dict(maximum_car_overlap=float(overlaps.max()),
                                           mean_squared_car_overlap=float(np.mean(overlaps**2)))
    return dict(length=length, shape=[nx,ny], all_stations=diag["volume_sites"], physical_axial_gap=diag["one_particle_gap"],
                single_cross_section_area=4*len(base), retained_sites=len(base),
                covariance_eigenvalue_range=[float(nu.min()),float(nu.max())],
                m_entropy=ent_m, apertures=result, coherent_neighbor_modes=coherent,joined_mode_overlaps=seams)


def packets(length=8):
    """All three momenta are present. The base spinor is projected on the actual empty band."""
    layers = range(-length//2, length//2)
    points = [(x,y,z) for x in layers for y in layers for z in layers if x%2==y%2==z%2]
    xyz = np.array(points)
    flat = restricted_hamiltonian(points, length, length, 0, hopping=hopping)
    energies, vecs = eigh(flat)
    occ = vecs[:,energies<0]
    empty = vecs[:,energies>0]
    seeds = []
    for cx,cy in ((-1,0),(1,0),(0,-1),(0,1)):
        dx = (xyz[:,0]-cx)**2+(xyz[:,1]-cy)**2
        env = np.exp(-dx/3 - xyz[:,2]**2/6 + 2j*np.pi*xyz[:,2]/length)
        spin = np.array([1,0,1,0])/np.sqrt(2)
        seeds.append(np.einsum("s,a->sa",env,spin).ravel())
    q = empty @ (empty.conj().T @ np.stack(seeds,axis=1))
    q, _ = qr(q, mode="economic")
    orth_err = np.linalg.norm(q.conj().T@q-np.eye(q.shape[1]))
    assert orth_err < 1e-12
    result = []
    # Physical states are initialized in the flat sea. A native signed gain lens
    # subsequently drives all fields and probes with the same Hermitian generator.
    for contrast in (0.,.12,-.12):
        h = restricted_hamiltonian(points, length, length, contrast, hopping=hopping)
        together = expm_multiply(-.6j*h, np.column_stack((q,occ)), traceA=0)
        propagated_q, propagated_occ = together[:,:4], together[:,4:]
        co = propagated_occ.conj().T @ propagated_q
        p_occupied = float(np.linalg.norm(co)**2)
        moving = spectrum_entropy(np.linalg.eigvalsh(co.conj().T@co))
        assert p_occupied < 1e-24
        result.append(dict(contrast=contrast,time=.6,propagated_beam_occupancy=p_occupied,
                           propagated_beam_entropy=moving,
                           propagated_frame_norm_error=float(np.linalg.norm(
                               propagated_q.conj().T@propagated_q-np.eye(4)))))
    return dict(length=length,stations=len(points),one_particle_modes=len(flat),launch_modes=4,
                launch_gram_error=float(orth_err), runs=result)


if __name__ == "__main__":
    with threadpool_limits(1):
        data = dict(planar=[planar(n) for n in (8,12,16,24)],positive_band=packets())
        geometry = [planar(24,nx,ny) for nx,ny in ((1,2),(4,2),(4,4))]
        data["joined_patches"] = sorted([*geometry,data["planar"][-1]],key=lambda r:r["retained_sites"])
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(data, indent=2)+"\n",encoding="utf-8")
    print(data["planar"][-1])
    print(data["positive_band"])

