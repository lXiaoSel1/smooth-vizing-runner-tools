"""Search for a rationally replayable annular certificate with residue transfers."""

import argparse
from itertools import combinations
import json
import math
from pathlib import Path
import sys
import time

import numpy as np

HERE = Path.cwd()
from highspy import Highs, HighsModelStatus


def search(length, divisors, cuts, period, phased, seconds, precision):
    started = time.monotonic()
    states = period * (1 << length)
    edges = 2 * states
    count = len(cuts)
    edge = np.arange(edges, dtype=np.int64)
    phase = edge // (2 << length)
    head = edge // 2
    tail = ((phase + 1) % period) * (1 << length) + (edge % (1 << length))
    first_bit = edge & 1
    one = np.ones(edges, dtype=np.int64)
    target = first_bit * ((edge >> 1) & 1) * ((edge >> 2) & 1)
    rate = 1 - math.log(2)
    widths = [1 / a - (1 / cuts[k + 1] if k + 1 < count else 0)
              for k, a in enumerate(cuts)]
    rows, costs, sparse = [], [], []

    def add(label, pairs, cost):
        rows.append(label)
        costs.append(cost)
        indices, values = [], []
        for k, vector in pairs:
            live = np.flatnonzero(vector)
            indices.extend((k * edges + live).tolist())
            values.extend(vector[live].tolist())
        sparse.append((indices, values))

    def monomial(spacing, lags):
        mask = 1 + sum(1 << (spacing * lag) for lag in lags)
        return ((edge & mask) == mask).astype(np.int64)

    for k, width in enumerate(widths):
        add((k, "C"), [(k, one)], width)
        for residue in range(period):
            same_class = phase == residue
            for lag in range(length + 1):
                selected = first_bit if lag == 0 else monomial(1, (lag,))
                add((k, "A", residue, lag), [(k, period * same_class * selected)],
                    width * (rate if lag == 0 else rate**2))

    for a in cuts:
        for d in divisors[1:]:
            if a * d not in cuts:
                if 2 * d <= length:
                    dilated = (a * d) * (phase % d == 0) * monomial(d, (1, 2))
                    add((-1, "U", a, d),
                        [(k, (dilated if b >= a else 0) - target)
                         for k, b in enumerate(cuts)], 0)
                continue
            quot = period // d
            for size in range(2, length // d + 1):
                for lags in combinations(range(1, length // d + 1), size):
                    lhs_monomial = monomial(d, lags)
                    rhs_monomial = monomial(1, lags)
                    for c in (range(quot) if phased else [-1]):
                        lhs_selector = phase == d * c if phased else phase % d == 0
                        rhs_selector = phase % quot == c if phased else one
                        lhs = d * lhs_selector * lhs_monomial
                        rhs = d * rhs_selector * rhs_monomial
                        add((-1, "T", a, d, c, *lags),
                            [(k, lhs - (rhs if b >= a * d else 0))
                             for k, b in enumerate(cuts) if b >= a], 0)

    highs = Highs()
    settings = {"threads": 1, "time_limit": seconds, "log_to_console": False,
                "solver": "ipm", "run_crossover": "off"}
    for name, value in settings.items():
        highs.setOptionValue(name, value)
    nr = edges * count
    highs.addRows(nr, np.tile(target, count).astype(float), np.full(nr, np.inf),
                  0, [], [], [])
    starts, indices, values = [], [], []
    for locations, entries in sparse:
        starts.append(len(indices))
        indices.extend(locations)
        values.extend(entries)
    entering = np.argsort(tail)
    entering_and_leaving = np.stack([entering[::2], entering[1::2], edge[::2], edge[1::2]], axis=1).reshape(-1)
    for k in range(count):
        starts.extend(range(len(indices), len(indices) + 4 * states, 4))
        indices.extend((entering_and_leaving + k * edges).tolist())
        values.extend([1, 1, -1, -1] * states)
    nc = len(rows) + count * states
    lower, upper = np.full(nc, -np.inf), np.full(nc, np.inf)
    for idx, label in enumerate(rows):
        if label[1] == "U":
            lower[idx] = 0
    lower[len(rows)::states] = 0
    upper[len(rows)::states] = 0
    highs.addCols(nc, np.array(costs + [0.] * (count * states)), lower, upper,
                  len(indices), starts, indices, values)
    highs.run()
    status = highs.getModelStatus()
    name = f"L{length}-P{period}-D{'_'.join(map(str, divisors))}-J{'_'.join(map(str, cuts))}-{'phase' if phased else 'aggregate'}"
    print(name, highs.modelStatusToString(status), highs.getObjectiveValue(),
          f"{nr:,} edges {len(rows)} arithmetic columns {time.monotonic()-started:.2f}s", flush=True)
    solution = highs.getSolution()
    if status != HighsModelStatus.kOptimal or not solution.value_valid:
        return
    rounded = np.rint(np.asarray(solution.col_value) * precision)
    assert abs(rounded).max() < (1 << 44)
    weights = rounded.astype(np.int64)
    potential = weights[len(rows):].reshape(count, states)
    minimum = -precision * np.tile(target, (count, 1)) + potential[:, tail] - potential[:, head]
    flat = minimum.reshape(-1)
    for weight, (locations, entries) in zip(weights, sparse):
        if weight:
            flat[locations] += weight * np.asarray(entries, dtype=np.int64)
    phase_min = minimum.reshape(count, period, 2 << length).min(axis=2)
    data = {
        "length": length, "period": period, "divisors": divisors, "cuts": cuts,
        "mode": "phase" if phased else "aggregate", "denominator": precision,
        "rows": [list(row) + [int(w)] for row, w in zip(rows, weights) if w],
        "potential": potential.tolist(), "phase_minimum": phase_min.tolist(),
        "floating_objective": highs.getObjectiveValue(),
    }
    file = HERE / (name + ".json")
    with file.open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(data, separators=(",", ":")) + "\n")
    print(file.name, "smallest/largest integer phase minima", phase_min.min(),
          phase_min.max(), flush=True)


def numbers(text):
    return [int(piece) for piece in text.split(",")]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("length", type=int, nargs="+")
    cli.add_argument("--divisors", type=numbers, default=[1, 2, 3])
    cli.add_argument("--cuts", type=numbers, default=[1, 2, 3])
    cli.add_argument("--period", type=int, default=6)
    cli.add_argument("--seconds", type=float, default=60)
    cli.add_argument("--precision", type=int, default=10**10)
    cli.add_argument("--aggregate", action="store_true")
    args = cli.parse_args()
    assert args.period > 0 and args.precision > 0 and args.seconds > 0
    assert args.divisors == sorted(set(args.divisors)) and args.divisors[0] == 1
    assert args.cuts == sorted(set(args.cuts)) and args.cuts[0] == 1
    assert all(args.period % d == 0 for d in args.divisors)
    for length in args.length:
        assert length >= 2
        search(length, args.divisors, args.cuts, args.period, not args.aggregate,
               args.seconds, args.precision)


if __name__ == "__main__":
    main()
