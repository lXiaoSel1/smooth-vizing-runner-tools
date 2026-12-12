"""Exact checks for B-grid-proof.zh.md. Pure Python, no external data."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt, lcm, prod


def spectrum():
    # sin bounds from the exact formulas at multiples of pi/10.
    # 2.236 < sqrt(5) < 2.237. Check the four rounded upper bounds.
    a, b = F(2236, 1000), F(2237, 1000)
    assert a*a < 5 < b*b
    caps = [0, 310, 590, 810, 952, 1000, 952, 810, 590, 310]
    assert (b-1)/4 < F(310, 1000) and (10-2*a)/16 < F(590, 1000)**2
    assert (b+1)/4 < F(810, 1000) and (10+2*b)/16 < F(952, 1000)**2
    # Machin's identity gives pi = 16 atan(1/5) - 4 atan(1/239).
    # The lower estimate below uses only atan(x) >= x - x^3/3 and atan(x) <= x.
    pi0 = F(314, 100)
    assert 16*(F(1, 5)-F(1, 375))-4*F(1, 239) > pi0
    cube = F(1, 1000)+2*sum((F(caps[k % 10], 1000*k)/pi0)**3 for k in range(1, 190))
    cap = F(31, 4000)
    assert cube < cap
    print("cubic moment upper estimate x 10^8, rounded up:", -((-10**8*cube)//1))
    for N, parents, penalty, threshold in ((40, 3, F(1, 1000), 40**3),
                                            (50, 2, F(1, 1000), 50**3),
                                            (190, 2, cap, 379**2)):
        pair = F(1, 100)-F(1, 5*N)
        gain = sum(min(r, parents)*pair-comb(min(r, parents), 2)*penalty for r in range(1, 11))
        assert gain > F(1, 10)+F(11, threshold)
        print("N, pair, guaranteed gain, minimum grid size:", N, pair, gain, threshold)


def cyclic_min(row, m):
    score = best = sum(row[:m])
    for k in range(len(row)-1):
        score += row[(k+m) % len(row)]-row[k]
        if score < best:
            best = score
    return best


def grid():
    p, m = 401, 41
    n = 11*m-p
    tset = range(1, 201)
    minima = Counter()
    for t in tset:
        row = [0]*p
        for x in range(m):
            row[t*x % p] = 1
        minima[cyclic_min(row, m)] += 1
    assert minima == {0: 29, 1: 8, 2: 40, 3: 106, 4: 17}
    print("aligned anchors, minimum pair intersections:", sorted(minima.items()))
    # Fixed first anchor A. B is a translate of the ratio-2 interval.
    A = set(range(m))
    fronts = []
    for start in range(p):
        B = {((start+k)*pow(2, -1, p)) % p for k in range(m)}
        fronts.append((len(A & B), A | B))
    costs = {}
    for t in tset:
        values = []
        for overlap, union in fronts:
            row = [0]*p
            for x in union:
                row[t*x % p] = 1
            values.append(overlap+9*cyclic_min(row, m))
        costs[t] = min(values)
    safe = [t for t in tset if costs[t] > n]
    print("ratio 2, eligible classes:", len(safe), safe)
    print("sets of nine distinct classes from this list:", comb(len(safe), 9))
    assert len(safe) == 79 and safe[:9] == [19, 20, 22, 23, 26, 29, 30, 33, 35]
    assert 1 not in safe and 2 not in safe and min(costs[t] for t in safe) == 51
    print("first nine costs:", [costs[t] for t in safe[:9]])
    return [1, 2]+safe[:9]


def column_costs(rows, shifts):
    # Costs use a common scale of 3, so the per-row budget is 3/4.
    costs = [3*len(rows)]*len(rows)
    for t in shifts:
        z = [3*min(a*t % 1, -a*t % 1) for a in rows]
        for i, d in enumerate(z):
            score = abs(d-1)
            if score > F(3, 4):
                continue
            costs[0] = min(costs[0], score)
            for j, y in enumerate(sorted(z[:i]+z[i+1:]), 1):
                if y > F(3, 4):
                    break
                score += y
                costs[j] = min(costs[j], score)
    assert sum(costs) > F(3*len(rows), 4)
    return costs


def compare(rows):
    p, L = 401, lcm(*range(1, 41))
    speeds = rows+[p*j for j in range(1, 8)]+[p*L]
    for M in range(2, max(rows)+1):
        column_costs([v for v in speeds if v % M], [F(j, M) for j in range(M//2+1)])
    shifts = {F(j, 12*a) for a in rows for j in range(6*a+1)}
    cost = column_costs(rows, shifts)
    print("all moduli >35, column lower bounds x3:", *cost, "sum:", sum(cost))
    left, right = F(501, 8020), F(3019, 48120)
    for v in speeds[:-2]:
        assert int(v*left) == int(v*right)
        assert (v*left) % 1 >= F(1, 20) and (-v*right) % 1 >= F(1, 20)
    assert min(v*(right-left) for v in speeds[-2:]) >= F(1, 5)
    print("route 3.3 works:", left, right, "shortest fast distance:", min(v*(right-left) for v in speeds[-2:]))
    # The reciprocal example has no support-three relation of height 49.
    primes = [r for r in range(53, 102) if all(r % d for d in range(2, isqrt(r)+1))]
    assert len(primes) == 11
    maxterm = max(49*(a*b+a*c+b*c) for a, b, c in combinations(primes, 3))
    print("reciprocal example:", primes, "sufficient p >", maxterm, "product:", prod(primes))


if __name__ == "__main__":
    spectrum()
    compare(grid())
