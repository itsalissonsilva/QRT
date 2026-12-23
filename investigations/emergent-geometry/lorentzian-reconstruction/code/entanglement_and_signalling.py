"""Run from any directory with Python 3.10 or later. No external packages."""
from collections import defaultdict
from itertools import product
from math import comb, sqrt, pi, isclose


def support(m, direction):
    # Distribution of the projected sum of m independent sign triples.
    law = {0: 1}
    for weight in direction:
        if not weight:
            continue
        new = defaultdict(int)
        terms = [(weight * (2 * j - m), comb(m, j)) for j in range(m + 1)]
        for old, multiplicity in law.items():
            for offset, count in terms:
                new[old + offset] += multiplicity * count
        law = new
    numerator = sum(abs(x) * n for x, n in law.items())
    return (numerator / sum(law.values())) / sqrt(m * sum(x*x for x in direction))


def exhaust():
    # All 256 ports at m=1, including the two idle constant tables.
    signs = list(product((-1, 1), repeat=3))
    ports = []
    for f in product((-1, 1), repeat=8):
        v = tuple(sum(z*w[i] for z, w in zip(f, signs)) / 8 for i in range(3))
        p = sum(a != b for a in f for b in f) / 64
        ports.append((v, p))
    assert len({p for v, p in ports if any(v)}) > 1
    directions = [u for u in product(range(-3, 4), repeat=3) if any(u)]
    peak_error = 0
    for u in directions:
        data = [(sum(a*b for a,b in zip(u, v)), p) for v,p in ports]
        speed = max(d for d,p in data)
        per_attempt = max(d*p for d,p in data)
        peak_error = max(peak_error, abs(per_attempt - speed / 2))
        assert isclose(speed, support(1,u) * sqrt(sum(a*a for a in u)))
    assert peak_error == 0
    print(f"{len(ports)} ports, {len(directions)} directions, max support residual {peak_error}")


def main():
    exhaust()
    print("m      axis        face       body       oblique")
    for m in (1, 4, 16, 64, 256):
        obs = [support(m,u) for u in ((1,0,0),(1,1,0),(1,1,1),(2,1,2))]
        for k in (1,2,3):
            n = k*m
            oracle = sqrt(n) * (comb(n-1,(n-1)//2) / 2**(n-1))
            assert isclose(oracle,obs[k-1])
        print(f"{m:3d}   " + "   ".join(f"{v:.7f}" for v in obs))
    print("limit", round(sqrt(2/pi),7))


if __name__ == "__main__":
    main()
