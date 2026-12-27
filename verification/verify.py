#!/usr/bin/env python3
"""Deterministic checks for the half-loss phase receiver. Run with Python 3.10+.

    python3 verification/verify.py

Only the standard library is needed. Integer checks cover every mask label at
d=8 and a representative mask at d=24, and test the three-share decoder. The
gate calculation uses a four-site block with one loss. Convolution groups the
seed amplitudes by two sufficient sums, allowing all nonzero shift terms at
the actual L to be included without sampling or building the full state.

d=8 is an auxiliary small instance of the shell and receiver, outside the
theorem's sequence. The storage separation is checked at d=96 and the
resource counts at d=480000 using integers only. These finite tests do
not certify asymptotic bounds or solve an optimization over probes.
"""

from cmath import exp
from fractions import Fraction
from itertools import combinations
from math import ceil, comb, cos, fsum, pi, sin, sqrt
from unittest import TestCase, main


def labels(d):
    """Generate balanced bit masks by joining halves of complementary weights."""
    n = d // 2
    buckets = [[] for _ in range(n + 1)]
    for h in range(1 << n):
        buckets[h.bit_count()].append(h)
    for i, high in enumerate(buckets):
        for h in high:
            for low in buckets[n - i]:
                yield (h << n) | low


def seed(d):
    length = 2 * ceil(1.5 * sqrt(d))
    return {j - length // 2: sqrt(2 / length) * sin(pi * j / length)
            for j in range(1, length)}


def convolution(weights, count):
    """Distribution of the sum of count coordinates, without normalization."""
    result = {0: 1.0}
    for _ in range(count):
        following = {}
        for t, w in result.items():
            for u, a in weights.items():
                following[t + u] = following.get(t + u, 0.0) + w * a
        result = following
    return result


def prepare(vector, angle):
    """Apply H diag(1, exp(i angle)) H to a single-qubit state."""
    a, b = vector
    even, odd = a + b, exp(1j * angle) * (a - b)
    return (even + odd) / 2, (even - odd) / 2


def branch(angle, phase, lost):
    a, b = prepare((1, 0), angle)
    exposed = (a, b * exp(-1j * phase))
    # Retaining the lost qubit in the environment implements its trace
    # through the branch inner product. Only survivors receive the inverse.
    return exposed if lost else prepare(exposed, -angle)


def inner(bra, ket):
    return sum(a.conjugate() * b for a, b in zip(bra, ket))


