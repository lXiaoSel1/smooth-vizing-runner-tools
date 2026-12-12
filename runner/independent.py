"""Independent integer and rational checks for the frozen modulo-443 transfer."""

from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import floor, isqrt
from pathlib import Path
import json
import struct

P = 443
WIDTH = 43
CAP = 511
SEEDS = Path(__file__).with_name("transfer443") / "seeds"
FIRST = tuple(range(1, 11)) + (12, 71)
SECOND = tuple(range(1, 11)) + (135, 150)
A_ANCHORS = (1, 2, 3, 6, 9, 71)
A_PAIR = (4, 8)
A_FOUR = (5, 7, 10, 12)
B_ANCHORS = (1, 135, 150)
B_BASE = tuple(range(2, 10))
B_EXTRA = (10, 12, 14, 16)
C_BASE = tuple(range(2, 11))
D_ANCHORS = (1, 2, 3, 4, 6, 7, 8, 9, 135, 150)
D_EXTRA = (
    2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 24,
    27, 28, 32, 35, 46, 56, 63, 126, 153, 162, 202, 214, 217, 218, 219, 220,
)


def arc_masses(weights, direction):
    """Push the measure forward through a unit direction and use one sweep."""
    slots = [0] * P
    for x, weight in enumerate(weights):
        slots[direction * x % P] = weight
    running = sum(slots[:WIDTH])
    answer = []
    for start in range(P):
        answer.append(running)
        running += slots[(start + WIDTH) % P] - slots[start]
    return answer


def read_rows(family):
    for block in range(3):
        path = SEEDS / f"Rows{family}{block}.json"
        raw = path.read_bytes()
        print(path.name, sha256(raw).hexdigest())
        rows = json.loads(raw)
        assert len(rows) == 48
        for index, (encoded, listed_bounds) in enumerate(rows, 48 * block):
            weights = struct.unpack("<443H", int(encoded, 16).to_bytes(2 * P, "little"))
            assert len(listed_bounds) == 12
            assert min(weights) >= 0 and max(weights) <= CAP
            yield index, weights, listed_bounds


def replay():
    result = defaultdict(list)
    bounds = (0, 37, 74, 111, 148, 185, 222, 259, 296, 333, 370, 407, P)

    def record(tag, index, weights, cost, guaranteed):
        gap = sum(weights) - cost
        result[tag].append((gap, index, max(weights), sum(weights), cost))
        if tag != "C without patch":
            assert gap > CAP * (guaranteed - 1), (tag, index, gap)

    for family, supplied, pinned in ((0, FIRST, (9, 71)), (1, SECOND, (135, 150))):
        alphabet = set(supplied) | (set(D_EXTRA) if family else set())
        for index, weights, listed in read_rows(family):
            left, right = divmod(index, 12)
            choices = {
                1: slice(0, 1),
                pinned[0]: slice(bounds[left], bounds[left + 1]),
                pinned[1]: slice(bounds[right], bounds[right + 1]),
            }

            def maxima(w, requested):
                return {
                    v: max(arc_masses(w, v)[choices.get(v, slice(None))])
                    for v in requested
                }

            arcs = maxima(weights, alphabet)
            assert list(map(arcs.get, supplied)) == listed
            assert sum(listed) < int(sum(weights) % 65535) <= sum(weights)
            if not family:
                record("original A", index, weights, sum(listed), 2)
                price = sum(map(arcs.get, A_ANCHORS))
                price += 2 * max(map(arcs.get, A_PAIR))
                price += 4 * max(map(arcs.get, A_FOUR))
                record("A", index, weights, price, 2)
                continue

            record("original B", index, weights, sum(listed), 4)
            base = sum(map(arcs.get, B_ANCHORS))
            price = base + 9 * max(map(arcs.get, B_BASE))
            price = max(price, base + 8 * max(map(arcs.get, B_BASE)) + max(map(arcs.get, B_EXTRA)))
            record("B", index, weights, price, 3)
            price = sum(map(arcs.get, D_ANCHORS)) + 2 * max(map(arcs.get, D_EXTRA))
            record("D", index, weights, price, 1)

            record("C without patch", index, weights, base + 9 * max(map(arcs.get, C_BASE)), 1)
            if index == 45:
                weights = list(weights)
                assert weights[180] == 158
                weights[180] = 425
                assert max(weights) <= CAP
                arcs = maxima(weights, SECOND)
                assert sum(weights) == 46251 and [arcs[x] for x in B_ANCHORS] == [0, 0, 0]
                assert 9 * max(map(arcs.get, C_BASE)) == 46098
                assert sum(weights) - 46098 == 153
            record("C", index, weights, sum(map(arcs.get, B_ANCHORS)) + 9 * max(map(arcs.get, C_BASE)), 1)

    expected = {"A": 517, "B": 1061, "C": 80, "D": 6, "original A": 773, "original B": 1939}
    for tag, values in result.items():
        assert len(values) == 144
        got = min(values)
        if tag == "C without patch":
            assert [(gap, index) for gap, index, *_ in values if gap <= 0] == [(-114, 45)]
        else:
            assert got[0] == expected[tag]
        print(tag, "minimum (gap, index, maxWeight, totalWeight, cost)", got)


def ways(alphabet, total):
    """List multisets by weak compositions, independent of residue normalization."""
    if len(alphabet) == 1:
        yield alphabet * total
        return
    for used in range(total + 1):
        for tail in ways(alphabet[1:], total - used):
            yield (alphabet[0],) * used + tail


