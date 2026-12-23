"""Long-wave entropy and link poles at the two archived neighbor stiffnesses."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import time

import numpy as np
from scipy import linalg, optimize, special
from threadpoolctl import threadpool_limits

import test_bcc_starobinsky as bcc


DATA = Path(__file__).resolve().parents[1] / "data"
ARCHIVE = DATA / "bcc_neighbor_starobinsky_test.json"
SIZES = (24, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024)
MODES = (2, 4)
EXTRA_MODE_SIZES = (128, 192, 256, 384)
EXTRA_MODES = (8, 16)
DIRAC_Z = np.diag([1., -1.])
REPORTS = DATA.parents[1] / "reports"


def transverse_orbits(length):
    """Multiplicity under transverse reflections and interchange of y and z."""
    last = length // 4
    for i in range(last + 1):
        for j in range(i + 1):
            copies = (1 if i == j else 2)
            for n in (i, j):
                copies *= 1 if n in (0, last) else 2
            yield i, j, copies


def sector_bands(length, i, j, sin_x, cos_x):
    ky, kz = (2*np.pi/length)*np.array([i, j])
    cy, cz = np.cos([ky, kz])
    transverse = np.hypot(np.sin(ky)*cz, np.sin(kz)*cy)
    x = 4 * transverse * cos_x
    y = 4 * cy * cz * sin_x
    z = 4 * bcc.lattice.r_W * (1 - cy*cz*cos_x)
    energy = np.sqrt(x*x + y*y + z*z)
    return energy, x/energy, y/energy, z/energy


def pauli(x, y, z):
    out = np.empty((len(z), 2, 2), dtype=complex)
    out[:, 0, 0] = z
    out[:, 1, 1] = -z
    out[:, 0, 1] = x-1j*y
    out[:, 1, 0] = x+1j*y
    return out


@lru_cache(maxsize=12)
def range_probes(size, rank):
    return np.random.default_rng(1801+rank).standard_normal((size, rank))


def cross_svd(cross):
    """Compress long cuts only if the measured projection residual is tiny."""
    size = len(cross)
    if size >= 96:
        for rank in (24, 48, 80):
            if 2*rank > size:
                break
            q = linalg.qr(cross@range_probes(size, rank), mode="economic", check_finite=False)[0]
            reduced = q.T@cross
            if np.linalg.norm(cross-q@reduced) < 2e-13:
                u, s, vh = linalg.svd(reduced, full_matrices=False, check_finite=False)
                return q@u, s, vh
    return linalg.svd(cross, check_finite=False, lapack_driver="gesdd")


def entropy_sector(length, bands, modes, tolerance, full=False):
    """Differentiate the entropy using the cross-cut block of a pure projector."""
    energy, x, y, z = bands
    unit = pauli(x, y, z)
    flat = np.fft.ifft((np.eye(2)-unit)/2, axis=0)
    # The fractional lattice twist is applied after looking up the signed separation.
    tangents = []
    tail = np.max(abs(flat), axis=(1, 2))
    for mode in modes:
        q = 2*np.pi*mode/length
        ep = np.roll(energy, -mode)
        up = np.roll(unit, -mode, axis=0)
        denom = (energy+ep)[:, None, None]
        sym = -((ep-energy)[:, None, None]*(up-unit))/(4*np.cos(q/2)*denom)
        coefficient = -4*bcc.lattice.r_W*np.sin(q/2)**2/np.cos(q/2)
        wilson = coefficient * (up @ DIRAC_Z @ unit - DIRAC_Z)/(2*denom)
        kernels = np.fft.ifft(np.stack([sym, wilson]), axis=1)
        tangents.append(kernels)
        scaled = np.max(abs(kernels), axis=(0, 2, 3)) / (2*np.sin(q/2))**2
        tail = np.maximum(tail, scaled)
    # If a sector is long ranged or the boundary layers overlap, keep the full cut.
    half = length//2
    distance = np.minimum(np.arange(length), length-np.arange(length))
    width = max(1, int(distance[tail > tolerance].max(initial=0)) + 1)
    whole = full or 2*width >= half
    side = half if whole else width
    rows = np.arange(side)
    cols = np.arange(-side, 0)
    sep = rows[:, None] - cols[None, :]
    twist = np.exp(1j*np.pi*sep/length)[:, :, None, None]

    def matrix(blocks):
        return blocks.transpose(0, 2, 1, 3).reshape(2*side, 2*side)

    cross = matrix(flat[sep % length]*twist).real
    if full:
        u, s, vh = linalg.svd(cross, check_finite=False)
    else:
        u, s, vh = cross_svd(cross)
    if s[0] > 0.5 + 1e-9:
        raise ArithmeticError("Cross-cut singular value exceeds one half")
    rad = np.sqrt(np.maximum(0, 1-4*s*s))
    nu = np.clip(2*s*s/(1+rad), 0, 0.5)
    entropy = np.sum(special.entr(nu) + special.entr(1-nu))
    factors = np.full_like(rad, 2.)
    np.divide(np.log1p(-nu)-np.log(np.maximum(nu, 1e-300)), rad,
              out=factors, where=rad>1e-7)
    gradient = (u * (2*s*factors)) @ vh
    derivatives = []
    for mode, kernels in zip(modes, tangents):
        q = 2*np.pi*mode/length
        left_phase = np.exp(1j*q*(rows+0.5))[:, None, None, None]
        right_phase = np.exp(-1j*q*(cols+0.5))[None, :, None, None]
        for kernel in kernels:
            forward = kernel[sep % length]
            backward = kernel[(-sep) % length].conj().swapaxes(-1, -2)
            derivative = matrix(0.5*twist*(left_phase*forward+right_phase*backward)).real
            derivatives.append(np.sum(gradient*derivative))
    # Two equivalent Dirac spin blocks; two half-translation-related slab faces.
    copies = 2 if whole else 4
    return copies * np.r_[entropy, derivatives], whole, side


def entropy_run(length, tolerance=2e-12, full=False, modes=MODES):
    kx, _ = bcc.momenta(length)
    sin_x, cos_x = np.sin(kx), np.cos(kx)
    sums = np.zeros(1+2*len(modes))
    shell_edges = np.array([0., .05, .1, .2, .4, .8, 1.6, np.inf])
    shell_sums = np.zeros((len(shell_edges)-1, len(sums)))
    nfull = largest = covered = 0
    for i, j, count in transverse_orbits(length):
        bands = sector_bands(length, i, j, sin_x, cos_x)
        values, whole, side = entropy_sector(length, bands, modes, tolerance, full)
        sums += count*values
        shell = np.searchsorted(shell_edges, (2*np.pi/length)*np.hypot(i, j), side="right")-1
        shell_sums[shell] += count*values
        nfull += int(whole)
        covered += count
        largest = max(largest, side)
    if covered != (length//2)**2:
        raise ArithmeticError("Incomplete transverse Brillouin zone")
    result = {"S": sums[0], "eta": sums[0]/(2*length**2), "full_sector_orbits": nfull,
              "largest_side": largest, "kernel_tolerance": tolerance, "modes": {}}
    for n, mode in enumerate(modes):
        qhat = 2*np.sin(np.pi*mode/length)
        den = 4*qhat*qhat*sums[0]
        sym, wilson = sums[1+2*n:3+2*n]/den
        result["modes"][str(mode)] = {"qhat": qhat, "beta": sym+wilson, "symmetric": sym,
                                      "wilson": wilson, "mass": 1/np.sqrt(6*(sym+wilson)),
                                      "shells": (shell_sums[:, 1+2*n:3+2*n]/den).tolist()}
    return result


def transition_chunks(length, mode):
    """Spin-summed transition measure, streamed over transverse symmetry orbits."""
    kx, _ = bcc.momenta(length)
    sx, cx = np.sin(kx), np.cos(kx)
    q = 2*np.pi*mode/length
    c, s = np.cos(q/2), np.sin(q/2)
    wilson = -4*bcc.lattice.r_W*s*s/c
    sites = length**3//4
    index = np.arange(length)
    partner = (-1-mode-index) % length
    keep = index[index<=partner]
    xcount = np.where(keep==partner[keep], 1, 2)
    shifted = (keep+mode) % length
    orbits = np.array(list(transverse_orbits(length)))
    for start in range(0, len(orbits), 32):
        i, j, mult = orbits[start:start+32].T[:, :, None]
        e, x, y, z = sector_bands(length, i, j, sx, cx)
        upper = np.sqrt((1+z)/2)
        lower = (x-1j*y)/(2*upper)
        a, b = upper[:, shifted]*lower[:, keep], lower[:, shifted]*upper[:, keep]
        # <+|V|-> for the actual midpoint hopping vertex. This form keeps the
        # O(q^2) transition matrix element accurate at the smallest momenta.
        vertex = (e[:, shifted]-e[:, keep])*(b-a)/(2*c) - wilson*(a+b)
        d = e[:, keep]+e[:, shifted]
        weight = (mult*xcount/(2*sites)) * abs(vertex)**2
        yield (d**2).ravel(), ((2/bcc.INERTIA)*d*weight).ravel(), (mult*e).sum()


def transition_measure(length, mode, compact, reference_speed):
    """Retain exact near poles; optionally Taylor-sum distant poles at large L."""
    all_levels, all_weights = [], []
    band_energy = total_weight = 0.
    # The expansion center is only for numerical evaluation, in flat bandwidth units.
    center_raw = (bcc.STIFFNESS/bcc.INERTIA)/(reference_speed/4)**2
    moments = np.zeros(19)
    for raw, strength, esum in transition_chunks(length, mode):
        band_energy += esum
        total_weight += strength.sum()
        if compact:
            far = abs(raw-center_raw)>1
            inv = 1/(center_raw-raw[far])
            term = strength[far]*inv
            for m in range(len(moments)):
                moments[m] += term.sum()
                term *= -inv
            raw, strength = raw[~far], strength[~far]
        all_levels.append(raw)
        all_weights.append(strength)
    hopping = 1+band_energy/(2*bcc.STIFFNESS*(length**3//4))
    levels = np.concatenate(all_levels)*hopping**2
    strengths = np.concatenate(all_weights)*hopping
    del all_levels, all_weights
    order = np.argsort(levels)
    levels, strengths = levels[order], strengths[order]
    # Interlacing applies to distinct matter poles. Merge roundoff-close
    # degeneracies by adjacent distance instead of binning on a decimal grid.
    starts = np.r_[0, np.flatnonzero(np.diff(levels)>1e-11)+1]
    strengths = np.add.reduceat(strengths, starts)
    levels = levels[starts]
    active = strengths>1e-32
    tail = (center_raw*hopping**2, hopping**2, moments/hopping) if compact else None
    return hopping, levels[active], strengths[active], tail, total_weight*hopping


def strongest_pole(bare, levels, g2, tail, total_weight):
    """Certify the globally largest link residue without a dense eigensystem."""
    center = int(np.searchsorted(levels, bare))
    covered = 0.
    best_weight, best_root = 0., np.nan
    for radius in range(len(levels)+1):
        intervals = [center] if radius==0 else [center-radius, center+radius]
        for interval in intervals:
            if not 0 <= interval <= len(levels):
                continue
            spread = np.sqrt(total_weight)+1
            left = levels[interval-1] if interval else min(levels[0], bare)-spread
            right = levels[interval] if interval<len(levels) else max(levels[-1], bare)+spread
            if tail and max(abs(left-tail[0]), abs(right-tail[0]))/tail[1] >= 0.20:
                raise ArithmeticError("Remote-pole expansion used outside its certified window")

            def secular(z):
                if z == left:
                    return -1e100
                if z == right:
                    return 1e100
                outside = np.polynomial.polynomial.polyval((z-tail[0])/tail[1],tail[2]) if tail else 0.
                return z-bare - np.sum(g2/(z-levels))-outside

            root = optimize.brentq(secular, left, right, xtol=1e-14, rtol=1e-15)
            separation = root-levels
            correction = 0.
            if tail:
                derivative = np.polynomial.polynomial.polyder(tail[2])
                correction = -np.polynomial.polynomial.polyval((root-tail[0])/tail[1],derivative)/tail[1]
            weight = 0. if np.any(separation==0) else 1/(1+np.sum(g2/(separation**2))+correction)
            covered += weight
            if weight>best_weight:
                best_weight, best_root = weight, root
        # All link weights are positive and sum to 1, including unvisited roots.
        if best_weight > 1-covered+1e-7:
            return {"omega": np.sqrt(best_root), "link_weight": best_weight,
                    "unvisited_weight_bound": max(0., 1-covered)+1e-7, "interval_radius": radius}
    raise ArithmeticError("Largest link residue could not be certified")


def dynamics_run(length, compact=None):
    previous = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    if (previous["K"], previous["M"]) != (bcc.STIFFNESS, bcc.INERTIA):
        raise ValueError("The on-link parameters differ from the archived experiment")
    springs = previous["couplings"]
    branches = {name: [] for name in springs}
    if compact is None:
        compact = length > 512
    for mode in (1, 2, 3):
        qhat = 2*np.sin(np.pi*mode/length)
        hopping, levels, g2, tail, total_weight = transition_measure(
            length, mode, compact, previous["calibration_speed"])
        speed = 4*hopping
        for name, kappa in springs.items():
            bare = (bcc.STIFFNESS+4*kappa*qhat*qhat)/bcc.INERTIA
            pole = strongest_pole(bare, levels, g2, tail, total_weight)
            pole.update(mode=mode, qhat=qhat, rms_squared_frequency_spread=np.sqrt(total_weight),
                        far_self_energy_error_bound=total_weight/tail[1]*(0.2**19)/0.8 if tail else 0.,
                        omega2_over_c2=(pole["omega"]/speed)**2)
            branches[name].append(pole)
    result = {"speed": speed, "uniform_mass": np.sqrt(bcc.STIFFNESS/bcc.INERTIA)/speed,
              "uniform_required_beta": bcc.INERTIA*speed**2/(6*bcc.STIFFNESS),
              "couplings": springs, "branches": {}}
    for name, rows in branches.items():
        x = [row["qhat"]**2 for row in rows]
        y = [row["omega2_over_c2"] for row in rows]
        a, b = np.polynomial.polynomial.polyfit(x, y, 1)
        result["branches"][name] = {"poles": rows, "mass": np.sqrt(a), "slope": b,
                                    "required_beta": 1/(6*a)}
    return result


def scaling_diagnostics(sizes):
    lengths = sorted(map(int, sizes))
    doubles, common_q = {}, {}
    for length in lengths:
        if str(2*length) not in sizes:
            continue
        small = sizes[str(length)]["entropy"]["modes"]
        large = sizes[str(2*length)]["entropy"]["modes"]
        doubles[str(2*length)] = {
            str(n): {key: large[str(n)][key]-small[str(n)][key]
                     for key in ("beta", "symmetric", "wilson")} for n in MODES}
        common_q[str(2*length)] = large["4"]["beta"]-small["2"]["beta"]
    estimates = {}
    for window in [(96, 128, 192, 256), (128, 192, 256, 384), (192, 256, 384, 512)]:
        if any(str(n) not in sizes for n in window):
            continue
        train = np.array(window, dtype=float)
        y = [sizes[str(n)]["entropy"]["modes"]["2"]["beta"] for n in window]
        estimates[str(window[-1])] = comparisons = {"training_sizes": list(window)}
        for name, transform in [("log", np.log), ("inverse_L", lambda x: 1/x),
                                ("inverse_L2", lambda x: 1/x**2)]:
            offset, slope = np.polynomial.polynomial.polyfit(transform(train), y, 1)
            comparisons[name] = {}
            for holdout in (768, 1024):
                if str(holdout) in sizes:
                    prediction = offset+slope*transform(float(holdout))
                    measured = sizes[str(holdout)]["entropy"]["modes"]["2"]["beta"]
                    comparisons[name][str(holdout)] = {"prediction": prediction, "error": prediction-measured}
    wavelengths = {}
    for length in lengths:
        for mode, row in sizes[str(length)]["entropy"]["modes"].items():
            wavelength = format(length/int(mode), "g")
            wavelengths.setdefault(wavelength, {})[mode] = row["beta"]
    out = {"doublings_by_upper_size": doubles, "equal_q_mode4_minus_mode2": common_q,
           "fixed_wavelength_by_number_of_periods": wavelengths,
           "primary_holdout_extrapolations_by_training_endpoint": estimates}
    if "256" in sizes:
        density = sizes["256"]["entropy"]["eta"]
        out["dirac_predicted_increment_per_doubling"] = np.log(2)/(240*np.pi*density)
        out["dirac_reference_density_L"] = 256
        out["dirac_holdout_sizes"] = [l for l in (768, 1024) if str(l) in sizes]
    return out


def check_numerics(sizes):
    previous = json.loads(ARCHIVE.read_text(encoding="utf-8"))["sizes"]
    checks = {}
    for length in ("24", "48"):
        if length in sizes:
            measured = sizes[length]["dynamics"]["branches"]
            checks["dense_omega_max_abs_error_L"+length] = max(
                abs(pole["omega"]-old["omega"]) for name, branch in measured.items()
                for pole, old in zip(branch["poles"], previous[length][name]["frequency_rows"]))
    if "24" in sizes:
        checks["four_spinor_beta_abs_error_L24"] = {
            str(n): abs(bcc.tangent_calibration(24, n)["beta"]-sizes["24"]["entropy"]["modes"][str(n)]["beta"])
            for n in MODES}
    if "96" in sizes:
        dense = entropy_run(96, full=True)
        checks["full_cut_beta_abs_error_L96"] = {
            str(n): abs(dense["modes"][str(n)]["beta"]-sizes["96"]["entropy"]["modes"][str(n)]["beta"])
            for n in MODES}
    if "384" in sizes:
        compact = dynamics_run(384, compact=True)
        checks["remote_pole_expansion_omega_max_abs_error_L384"] = max(
            abs(a["omega"]-b["omega"]) for name, branch in compact["branches"].items()
            for a, b in zip(branch["poles"], sizes["384"]["dynamics"]["branches"][name]["poles"]))
    length = max(map(int, sizes))
    kx, _ = bcc.momenta(length)
    errors = []
    for i, j in [(0, 0), (1, 0), (length//16, length//32), (length//4, length//4)]:
        shape = sector_bands(length, i, j, np.sin(kx), np.cos(kx))
        fast = entropy_sector(length, shape, MODES, 2e-12)[0]
        full = entropy_sector(length, shape, MODES, 0., full=True)[0]
        normalization = np.repeat([(2*np.sin(np.pi*n/length))**2 for n in MODES], 2)
        errors.append({"i": i, "j": j, "entropy_abs_error": abs(fast[0]-full[0]),
                       "max_abs_derivative_error_over_qhat2": max(abs(fast[1:]-full[1:])/normalization)})
    checks["largest_lattice_full_cut_sector_checks"] = {"L": length, "orbits": errors}
    return checks


def plot_result(result, path):
    from matplotlib import pyplot as plt
    from matplotlib.ticker import ScalarFormatter

    sizes, diagnostics = result["sizes"], result["scaling"]
    lengths = sorted(map(int, sizes))
    fig, (coeff, steps) = plt.subplots(1, 2, figsize=(10.2, 4.2), layout="constrained")
    for n, color, marker in [(2, "#23598c", "o"), (4, "#b05a1b", "s")]:
        label = f"Entropy, mode {n}"
        coeff.plot(lengths, [sizes[str(l)]["entropy"]["modes"][str(n)]["beta"] for l in lengths],
                   color=color, marker=marker, ms=4, label=label)
        doubles = diagnostics["doublings_by_upper_size"]
        x = sorted(map(int, doubles))
        steps.plot(x, [doubles[str(l)][str(n)]["beta"] for l in x],
                   color=color, marker=marker, ms=4, label=label)
    coeff.plot(lengths, [sizes[str(l)]["dynamics"]["branches"]["speed_matched"]["required_beta"]
                         for l in lengths], "--", color="#292929", label="From measured gap")
    if "dirac_predicted_increment_per_doubling" in diagnostics:
        steps.axhline(diagnostics["dirac_predicted_increment_per_doubling"], ls="--",
                      color="#292929", label="Dirac prediction")
    coeff.set(title="Entropy and gap on the same lattice", xlabel="Linear size L", ylabel="Coefficient β")
    steps.set(title="Change when the lattice doubles", xlabel="Larger linear size L", ylabel="β(L) − β(L/2)")
    for ax in (coeff, steps):
        ax.set_xscale("log", base=2)
        ticks = [l for l in lengths if l in (32, 64, 128, 256, 512, 1024)]
        if ticks:
            ax.set_xticks(ticks)
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.grid(axis="y", alpha=.2)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(fontsize=8, frameon=False)
    fig.savefig(path, dpi=180)
    plt.close(fig)


def save_result(sizes, path, figure):
    archive = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    sizes = {str(n): sizes[str(n)] for n in sorted(map(int, sizes))}
    if any(set(row) != {"entropy", "dynamics"} for row in sizes.values()):
        raise ValueError("Each lattice size requires both entropy and dynamics")
    if any(row["dynamics"]["couplings"] != archive["couplings"] for row in sizes.values()):
        raise ValueError("Mismatch in archived neighbor couplings")
    result = {"K": archive["K"], "M": archive["M"], "couplings": archive["couplings"],
              "spring_calibration_length": archive["calibration_length"],
              "spacing": 1, "entropy_modes": list(MODES), "pole_modes": [1, 2, 3],
              "supplementary_entropy_modes": list(EXTRA_MODES),
              "transverse_shell_lower_edges": [0., .05, .1, .2, .4, .8, 1.6],
              "sizes": sizes, "scaling": scaling_diagnostics(sizes), "checks": check_numerics(sizes)}
    path.write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    plot_result(result, figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+")
    parser.add_argument("--part", choices=["all", "entropy", "extra_modes", "dynamics"], default="all")
    parser.add_argument("--assemble", type=Path, nargs="+", help="Combine entropy and dynamics checkpoints")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--figure", type=Path, default=REPORTS/"QRT_BCC_long_wavelength.png")
    args = parser.parse_args()
    default_name = "bcc_long_wavelength_test.json" if args.part == "all" else f"bcc_long_wave_{args.part}.json"
    path = args.output or DATA/default_name
    if args.assemble:
        sizes = {}
        for checkpoint in args.assemble:
            for length, row in json.loads(checkpoint.read_text(encoding="utf-8"))["sizes"].items():
                part = "entropy" if "modes" in row else "dynamics"
                # The first file wins when a size was repeated as a numerical check.
                stored = sizes.setdefault(length, {}).setdefault(part, row)
                if part == "entropy":
                    if abs(stored["eta"]-row["eta"]) > 1e-11:
                        raise ArithmeticError("Incompatible flat-slab references")
                    for mode, values in row["modes"].items():
                        stored["modes"].setdefault(mode, values)
        save_result(sizes, path, args.figure)
        return
    output = {"sizes": {}}
    checkpoint_path = path.with_suffix(".partial.json") if args.part == "all" else path
    for length in args.sizes or (EXTRA_MODE_SIZES if args.part == "extra_modes" else SIZES):
        if length < 16 or length % 4:
            raise ValueError("Use a multiple of four, L >= 16")
        now = time.monotonic()
        if args.part == "all":
            modes = MODES+EXTRA_MODES if length in EXTRA_MODE_SIZES else MODES
            row = {"entropy": entropy_run(length, modes=modes), "dynamics": dynamics_run(length)}
        elif args.part == "entropy":
            row = entropy_run(length)
        elif args.part == "extra_modes":
            if length <= 2*max(EXTRA_MODES):
                raise ValueError("Use L > 32 for the supplementary wavelength control")
            row = entropy_run(length, modes=EXTRA_MODES)
        else:
            row = dynamics_run(length)
        output["sizes"][str(length)] = row
        checkpoint_path.write_text(json.dumps(output, indent=2, allow_nan=False)+"\n", encoding="utf-8")
        print(f"L={length} {args.part} completed in {time.monotonic()-now:.1f} s", flush=True)
    if args.part == "all":
        save_result(output["sizes"], path, args.figure)
        checkpoint_path.unlink()


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        main()