def pair_table(d, dot, phase, direction):
    """Overlaps for both antipodes, indexed by z0 and x·z modulo 8d."""
    period = 8 * d
    k = 2 * pi / period

    def table(p):
        lost = p == -d // 2
        delta = d // 2 + direction * p
        states = [branch(k * j, phase, lost) for j in range(period)]
        return [inner(states[(j + delta) % period], state)
                for j, state in enumerate(states)]

    plus, minus = table(dot), table(-dot)
    return [[plus[(r + v) % period] * minus[(r - v) % period]
             for v in range(period)] for r in range(d, 3 * d // 2)]


def readout(d, phase, direction=1):
    """Compute complex <T> for S={y,-y,x,-x} with x·y = -d/2.

    Put u_i = y_i z_i. Reflection symmetry makes its shifted amplitude
    weight a(u_i) a(u_i + direction). Of the d coordinates, d/4 have
    x_i = y_i and the rest differ. If these sets have sums p,q, then
    y·z = p+q and x·z = p-q. No slope formula is used in this function.
    """
    a = seed(d)
    weights = {u: w * a[u + direction] for u, w in a.items() if u + direction in a}
    agree = convolution(weights, d // 4)
    differ = convolution(weights, 3 * d // 4)
    y_pair = pair_table(d, d, phase, direction)
    x_pair = pair_table(d, -d // 2, phase, direction)
    period = 8 * d
    total = 0j
    for p, wp in agree.items():
        for q, wq in differ.items():
            i, j = (p + q) % period, (p - q) % period
            total += wp * wq * sum(y[i] * x[j] for y, x in zip(y_pair, x_pair))
    return total / d


def slope(d):
    """The factored prediction for the same four sites."""
    k, a = pi / (4 * d), seed(d)
    b = fsum(sin(k * (r + d / 4)) for r in range(d, 3 * d // 2)) / d
    c = fsum(w * a[u + 1] * cos(k * (u + 0.5)) for u, w in a.items() if u + 1 in a)
    return b * c**d * sin(pi / 16) * 2 * (cos(pi / 8) + cos(pi / 16))


class Checks(TestCase):
    def test_geometry(self):
        for d in (8, 24):
            n = d // 2
            masks = labels(d) if d == 8 else [(1 << n) - 1]
            for y in masks:
                degree = size = 0
                coordinate_counts = [0] * d
                for x in labels(d):
                    size += 1
                    dot = d - 2 * (x ^ y).bit_count()
                    if (x & y).bit_count() == d // 8:
                        self.assertEqual(d // 2 + dot, 0)
                        degree += 1
                        for i in range(d):
                            coordinate_counts[i] += (x >> i) & 1
                    elif (d // 2 + dot) % (8 * d) == 0:
                        self.fail("Unexpected zero shift outside the shell")
                self.assertEqual(size, comb(d, n))
                self.assertEqual(degree, comb(n, d // 8)**2)
                self.assertLess(2 * degree, size)
                for i, count in enumerate(coordinate_counts):
                    self.assertEqual(4 * count, degree * (1 if y & (1 << i) else 3))

    def test_receiver(self):
        for d in (8, 24):
            a = seed(d)
            self.assertAlmostEqual(fsum(w * w for w in a.values()), 1)
            overlap = 0.5 * cos(pi / (len(a) + 1))**d
            self.assertAlmostEqual(readout(d, 0), overlap, places=12)
            # Negative control: shift by (d/2,-y) instead of (d/2,y).
            # The lost site now contributes a nontrivial complex overlap.
            wrong = readout(d, 0, direction=-1)
            self.assertAlmostEqual(wrong / overlap, (1 + exp(-1j * pi / 4)) / 2)
            self.assertGreater(abs(wrong.imag), 0.05)
            h = 1e-5
            observed = (readout(d, h) - readout(d, -h)).imag / (2 * h)
            self.assertAlmostEqual(observed, slope(d), places=8)
            self.assertGreater(observed / 4, 0.01)
            for t in (-0.001, 0.02, 0.3):
                signal = readout(d, t).imag
                self.assertLessEqual(abs(signal - t * slope(d)), (4 * t)**2 / 2)
            print(f"d={d:2d}   slope from gates {observed:.10f}   "
                  f"formula {slope(d):.10f}   wrong shift f(0)={wrong.imag:.6f}")

    def test_storage(self):
        d = 96
        columns = list(range(1, 7)) * (d // 6)
        centers = [sum(((v >> i) & 1) << j for j, v in enumerate(columns))
                   for i in range(3)]
        for c in centers:
            self.assertEqual(c.bit_count(), d // 2)
        for u, v in combinations(centers, 2):
            self.assertGreater((u ^ v).bit_count() - 12, d // 2)

        for i, j in combinations(range(3), 2):
            missing = 3 - i - j
            for q in range(3):
                # Compare the entire superposition term by term, including
                # the discarded share. Its joint state must be independent of q.
                decoded = []
                for r in range(3):
                    shares = [(r + t * q) % 3 for t in range(3)]
                    logical = (shares[j] - shares[i]) * pow(j - i, -1, 3) % 3
                    aux = (shares[i] + (missing - i) * logical) % 3
                    decoded.append((logical, aux, shares[missing]))
                self.assertEqual(sorted(decoded), [(q, t, t) for t in range(3)])

    def test_resource_counts_and_tails(self):
        c = Fraction(1, 100)
        a = c / 4
        tau = c * a / 8
        coarse, fine = ceil(8 / (a / 16)**2), ceil(8 / tau**2)
        self.assertEqual(tau / c + a**2 / (2 * c), a / 4)
        for last in (1, 2, 11, 128):
            costs = sum((last - j + 1) * 2**j for j in range(1, last + 1))
            self.assertEqual(costs, 4 * 2**last - 2 * last - 4)
            tail = sum(Fraction(1, 4**j * 8**(last - j + 1))
                       for j in range(1, last + 1))
            self.assertLessEqual(tail * 4**last, Fraction(1, 4))

        # Exhibit an admissible last stage using M >= 2^d/(d+1).
        # For storage use the looser J <= d, covering even the maximal J.
        d = 480_000
        last = d - 64
        cost = 2 * coarse * (last + 1) + fine * (4 * 2**last - 2 * last - 4)
        ball = sum(comb(d // 2, j)**2 for j in range(4))
        self.assertLessEqual(2 * max(cost, 6 * ball) * (d + 1), 2**d)
        bits = (d + 1) * (8 * d - 1).bit_length()
        blocks = fine * d * (d + 1) // 2
        self.assertLessEqual(3 * bits * blocks, ball)

    def test_rotated_example(self):
        # Two sensors and one reference in GHZ. In each computational
        # branch the Z actions add, and the X action is orthogonal.
        z = Fraction(1, 2)
        x_squared = 1 - z**2
        intact = (1 + z)**2 + x_squared
        # The reference labels the orthogonal branches after one erasure.
        surviving = (z**2 + x_squared) - z**2
        self.assertEqual((intact, surviving), (3, Fraction(3, 4)))
        # A random GHZ partition would have to choose its two-site group
        # with probability at least (intact-2)/2 and at most 1-surviving.
        self.assertGreater((intact - 2) / 2, 1 - surviving)


if __name__ == "__main__":
    main(verbosity=2)
