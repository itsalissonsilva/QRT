"""Price QCA event pairs from wire addresses read after the state's modular transport."""
from pathlib import Path
import json

import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits


ROOT = Path(__file__).resolve().parents[1]
# Site and tick positions in reference units. The half-cell shift makes the wedge
# cut fall on a bond. Differences and all three interval types are independent of it.
SETTINGS = [(48, 0), (64, 0), (48, 16), (64, 16), (56, 24), (36, 8), (74, -6)]
TIMES = [-0.12, -0.06, 0., 0.06, 0.12]


def trace_port(event, step):
    site, tick = event
    direction = int(np.sign(tick))
    while tick:
        site -= direction * step
        tick -= direction
    if site % 2:
        raise ValueError("Initial port falls on another checkerboard component.")
    return site // 2


def find_coincidence(right, left):
    # Reversible port identification. A common early tick allows both incoming
    # packets to be advanced with the same native shift, even for a past event.
    tick = -abs(right-left)-2
    r_site, l_site = 2*right + tick, 2*left-tick
    while r_site < l_site:
        r_site += 1
        l_site -= 1
        tick += 1
    if r_site != l_site:
        raise ValueError("Incompatible wire parity.")
    return r_site, tick


def radar(event, a, tau):
    # Send / receive times of the rest station j=0, reconstructed by walking
    # the two actual causal legs. Events tested here are to its right.
    site, when = event
    send, receive = when, when
    for _ in range(abs(site)):
        send -= 1
        receive += 1
    speed = 2*a/(2*tau)  # one nearest equal-time rod and one flight
    length = np.sign(site)*speed*tau*(receive-send)/2
    time = tau*(receive+send)/2
    return float(length), float(time)


def crossed_cuts(start, end):
    # A coarse section edge comprises two actual elementary channels.
    low, high = sorted((2*start, 2*end))
    return sum(1 for _ in range(low, high))


def signed_price(start, end, a):
    return float(np.sign(end-start)*a*crossed_cuts(start, end))


def markers(indices, h, side, width_scale):
    count = round(224/h)
    sites = np.arange(count)
    # The physical correlators are D C_sine D*, with opposite phases for the
    # two chiralities. In this gauge the modular Hamiltonian is the same real
    # Jacobi operator on both. Smooth physical probes acquire the shown phases.
    hopping = -np.pi*np.arange(1, count)
    modular = diags([hopping, hopping], [-1, 1], format="csr")
    width = width_scale*np.sqrt(h)
    initial = np.exp(-((sites[:, None]-indices)*h)**2/(4*width**2)
                     + 1j*side*np.pi*sites[:, None]/2)
    initial /= np.linalg.norm(initial, axis=0)
    transported = expm_multiply(-1j*modular, initial, start=TIMES[0], stop=TIMES[-1],
                                num=len(TIMES), traceA=0)
    density = np.abs(transported)**2
    np.testing.assert_allclose(density.sum(axis=1), 1, rtol=0, atol=1e-10)
    # Register a real station by the median of the position distribution. No
    # boost parameter or continuum coordinate formula is used by this decoder.
    medians = np.argmax(np.cumsum(density, axis=1) >= 0.5, axis=1)
    centroids = np.einsum("tme,m->te", density, (sites+0.5)*h)
    edge_probability = float(np.max(density[:, -4:, :].sum(axis=1)))
    return medians, centroids, edge_probability


def run(h, width_scale=2.5):
    a = tau = h/2
    inputs = [(round(x/a), round(t/tau)) for x, t in SETTINGS]
    ports = np.array([(trace_port(e, 1), trace_port(e, -1)) for e in inputs])
    assert [find_coincidence(*row) for row in ports] == inputs
    rights, right_means, right_tail = markers(ports[:, 0], h, 1, width_scale)
    lefts, left_means, left_tail = markers(ports[:, 1], h, -1, width_scale)
    mid = TIMES.index(0.)
    np.testing.assert_array_equal(rights[mid], ports[:, 0])
    np.testing.assert_array_equal(lefts[mid], ports[:, 1])
    rows = []
    for time_index, s in enumerate(TIMES):
        mapped_events = [find_coincidence(r, l) for r, l in zip(rights[time_index], lefts[time_index])]
        radar_readings = [radar(event, a, tau) for event in mapped_events]
        pairs = []
        for j in range(len(inputs)):
            for i in range(j):
                before = [signed_price(ports[i, k], ports[j, k], a) for k in (0, 1)]
                after = [signed_price(arr[time_index, i], arr[time_index, j], a)
                         for arr in (rights, lefts)]
                initial = before[0]*before[1]
                signed_square = after[0]*after[1]
                dx, dt = np.subtract(radar_readings[j], radar_readings[i])
                radar_square = dx*dx - (a/tau*dt)**2
                assert abs(radar_square-signed_square) < 1e-10
                centroid = [(arr[time_index, j]-arr[time_index, i])
                            for arr in (right_means, left_means)]
                prediction = [before[0]*np.exp(2*np.pi*s), before[1]*np.exp(-2*np.pi*s)]
                pairs.append(dict(pair=[i,j], original_prices=before, transported_prices=after,
                                  predicted_prices=prediction, centroid_prices=centroid,
                                  signed_square=signed_square, original_square=initial,
                                  radar_square=radar_square))
        rows.append(dict(modular_time=s, registered_events=mapped_events, pairs=pairs))
    all_pairs = [p for row in rows for p in row["pairs"]]
    nonnull = [p for p in all_pairs if p["original_square"]]
    # Avoid near-null denominators in the endpoint error: normalize per ray only for
    # nonzero rays, and report identical-wire zeros separately.
    summary = dict(max_median_ray_error=max(abs(v-w) for p in all_pairs for v,w in
                   zip(p["transported_prices"],p["predicted_prices"])),
                   max_centroid_ray_error=max(abs(v-w) for p in all_pairs for v,w in
                   zip(p["centroid_prices"],p["predicted_prices"])),
                   max_relative_median_interval_error=max(abs(p["signed_square"]/p["original_square"]-1)
                                                          for p in nonnull),
                   max_relative_centroid_interval_error=max(abs(np.prod(p["centroid_prices"])/p["original_square"]-1)
                                                            for p in nonnull),
                   max_null_absolute_error=max(abs(p["signed_square"]) for p in all_pairs if not p["original_square"]),
                   interval_sign_changes=sum(np.sign(p["signed_square"]) != np.sign(p["original_square"])
                                             for p in all_pairs),
                   artificial_outer_boundary_probability=max(right_tail,left_tail))
    return dict(coarse_spacing=h, elementary_link=a, tick=tau, envelope_width=width_scale*np.sqrt(h),
                original_event_settings=SETTINGS, readouts=rows, summary=summary)


def main():
    with threadpool_limits(limits=1):
        runs = [run(h) for h in (1., 0.5, 0.25, 0.125)]
        width_control = run(0.25, 3.25)
    output = ROOT/"results/event_intervals.json"
    output.parent.mkdir(exist_ok=True, parents=True)
    output.write_text(json.dumps(dict(runs=runs,width_control=width_control), indent=2, allow_nan=False,
                                 default=lambda x:x.item())+"\n", encoding="utf-8")
    for r in runs:
        print(r["coarse_spacing"], r["summary"])


if __name__ == "__main__":
    main()