def count_orbits():
    assert all(P % q for q in range(2, isqrt(P) + 1))
    order = (P - 1) // 2

    def power_logs(generator):
        value = 1
        logs = {}
        for exponent in range(order):
            logs[min(value, P - value)] = exponent
            value = value * generator % P
        return logs

    logs = next(logs for g in range(2, P) if len(logs := power_logs(g)) == order)
    assert set(logs) == set(range(1, order + 1))

    def canonical(multiset):
        # A signed scaling adds one global shift in logarithmic coordinates.
        # The lexicographically first cyclic gap word records exactly that orbit.
        points = sorted(logs[v] for v in multiset)
        gaps = tuple(b - a for a, b in zip(points, points[1:] + [points[0] + order]))
        assert len(gaps) == 12 and sum(gaps) == order
        return min(gaps[j:] + gaps[:j] for j in range(12))

    families = (
        ("A", 2, (A_ANCHORS + x + y for x, y in product(ways(A_PAIR, 2), ways(A_FOUR, 4)))),
        ("B", 3, (B_ANCHORS + t for t in list(ways(B_BASE, 9)) +
                  [v + (a,) for v, a in product(ways(B_BASE, 8), B_EXTRA)])),
        ("C", 1, (B_ANCHORS + t for t in ways(C_BASE, 9))),
        ("D", 1, (D_ANCHORS + t for t in ways(D_EXTRA, 2))),
        ("original B", 4, (SECOND,)),
    )
    total = {}
    counts = {}
    originals = set(map(canonical, (FIRST, SECOND)))
    assert len(originals) == 2
    for name, h, multisets in families:
        keys = [canonical(v) for v in multisets]
        keyset = set(keys)
        distinct = sum(0 not in key for key in keyset)
        counts[name] = (len(keys), len(keyset), len(keyset - total.keys()), distinct)
        for key in keyset:
            total[key] = max(h, total.get(key, 0))
    assert counts == {
        "A": (105, 105, 105, 1), "B": (37180, 37180, 37180, 4),
        "C": (24310, 24310, 6435, 1), "D": (561, 561, 492, 325),
        "original B": (1, 1, 0, 1),
    }
    frequencies = Counter(total.values())
    distinct = Counter(h for key, h in total.items() if 0 not in key)
    assert frequencies == {1: 6927, 2: 105, 3: 37179, 4: 1}
    assert sum(distinct.values()) == 326
    assert total[canonical(FIRST)] == 2 and total[canonical(SECOND)] == 4
    print("family counts raw, orbit, incremental, all distinct", counts)
    print("union by guaranteed h", dict(sorted(frequencies.items())))
    print("all distinct by guaranteed h", dict(sorted(distinct.items())))


def test_time():
    for h in range(1, 5):
        root = Fraction(h + 12 * WIDTH, 16 * h + 24 * P)
        at_21 = Fraction(5 * h, 21 * P)
        strengthened = Fraction(23 * h - 12, 103 * P)
        assert Fraction(5, 103) < root < Fraction(44, 2 * P)
        assert (h * (1 - 16 * root) - 12 * (2 * P * root - WIDTH)) == 0
        assert (h * (1 - 16 * Fraction(1, 21))) / P == at_21
        r = Fraction(5, 103)
        assert (h * (1 - 16 * r) - 12 * (2 * P * r - WIDTH)) / P == strengthened
        print("h, threshold, bound at 1/21, bound at 5/103", h, root, at_21, strengthened)

    checked = 0
    for width in (Fraction(886, 21), Fraction(43), Fraction(4430, 103), Fraction(44)):
        threshold = 44 - width
        fractions = {Fraction(0), Fraction(1, 2), Fraction(102, 103)}
        if 0 <= threshold < 1:
            fractions.update((threshold, (1 + threshold) / 2))
        for j, frac in product((-900, -1, 0, 420, 442, 443), fractions):
            lo = j + frac
            hi = lo + width
            interior = [k % P for k in range(j, j + 46) if lo < k < hi]
            assert len(interior) <= WIDTH + 1
            assert (len(interior) == WIDTH + 1) == (frac > threshold)
            assert interior == [(j + k) % P for k in range(1, 1 + len(interior))]
            checked += 1
    print("strict open-arc endpoint checks", checked)

    # A separate interval sweep compares the strict real-time lower bound on
    # one full period with exact complement lengths, using negative speeds.
    r = Fraction(5, 103)
    velocities = [P * k * (-1)**k for k in range(1, 9)] + list(FIRST)
    phases = [Fraction((17 * i * i + 9) % 101, 101) for i in range(20)]
    events = defaultdict(int)
    for v, phase in zip(velocities, phases):
        if v < 0:
            v, phase = -v, -phase
        for j in range(floor(phase) - 1, floor(phase + v) + 2):
            lo, hi = max(0, (j - r - phase) / v), min(1, (j + r - phase) / v)
            if lo < hi:
                events[lo] += 1
                events[hi] -= 1
    current = 0
    measure = last = Fraction(0)
    for at in sorted(events):
        if current == 0:
            measure += at - last
        current += events[at]
        last = at
    assert current == 0
    measure += 1 - last
    assert measure >= Fraction(34, 45629)
    print("exact strict time sample for original A at 5/103", measure)


if __name__ == "__main__":
    replay()
    count_orbits()
    test_time()
    print("PASS")
