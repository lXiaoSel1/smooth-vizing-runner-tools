"""Exact, deterministic checks for B-triple-proof.zh.md. Standard library only."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm


def pair_num(a, b):
    """400*a*b times the intersection measure."""
    g = gcd(a, b)
    u, v = a // g, b // g
    phi = lambda t: (t % 20) * (-t % 20)
    return 4*a*b + g*g*(phi(u+v) - phi(v-u))


def pair(a, b):
    return F(pair_num(a, b), 400*a*b)


def primitive(values):
    d = gcd(*values)
    return tuple(sorted(x//d for x in values))


def saving(values):
    """Sum of lengths minus union length, by exact endpoint sweep."""
    m = lcm(*values)
    endpoints = []
    for a in values:
        for j in range(a):
            for sign in (-1, 1):
                endpoints.append((((20*j+sign)*(m//a)) % (20*m), -sign))
    t = score = 0
    count = len(values)
    for z, jump in sorted(endpoints):
        score += (z-t)*max(count-1, 0)
        count += jump
        t = z
    assert count == len(values)
    return F(score+(20*m-t)*(count-1), 20*m)


def low_ratios():
    # I < .0084 implies a*b < 156.25 after reduction.
    bad = set()
    for a in range(1, 13):
        for b in range(a+1, 156//a+1):
            if gcd(a, b) == 1 and pair(a, b) < F(21, 2500):
                bad.update((F(a, b), F(b, a)))
    result = set()
    for u, v in combinations(bad, 2):
        m = lcm(u.denominator, v.denominator)
        result.add(primitive((m, int(m*u), int(m*v))))
    return result


def tnum(a, b, c):
    """20*a*b*c times the triple intersection, using the c arc centres."""
    total = 0
    for k in range(c):
        x = 20*((-a*k+c//2) % c - c//2)
        if abs(x) >= a+c:
            continue
        y = 20*((-b*k+c//2) % c - c//2)
        hi = min(a*b, (c+x)*b, (c+y)*a)
        lo = max(-a*b, (x-c)*b, (y-c)*a)
        total += max(0, hi-lo)
    return total


def low_h(a, b, c, triple):
    z = pair_num(a, b)*c, pair_num(a, c)*b, pair_num(b, c)*a
    return 5*(sum(z)-min(z)-20*triple) < 28*a*b*c


def short_pairs(c):
    """Enumerate all candidate a<b<c with A<=2 for c>=200 and all pair gcds<=2."""
    out = set()
    for a in range(1, c):
        if gcd(a, c) > 2:
            continue
        # s=0 forces c | r*a, impossible for gcd(a,c)<=2.
        for s in (1, 2):
            for r in range(-2, 3):
                for m in range(-1, 4):
                    t = m*c-r*a
                    if a*s < t < c*s and t % s == 0:
                        out.add((a, t//s))
    return out


def small_triples(c):
    """Reuse the intersections with c for all a,b. Endpoints in units 1/(20*a*c)."""
    rows = {}
    for a in range(1, c):
        if gcd(a, c) > 2:
            continue
        row = {}
        for k in range(c//2+1):
            r = 20*((-k*a+c//2) % c - c//2)
            if abs(r) < a+c:
                row[k] = max(-a, r-c), min(a, r+c)
        rows[a] = row
    pairs = combinations(rows, 2) if c < 200 else short_pairs(c)
    for a, b in pairs:
        if b not in rows or a+b == c or gcd(a, b, c) > 1 or gcd(a, b) > 2:
            continue
        total = 0
        for k in rows[a].keys() & rows[b].keys():
            x, y = rows[a][k]
            z, w = rows[b][k]
            n = max(0, min(y*b, w*a)-max(x*b, z*a))
            total += n if k == 0 or 2*k == c else 2*n
        if low_h(a, b, c, total):
            yield a, b, c


def core_check():
    exceptional = set()
    finite = low_ratios()
    minimum = F(1)
    for a, b, c in finite:
        edges = sorted((pair(a, b), pair(a, c), pair(b, c)))
        triple = tnum(a, b, c)
        minimum = min(minimum, sum(edges)-F(triple, 20*a*b*c))
        if a+b != c and max(gcd(a, b), gcd(a, c), gcd(b, c)) >= 3:
            if low_h(a, b, c, triple):
                exceptional.add((a, b, c))
    print("two low ratios:", len(finite), "least triple saving:", minimum)
    assert minimum >= F(3, 190)
    for c in range(3, 400):
        exceptional.update(small_triples(c))
    print("nonadditive H<.014:", len(exceptional), "largest reduced speed:", max(c for _, _, c in exceptional))
    lookup = defaultdict(set)
    for z in exceptional:
        assert low_h(*z, tnum(*z))
        for i, j in combinations(range(3), 2):
            lookup[F(z[j], z[i])].add(F(z[3-i-j], z[i]))

    def allowed(q):
        x, y, z = primitive(q)
        return x+y == z or (x, y, z) in exceptional

    seeds = exceptional
    for n in range(4, 9):
        extended = set()
        for z in seeds:
            x, y = z[:2]
            r = F(y, x)
            for q in lookup[r] | {r+1, r-1}:
                m = q.denominator
                t = primitive([u*m for u in z]+[q.numerator*x])
                if len(set(t)) == n and all(allowed(tri) for tri in combinations(t, 3)):
                    extended.add(t)
        if not extended:
            print("no exceptional set of size", n)
            break
        best = min((saving(z), z) for z in extended)
        print("exceptional sets:", n, len(extended), "least saving:", *best)
        assert best[0] >= F(3, 190)+(n-3)*F(7, 500)
        seeds = extended
    return F(1, 5)+F(3, 190)+5*F(7, 500)


def high_ratio_check(p):
    """A 2-to-3 pair of mean >3/4 has d=1 and |A*(1-A)|<1/2."""
    phi = lambda t: (t % 1) * (-t % 1)
    values = set()
    for r in range(-p, 2*p+1):
        if (3*r-p) % 2 or r % p == 0:
            continue
        s = (3*r-p)//2
        assert s % p and gcd(r, s) == 1
        theta, A = F(r+s, 20), F(3*r, p)
        J = F(1, 2)+(phi(theta)-phi(theta+A))/(2*A*(1-A))
        if J > F(3, 4):
            values.add(F(r, s))
    counts = Counter(x/y for x in values for y in values if x != y)
    print("prime, high ratios, max quotient multiplicity:", p, len(values), max(counts.values()))
    assert max(counts.values()) <= 2


def bound(a, b, c, p, sharpen):
    coeffs = [1]*a+[2]*b+[3]*c
    assert len(coeffs) == 11
    K = sum(coeffs)
    P = J = D = 0
    for i, j in combinations(coeffs, 2):
        g = gcd(i, j)
        P += i*j
        J += i*j*F(g+1, 2*g)
        D += i*j*F((g+1)*(2*g+1), 12*g*g)
    if sharpen and b >= 2 and c >= 2:
        # For the mean of each pair of rows, at most two columns have two high entries.
        J -= 6*b*F(c-2, 8)
    # A rational choice close to the optimum for the target core lower bound.
    x = (K*CORE/2-J/p)/P
    assert K*x > F(1, 10) and 0 < x < F(1, 30)
    return (P*x*x+2*J*x/p+2*D/(p*p))/(K*x-F(1, 10))


def cover_check():
    for p in (401, 409):
        high_ratio_check(p)
    assert all(any(q % j == 0 for j in range(2, isqrt(q)+1))
               for q in range(401, 419) if q not in (401, 409))
    ratios = [(a, 11-c-a, c) for c in range(8) for a in range(12-c)]
    print("triples with c<=7:", len(ratios))
    upper = F(0)
    for p in (401, 409, 419):
        raw = [(a, b, c) for a, b, c in ratios if bound(a, b, c, p, False) >= CORE]
        worst = max((bound(a, b, c, p, p<419), a, b, c) for a, b, c in ratios)
        print("p, raw failures:", p, raw, "worst after check:", *worst)
        assert worst[0] < CORE
        upper = max(upper, worst[0])
    # c=11,10,9,8. For c=8 use three distinct compatible preimages.
    w, v, z = F(41, 400), F(21, 400), F(43, 400)
    gap = 1-8*z
    assert gap == F(7, 50) and 9*z < 1 and 3*(w+v) < F(1, 2)
    projected = (20*(w-F(1, 11)), 45*F(15, 1000)**2/(10*F(15, 1000)-10*z+1),
                 4*(w-gap/3), 8*((w+v)/2-gap/3), 8*(v-gap/6))
    assert projected == (F(51, 220), F(27, 200), F(67, 300), F(37, 150), F(7, 30))
    assert max(projected) < upper
    assert CORE-upper == F(21723517243, 46900371251800) > F(46, 100000)
    print("projected bounds:", *projected, "minimum margin:", CORE-upper)
    p = 401
    speeds = [p*k for k in range(1, 8)]+[p*lcm(*range(1, 41))]
    speeds += [2+p*k for k in range(4)]+[3+p*k for k in range(7)]
    norm = lambda z: min(z % p, -z % p)
    assert min(4*norm(2*u)+7*norm(3*u) for u in range(1, p)) == 29
    assert min(min(4*v % 43, -4*v % 43) for v in speeds) == 4
    print("boundary example: least K=29, min distance at 4/43 is 4/43")


if __name__ == "__main__":
    CORE = core_check()
    print("core lower bound:", CORE)
    cover_check()
