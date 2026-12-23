"""Directional hopping response of the occupied cubic pi-flux band, per material site."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from threadpoolctl import threadpool_limits


def kernels(length):
    # Antiperiodic boundaries. All retained integrands are even under
    # independent sign changes of the transverse cosines and a common
    # longitudinal change of sign in the two Bloch vectors.
    p = 2*np.pi*(np.arange(length//2)+.5)/length
    transverse = 2*np.cos(p[:length//4])
    px2 = transverse[None, :, None]**2
    py2 = transverse[None, None, :]**2
    transverse2 = px2+py2
    quadrupole = px2-py2
    z = 2*np.cos(p)[:, None, None]
    energy = np.sqrt(transverse2+z*z)
    shear, scalar = [], []
    for k in 2*np.pi*np.arange(length//2+1)/length:
        zp = 2*np.cos(p+k)[:, None, None]
        shifted = np.sqrt(transverse2+zp*zp)
        dot = (transverse2+z*zp)/(energy*shifted)
        # Re tr(P_- D P'_+ D), D=h_x-h_y.
        dd = .5*(1+dot)*transverse2-quadrupole**2/(energy*shifted)
        # E=(h+h')/2, so its interband matrix element is
        # (shifted-energy)/2 times that of the density.
        ed = .25*(shifted-energy)*quadrupole*(1/shifted-1/energy)
        shear.append(float(np.mean(dd/(energy+shifted))))
        scalar.append(float(np.mean(ed/(energy+shifted))))
    # At zero source each signed nearest-neighbor coherence b is positive.
    # The occupied energy per site is -<energy>/2 and equals -6 b.
    return np.array(shear), np.array(scalar), float(energy.mean()/12)


def bump(position, center, radius):
    scaled = (position-center)/radius
    inside = abs(scaled)<1
    values = np.zeros_like(scaled)
    values[inside] = np.exp(-scaled[inside]**2/(1-scaled[inside]**2))
    return values


def read_slabs(response, radius):
    length = 2*(len(response)-1)
    z = np.arange(length)
    source = bump(z, length/4, radius)
    receiver = bump(z, length/4+3*radius, radius)
    receiver /= receiver.sum()
    def read(kernel):
        return float(receiver @ np.fft.irfft(kernel*np.fft.rfft(source), n=length))
    khat2 = 4*np.sin(np.pi*np.arange(length//2+1)/length)**2
    return dict(radius=radius, separation=3*radius, shear_response=read(response),
                rescaled_shear=radius**4*read(response),
                largest_local_control=max(abs(read(khat2**n)) for n in (0,1,2)))


def dense_check():
    """Differentiate the actual real-space ground-state projector on an 8^3 torus."""
    length = 8
    sites = np.arange(length**3).reshape((length,)*3)
    x, y, z = np.indices(sites.shape)
    def hop(axis, signs):
        src = sites.ravel()
        target = np.roll(sites, -1, axis=axis).ravel()
        twists = np.where((x,y,z)[axis] == length-1, -1., 1.)
        h = np.zeros((src.size, src.size))
        h[src, target] = -(signs*twists).ravel()
        return h+h.T
    hx, hy, hz = hop(0, 1.), hop(1, (-1.)**x), hop(2, (-1.)**(x+y))
    h = hx+hy+hz
    source = np.cos(2*np.pi*z.ravel()/length)
    drive = source[:,None]*(hx-hy)
    assert np.allclose(drive, drive.T)
    direct, entropies = [], []
    step = 2.e-5
    for strength in (-step, step):
        e, u = eigh(h+strength*drive)
        occ = u[:, e<0]
        covariance = occ@occ.T
        direct.append(np.sum(drive*covariance)/np.dot(source,source))
        pair_readings = []
        for axial in ((1,0,0),(0,1,0)):
            ids = [0, sites[axial]]
            p = np.linalg.eigvalsh(covariance[np.ix_(ids, ids)])
            pair_readings.append(-np.sum(p*np.log(p)+(1-p)*np.log1p(-p)))
        entropies.append(pair_readings[0]-pair_readings[1])
    dd, _, bond = kernels(length)
    measured = -(direct[1]-direct[0])/(2*step)
    entropy = (entropies[1]-entropies[0])/(2*step)
    predicted = -np.log((.5+bond)/(.5-bond))*dd[1]
    assert abs(measured-dd[1])<1e-8 and abs(entropy-predicted)<1e-8
    return dict(length=length, source_step=step, measured_shear=measured, predicted_shear=dd[1],
                measured_entropy_difference_slope=entropy, predicted_entropy_difference_slope=predicted)


def run():
    rows = []
    for length in (64, 96, 128, 160):
        dd, ed, bond = kernels(length)
        assert dd.min()>0 and np.max(abs(ed)) < 1e-13
        radii = sorted(set([length//16, 6] if length == 64 else [length//16, 6, 8]))
        slabs = [read_slabs(dd, r) for r in radii]
        for s in slabs:
            s["directional_completion_difference_slope"] = float(
                np.log((.5+bond)/(.5-bond))*s["shear_response"])
        assert all(abs(s["shear_response"])>10000*s["largest_local_control"] for s in slabs)
        rows.append(dict(length=length, shear_uniform=dd[0], shear_at_first_k=dd[1],
                         max_energy_shear=float(np.max(abs(ed))), slabs=slabs))
    return dict(hopping=1, definition="positive real static susceptibility per site",
                dense_check=dense_check(), cubic_runs=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    with threadpool_limits(limits=1):
        results = json.dumps(run(), indent=2, allow_nan=False)
    if parser.parse_args().write:
        Path(__file__).with_suffix(".json").write_text(results+"\n",encoding="utf-8")
    print(results)
