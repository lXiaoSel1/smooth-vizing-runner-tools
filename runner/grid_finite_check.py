"""Exact local examples for B-grid-finite.zh.md, not the complete 19-row search."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod


def dot(row, x):
    return sum(a*b for a, b in zip(row, x))


def val(a, q):
    assert a
    e = 0
    while a % q == 0:
        e += 1
        a //= q
    return e


def primes(n):
    n = abs(n)
    assert n > 0
    out = set()
    for d in range(2, isqrt(n)+1):
        if n % d == 0:
            out.add(d)
            while n % d == 0:
                n //= d
    if n > 1:
        out.add(n)
    return out


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i * a * det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


def minors(rows):
    return {abs(det([tuple(r[j] for j in cols) for r in sub]))
            for k in range(1, 4) for cols in combinations(range(3), k)
            for sub in combinations(rows, k)} - {0}


def rank(rows):
    B = [list(map(F, r)) for r in rows]
    k = 0
    for j in range(len(rows[0])):
        i = next((i for i in range(k, len(B)) if B[i][j]), None)
        if i is None:
            continue
        B[i], B[k] = B[k], B[i]
        for a in range(k+1, len(B)):
            factor = B[a][j]/B[k][j]
            B[a] = [b-factor*c for b, c in zip(B[a], B[k])]
        k += 1
    return k


def closure(i, divs):
    basis = [divs[i][0]]
    while True:
        for D, L in divs:
            if rank(basis+[D]) == len(basis) and rank(basis+[L]) > len(basis):
                basis.append(L)
                break
        else:
            return basis


def crt(congruences):
    residue, modulus = 0, 1
    for r, d in congruences:
        assert gcd(d, modulus) == 1
        residue += modulus*((r-residue)*pow(modulus, -1, d) % d)
        modulus *= d
    return residue, modulus


P = 401
s, t, u = (1, 0, 0), (0, 1, 0), (0, 0, 1)
st = (1, 1, 0)
divs = [(s, t), (t, u), (st, u)]
out = [(i*P, 0, 0) for i in range(1, 9)] + [(i, 0, 0) for i in range(1, 10)] + [t, u]
forms = sorted(set(out+[s, t, u, st]))
mins = minors(forms)
S0 = {2, 3}.union(*(primes(c) for c in mins))
Q = 1+(len(forms)-1)*max(mins).bit_length()
assert S0 == {2, 3, 5, 7, 401}
print("sample forms, largest minor, S0, Q:", len(forms), max(mins), sorted(S0), Q)
for i, (D, _) in enumerate(divs):
    basis = closure(i, divs)
    lead = max(j for j, x in enumerate(D) if x)
    tail = [row[lead+1:] for row in basis]
    assert rank(basis)-rank(tail) == 1
    print("closure and tail rank:", basis, rank(tail))
early = [(st, u), (u, s)]
assert rank(closure(0, early)) == 3  # s+t | s follows and is impossible.


def speed_check(x):
    assert all(dot(L, x) % dot(D, x) == 0 for D, L in divs)
    speeds = [dot(r, x) for r in out]
    assert len(set(speeds)) == 19 and min(speeds) > 0
    assert sum(v % P == 0 for v in speeds) == 8
    return speeds


# Here 11 is introduced first, then 61 and 31 arrive at the second parameter.
x = (11, 11*61, 11*61*62)
v = speed_check(x)
faces = []
for d in (61, 60):
    w = speed_check((11, 11*d, 11*d*(d+1)))
    # Every candidate on the selected s-face is (1/20+j)/s.
    best = max(min(F(min((1+20*j)*a % 220, -(1+20*j)*a % 220), 220)
                   for a in w) for j in range(11))
    faces.append(best)
assert faces == [F(1, 20), F(0)]
print("s-face, hit and excluded face:", *faces, "test speed count:", len(v))

introduced = set(S0)
fresh_moduli = []
for k in range(3):
    for i, (D, _) in enumerate(divs):
        if max(j for j, a in enumerate(D) if a) != k:
            continue
        for q in sorted(primes(dot(D, x))-introduced):
            e = val(dot(D, x), q)
            basis = closure(i, divs)
            for d, l in divs:
                inside = rank(basis+[d]) == len(basis)
                assert val(dot(d, x), q) == (e if inside else 0)
                if inside:
                    assert val(dot(l, x), q) >= e
            fresh_moduli.append(q**(e+1))
            introduced.add(q)
            print("parameter, fresh prime, valuation:", k+1, q, e)
assert introduced-S0 == {11, 31, 61}
for q in S0:
    assert all(val(dot(d, x), q) <= val(dot(l, x), q) for d, l in divs)
    assert max(val(dot(row, x), q) for row in forms) < Q
for coord in x:
    y, _ = crt([(coord % d, d) for d in [q**Q for q in sorted(S0)]+fresh_moduli])
    assert y == coord

# A local digit compression example. This only preserves the 2-adic conditions.
a = 90
high = (1, 2**a, 2**a*(1+2**a))
low = (1, 16, 16*(1+2**a))
profile = lambda z: [val(dot(row, z), 2) for row in forms]
assert profile(low) == [min(e, 4) for e in profile(high)]
assert all((r <= s) == (x <= y) for r, x in zip(profile(low), profile(high))
           for s, y in zip(profile(low), profile(high)))
print("local exponent max before/after:", max(profile(high)), max(profile(low)))

# Only the sample terminal bound is instantiated, using the uniform reserve T.
T = 2609286180043468971676
M = (prod(S0)*T)**Q
U = 1
for _ in range(3):
    Y = 3*max(mins)*U
    U = 1+Y+M*Y**(2*len(divs)+2)  # two ordered nonzero resultants, +/-s
print("sample terminal height bound, bits:", (3*max(mins)*U).bit_length())
