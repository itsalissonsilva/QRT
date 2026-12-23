"""Independent controls for the December 1 QRT audit. Run with Python and NumPy."""

from collections import deque
from itertools import product
import math

import numpy as np


def spin_generators(j):
    levels = np.arange(-j, j + 1)
    raising = np.diag(np.sqrt((j - levels[:-1]) * (j + levels[:-1] + 1)), -1)
    return [(raising + raising.T) / 2, (raising - raising.T) / (2j), np.diag(levels)]


def full_matrix_mode_count():
    # At m=2 the two summands have spins (3/2,1) and (1,3/2).
    # Count each Hom space, including the second diagonal and second chiral block.
    blocks = []
    for left, right in [(1.5, 1), (1, 1.5)]:
        spin_left, spin_right = spin_generators(left), spin_generators(right)
        blocks.append((
            [np.kron(a, np.eye(len(spin_right[0]))) for a in spin_left],
            [np.kron(np.eye(len(spin_left[0])), a) for a in spin_right],
        ))

    def casimir_on_hom(target, source):
        actions = [np.kron(a, np.eye(len(b))) - np.kron(np.eye(len(a)), b.T)
                   for a, b in zip(target, source)]
        return sum(a @ a for a in actions)

    counts = []
    for target, source in product(blocks, repeat=2):
        diff = casimir_on_hom(target[0], source[0]) - casimir_on_hom(target[1], source[1])
        counts.append(int(np.count_nonzero(abs(np.linalg.eigvalsh(diff)) < 1e-9)))
    assert counts == [35, 56, 56, 35]
    print("Fuzzy sphere kernel per matrix block", counts, "total", sum(counts))


def bcc_graph():
    # Adding the reverse of each of the four tetrahedral links gives all eight signs.
    shifts = list(product((-1, 1), repeat=3))
    side = 10
    unseen = set(product(range(side), repeat=3))
    sizes = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        queue = deque([start])
        distances = {start: 0}
        while queue:
            current = queue.popleft()
            for shift in shifts:
                neighbor = tuple((x + step) % side for x, step in zip(current, shift))
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)
        sizes.append(len(distances))
        if start == (0, 0, 0):
            for end in [(1, 1, 1), (2, 0, 0)]:
                graph_time = distances[end] * math.sqrt(3) / 4
                dirac_time = np.linalg.norm(end) / 4
                print("BCC endpoint", end, "link cost / IR propagation time", graph_time / dirac_time)
    assert sizes == [250] * 4
    print("Components of the 10-cubed hopping graph", sizes)


def ikkt_residual():
    signature = [-1, 1, 1, 1]
    radius = 1.35
    coords = []
    for mu, sign in enumerate(signature):
        x = np.zeros((6, 6), dtype=complex)
        x[mu, 4], x[4, mu] = -1j * radius * sign, 1j * radius
        coords.append(x)

    def comm(a, b):
        return a @ b - b @ a

    box = [sum(sign * comm(y, comm(y, x)) for sign, y in zip(signature, coords)) for x in coords]
    residuals = [np.linalg.norm(b) / np.linalg.norm(x) for b, x in zip(box, coords)]
    assert np.allclose(residuals, 3 * radius**2)
    print("Undeformed IKKT residual norm per coordinate norm", np.round(residuals, 6))


def nonequilibrium_controls():
    # Periodic steady state under m(t)=cos(t), with relaxation time one.
    t = np.linspace(0, 2 * np.pi, 4097)
    q = (np.cos(t) + np.sin(t)) / 2
    dq = (-np.sin(t) + np.cos(t)) / 2
    loop = np.trapezoid(-q * np.sin(t), t)
    production = np.trapezoid(dq**2, t)
    assert np.isclose(loop, -np.pi / 2) and np.isclose(production, -loop)
    print("Closed-cycle loop and production", loop, production)

    # A dominated, nonproportional form cannot deform the upper envelope.
    h1, h2 = np.eye(3), np.diag([2., 1., 1.])
    def envelope_sq(v):
        return max(v @ h1 @ v, v @ h2 @ v)
    u, v = np.array([1., 2., 3.]), np.array([-2., 1., 4.])
    defect = envelope_sq(u + v) + envelope_sq(u - v) - 2 * (envelope_sq(u) + envelope_sq(v))
    assert defect == 0
    print("Nested quadratic forms, parallelogram defect", defect)

    # For a sharp lift with T_max=0 the coherent two-level block has trace
    # weight p_small. Above that interval only the unchanged diagonal survives.
    p_large, p_small = 0.8, 0.2
    eps = 1e-4
    x = eps / math.sqrt(2 * p_large * p_small)
    deficit = p_small * ((1 + x) * math.log1p(x) + (1 - x) * math.log1p(-x))
    hessian = 2 * deficit / eps**2
    bkm = math.log(p_large / p_small) / (p_large - p_small)
    assert abs(hessian - 1 / p_large) < 1e-7
    print("Two-level entropy Hessian, analytic value, bare BKM", hessian, 1 / p_large, bkm)

    beta = 2 * 0.08
    print("Quadratic-action scalar mass and N4 mass", 1 / math.sqrt(6 * beta), 1 / math.sqrt(beta))


if __name__ == "__main__":
    full_matrix_mode_count()
    bcc_graph()
    ikkt_residual()
    nonequilibrium_controls()
