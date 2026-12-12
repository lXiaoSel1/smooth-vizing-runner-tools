"""Exact finite audit for the two consumers of the overlap bound (standard library only).
Without --emit, recompute and compare the certificate.  All writes are create-only.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations as choose
import json
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

HERE = Path(__file__).parent
BASE, STEP, LOW = F(3, 190), F(7, 500), F(21, 2500)


def primitive(t):
    g = gcd(*t)
    return tuple(sorted(x // g for x in t))


@cache
def edge(x, y):
    a, b = x // gcd(x, y), y // gcd(x, y)
    def f(t):
        return t % 20 * (-t % 20)
    return F(4*a*b + f(a+b) - f(b-a), 400*a*b)


def edges(t):
    return sorted(edge(x, y) for x, y in choose(t, 2))


def dmax(t):
    return max(gcd(x, y) for x, y in choose(t, 2))


def gcd_cap(t):
    return min(edge(x, y)*F((gcd(x, y)+9)//10, gcd(x, y)) for x, y in choose(t, 2))


def radius(t):
    a, b, c = t
    for h in range(2, isqrt(c)+1):
        if any((h*a+y*b) % c == 0 or (h*b+y*a) % c == 0 for y in range(-h, h+1)):
            return h
    raise ValueError(t)


def lines(c, h):
    return (1+(h-1)//5)*(1+(c-1)//(10*h))


@cache
def upper(t, central=True):
    a, b, c = t
    out = gcd_cap(t)
    if central and a == 1 and b <= 19 and c <= 19*b:
        out = min(out, F(1, 10*c))
    if a+b != c and dmax(t) <= 2:
        out = min(out, F(lines(c, radius(t)), 10*c))
    return out


def weak(t, central=True):
    return sum(edges(t)[1:]) - upper(t, central) < STEP


def base_candidates():
    ratios = {F(x, y) for x in range(1, 157) for y in range(1, 156//x+1)
              if x != y and gcd(x, y) == 1 and edge(x, y) < LOW}
    out = set()
    for r, s in choose(ratios, 2):
        m = lcm(r.denominator, s.denominator)
        out.add(primitive((m, int(m*r), int(m*s))))
    assert len(ratios) == 66 and len(out) == 2121
    assert min(sum(edges(t))-gcd_cap(t) for t in out) == BASE
    loose = {t for t in out if sum(edges(t)[1:]) < BASE}
    assert len(loose) == 16 and min(sum(edges(t)[1:]) for t in loose) == F(3, 200)
    print("ratios / base / top-two alone fail / least", len(ratios), len(out), len(loose), BASE)
    return out


def compress(low):
    # Only nonadditive triples can occur here.
    fallback = {t for t in low if dmax(t) >= 3 and t[0]+t[1] != t[2] and weak(t, False)}
    out = set(fallback)
    work = Counter()
    for c in range(4, 400):
        u = max(lines(c, h) for h in range(2, isqrt(c)+1))
        budget = STEP + F(u, 10*c)
        rows = sorted((edge(x, c), x) for x in range(1, c) if gcd(x, c) <= 2)
        for i, (v, x) in enumerate(rows):
            if 2*v >= budget:
                break
            work["first edge"] += 1
            for w, y in rows[i+1:]:
                if w+v >= budget:
                    break
                a, b = sorted((x, y))
                if a+b == c or gcd(a, b, c) != 1 or gcd(a, b) > 2:
                    continue
                work["admissible pairs"] += 1
                q = (a, b, c)
                gap = w + max(v, edge(a, b)) - STEP
                if gap >= F(u, 10*c) or gap >= gcd_cap(q):
                    continue
                work["radius tests"] += 1
                if weak(q, False):
                    out.add(q)
    relaxed = {q for q in out if weak(q)}
    assert (len(fallback), len(out), len(relaxed), max(q[-1] for q in relaxed)) == (7, 1251, 1196, 90)
    print("finite work", dict(work))
    print("gcd>=3 / pre-central / relaxed / maximum c", len(fallback), len(out), len(relaxed), max(t[-1] for t in relaxed))
    return out, relaxed


def extend(E, seeds, use_last=False):
    graph = defaultdict(set)
    for t in E:
        for x, y in choose(t, 2):
            graph[F(y, x)].add(F(sum(t)-x-y, x))
    def allowed(t):
        a, b, c = primitive(t)
        return a+b == c or (a, b, c) in E
    output = set()
    for t in seeds:
        x, y = t[-2:] if use_last else t[:2]
        r = F(y, x)
        for v in graph[r] | {r+1, r-1}:
            s = primitive(tuple(z*v.denominator for z in t)+(x*v.numerator,))
            if len(set(s)) == len(s) and all(allowed(q) for q in choose(s, 3)):
                output.add(s)
    return output


def chain(E):
    S = E
    for _ in range(3):
        A, B = extend(E, S), extend(E, S, True)
        assert A == B
        yield A
        S = A


def witness(t, central=True):
    def score(q):
        start = sum(edges(q))-upper(primitive(q), central)
        choices = [max((edge(x, y)+edge(x, z)-upper(primitive((x, y, z)), central), y, z)
                       for y, z in choose(q, 2)) for x in t if x not in q]
        return start + sum(v for v, _, _ in choices), q, tuple((y, z) for _, y, z in choices)
    return max(score(q) for q in choose(t, 3))


def first_conjunct():
    # No intersection integrals for three or more speeds in this function.
    low = base_candidates()
    loose, relaxed = compress(low)
    aux = extend(loose, loose)
    fails = sorted(t for t in aux if witness(t, False)[0] < BASE+STEP)
    print("without central bound / failed four-set certificates", len(aux), len(fails), fails[:5])
    a, b, c = chain(relaxed)
    assert [len(a),len(b),len(c)] == [267,7,0]
    data = {"relaxed":sorted(relaxed)}
    for n, S, target in [(4, a, F(31, 1008)), (5, b, F(1957, 42900))]:
        W = {t:witness(t) for t in S}
        assert min(z[0] for z in W.values()) == target >= BASE+(n-3)*STEP
        data["witness"+str(n)] = [(t,q,ij,str(v)) for t,(v,q,ij) in sorted(W.items())]
        print(n, len(S), "minimum", target, "attained at", sorted(t for t in W if W[t][0]==target))
    print("6",len(c))
    print("good",[(n,str(1-F(n,10)+BASE+(n-3)*STEP)) for n in (8,10,11)])
    return data, low, relaxed, a, b


def meet(t):
    """Auxiliary exact calculation for the second conjunct only."""
    c = max(t)
    length = F()
    for k in range(c):
        left, right = F(-1), F(1)
        for v in t:
            if v == c:
                continue
            w = 20*((-v*k+c//2) % c - c//2)
            left = max(left, F(w-c,v))
            right = min(right, F(w+c,v))
        length += max(right-left, 0)
    return length/(20*c)


def actual(t):
    return sum((-1)**j*meet(q) for j in range(2,len(t)+1) for q in choose(t,j))


def sweep(t):
    """Independent audit on integer endpoints; returns saving and intersection."""
    h = lcm(*t)
    marks = []
    for x in t:
        for k in range(x):
            for s in [1,-1]:
                marks.append((((20*k+s)*(h//x)) % (20*h),-s))
    last = excess = full = 0
    active = len(t)
    for y, change in sorted(marks)+[(20*h,0)]:
        excess += (y-last)*max(active-1,0)
        full += (y-last)*(active==len(t))
        last, active = y, active+change
    assert active == len(t)
    return F(excess,20*h), F(full,20*h)


def second_conjunct(data, low, relaxed, a, b):
    exact = set()
    for q in relaxed:
        T = meet(q)
        assert T == sweep(q)[1] and T <= upper(q)
        if sum(edges(q)[1:])-T < STEP:
            exact.add(q)
    f4,f5,f6 = chain(exact)
    assert len(exact)==138 and max(q[-1] for q in exact)==90
    assert (len(f4),len(f5),len(f6)) == (37,5,0) and f4<=a and f5<=b
    print("exact counts",len(exact),len(f4),len(f5),len(f6),"c=90",sorted(t for t in exact if t[-1]==90))
    for S,t,val in [(f4,(1,14,16,18),F(31,1008)),(f5,(1,9,10,11,13),F(1957,42900))]:
        assert t in S and actual(t)==sweep(t)[0]==val
        print("attainment", t, val)
    data.update(exact=sorted(exact), exact4=sorted(f4), exact5=sorted(f5))
    for t in low:
        assert sweep(t)[0]>=BASE
    for t in a|b:
        assert sweep(t)[0]>=witness(t)[0]
    for x,y in choose(range(1,46),2):
        assert edge(x,y)==sweep((x,y))[1]
    print("audit sweeps: 990 pairs, 2121 base, 1196 relaxed triples, 274 relaxed sets")
    return data


def main():
    for f in ["5.1","F06","6.6"]:
        row = json.loads((HERE.parent/"tasks.json").read_bytes())[f]
        assert sha256(row["statement"].encode()).hexdigest()==row["statement_sha256"]
        if f=="5.1":
            t = row["statement"].split(" ∧\n    (∃ E :")[0]
            head = t[:t.index("    let gain :")] + t[t.index("    (∀ T : Finset"):]
        if f=="F06":
            assert row["statement"].startswith(head+" →\n")
    data = second_conjunct(*first_conjunct())
    out = (json.dumps(data,separators=(",",":"))+"\n").encode("ascii")
    print("certificate bytes / sha256", len(out), sha256(out).hexdigest())
    target = HERE/"cert.json"
    if sys.argv[1:]==["--emit"]:
        with target.open("xb") as f:
            f.write(out)
    else:
        assert sys.argv[1:]==[] and out==target.read_bytes()
        print("replay matched")


if __name__=="__main__":
    main()

