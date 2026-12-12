"""Verify the phased-interval upper bound using Python integers and fractions."""

from collections import Counter
from fractions import Fraction
from itertools import product
import argparse
import hashlib
import json
from math import lcm
from pathlib import Path


def polynomial_interval(coefficients):
    s_high = 1 - 2 * sum(Fraction(1, (2 * n + 1) * 3 ** (2 * n + 1)) for n in range(40))
    s_low = s_high - Fraction(9, 4 * 81 * 3**81)
    return tuple(sum(end(c * s_low**i, c * s_high**i)
                     for i, c in enumerate(coefficients)) for end in (min, max))


def verify(file):
    raw = file.read_bytes()
    z = json.loads(raw)
    length, period, scale = (z[k] for k in ("length", "period", "denominator"))
    cuts, divisors, mode = (z[k] for k in ("cuts", "divisors", "mode"))
    potential = z["potential"]
    bits = 2**length
    assert type(length) is int and length >= 2
    assert type(period) is int and period > 0 and type(scale) is int and scale > 0
    assert cuts == sorted(set(cuts)) and cuts[0] == 1 and all(type(a) is int for a in cuts)
    assert divisors == sorted(set(divisors)) and divisors[0] == 1
    assert all(type(d) is int and period % d == 0 for d in divisors)
    assert mode in ("phase", "aggregate")
    assert len(potential) == len(cuts)
    assert all(len(v) == bits * period and all(type(t) is int for t in v) for v in potential)
    widths = [Fraction(1, a) - (Fraction(1, cuts[k+1]) if k+1 < len(cuts) else 0)
              for k, a in enumerate(cuts)]
    assert sum(widths) == 1
    coefficients = [Fraction(0) for _ in range(3)]
    terminal = Counter()
    types = Counter()
    seen = set()

    def validate(row):
        k, tag, *args, weight = row
        descriptor = tuple(row[:-1])
        assert descriptor not in seen
        seen.add(descriptor)
        assert type(k) is int and type(weight) is int and weight != 0
        assert all(type(a) is int for a in args)
        types[tag] += 1
        if tag == "C":
            assert not args and 0 <= k < len(cuts)
            coefficients[0] += widths[k] * weight
        elif tag == "A":
            residue, lag = args
            assert 0 <= k < len(cuts) and 0 <= residue < period and 0 <= lag <= length
            coefficients[1 if lag == 0 else 2] += widths[k] * weight
        elif tag == "U":
            a, d = args
            assert k == -1 and d in divisors[1:] and a in cuts
            assert a * d not in cuts and 2 * d <= length and weight > 0
            terminal[a * d] += weight
        else:
            assert tag == "T"
            a, d, c, *lags = args
            assert k == -1 and d in divisors[1:] and a in cuts and a * d in cuts
            assert len(lags) >= 2 and lags == sorted(set(lags))
            assert min(lags) >= 1 and max(lags) * d <= length
            assert 0 <= c < period // d if mode == "phase" else c == -1
        return k, tag, args, weight

    rows = [validate(row) for row in z["rows"]]
    mins = []
    for k, a_cut in enumerate(cuts):
        local = []
        for residue in range(period):
            constant = 0
            products = Counter({(0, 1, 2): -scale})
            for j, tag, args, weight in rows:
                if tag == "C" and j == k:
                    constant += weight
                elif tag == "A" and j == k:
                    r, lag = args
                    if r == residue:
                        products[(0,) if lag == 0 else (0, lag)] += period * weight
                elif tag == "T":
                    a, d, c, *lags = args
                    source = residue == d * c if c >= 0 else residue % d == 0
                    dest = residue % (period // d) == c if c >= 0 else True
                    if a_cut >= a and source:
                        products[(0, *(d*h for h in lags))] += d * weight
                    if a_cut >= a * d and dest:
                        products[(0, *lags)] -= d * weight
                elif tag == "U":
                    a, d = args
                    products[(0, 1, 2)] -= weight
                    if a_cut >= a and residue % d == 0:
                        products[(0, d, 2*d)] += a * d * weight
            v = potential[k]
            low = None
            terms = [(lags, c) for lags, c in products.items() if c]
            for word in product((0, 1), repeat=length + 1):
                edge_cost = constant + sum(c for lags, c in terms if all(word[i] for i in lags))
                word_index = sum(bit << i for i, bit in enumerate(word))
                src_idx = residue * bits + word_index // 2
                dest_idx = ((residue + 1) % period) * bits + word_index % bits
                total = edge_cost + v[dest_idx] - v[src_idx]
                low = total if low is None else min(low, total)
            local.append(low)
        mins.append(local)
    assert z["phase_minimum"] == mins
    # Each residue occupies width/P of X in that interval. Subtract the exact
    # mean lower bound of edge slack to eliminate the potential terms.
    slack = sum(width * Fraction(sum(values), period) for width, values in zip(widths, mins))
    coefficients[0] -= slack
    coefficients = [a / scale for a in coefficients]
    lo, hi = polynomial_interval(coefficients)
    old = tuple(Fraction(a, 180000000000) for a in (11732102710,-71311096263,242924807580))
    old_lo, old_hi = polynomial_interval(old)
    display = 10**18
    print(file.name, hashlib.sha256(raw).hexdigest())
    print("edges", len(cuts) * period * 2 * bits, "rows", dict(sorted(types.items())))
    print("phase minima", mins, "normalised slack", str(slack / scale))
    print("terminal weights", sorted(terminal.items()), "scale", scale)
    print("polynomial", [str(c) for c in coefficients])
    common = lcm(*(c.denominator for c in coefficients))
    print("common numerator", [int(common * c) for c in coefficients], "denominator", common)
    print("outward endpoints / 10^18", lo * display // 1, -(-hi * display // 1))
    print("strictly below old exact certificate:", hi < old_lo)
    gap = old_lo - hi
    print("improvement lower bound / 10^18", gap * display // 1)
    return hi


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path, nargs="+")
    opts = cli.parse_args()
    for candidate in opts.file:
        verify(candidate)
