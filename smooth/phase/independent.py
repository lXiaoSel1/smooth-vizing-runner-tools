"""Independent, standard-library audit of pinned phase certificates.

For a fixed interval and phase the cost is a multilinear Boolean polynomial.
A subset zeta transform evaluates it on every binary word. Only integer and
rational arithmetic enter the verdict. No search or replay module is used.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parent
S = 10**10
MOD6 = [
    (8, (1, 2, 3), "f06f69da839b9b6d7a1f8a8d522bb90349a51090286c41fc1bc5bb89d7566af2", 70203464618704657),
    (9, (1, 2, 3), "7b4a3886ed3bebe2404492d18021ef68c4b44e00d9e340ee506e6c71a878d8fb", 69672444601580957),
    (10, (1, 2, 3), "d4398c1d0b0dd9e30fd7ae59d4f9923ecf97abe911cf8867c8df9f18c38142b7", 69383107758792098),
    (8, (1, 2, 3, 4, 6), "a3de94cdeb5561279918d08ea11bcdcb71d79676a0a2164bb7967ed94f1fa7cb", 70158836308309221),
    (9, (1, 2, 3, 4, 6), "ff01b4d890b92ee668d6087023d12520c02495de024fc6e9829f5c83eab60f05", 69559946411115651),
    (10, (1, 2, 3, 4, 6), "1b51e5b9777382e64a2e9149692edca80d7f4831ef6a63a61658f6390241d8f9", 69205576739575922),
    (8, (1, 2, 3, 4, 6, 9, 12), "33ba1279a22046e8206e4e90808f5a62058bd7ed6050f71f3f9a8598f06e717f", 70128765315210719),
]
MOD12 = [
    (8, (1, 2, 3), "5b92ecc39b16c3e36759cd5da34b163a213a6990302cb31ba3834b7e8c5146ce", 69784094677284247),
    (9, (1, 2, 3), "93c909d5f74b25628c59a3d1989f6920ab7f8df3f6ece4145a796f3db257f63b", 69498708210243294),
    (10, (1, 2, 3), "8af8924582379cf86471acc93cc0adb7e6be2c8b79d45d763a0939889ad24068", 69172986230230031),
    (10, (1, 2, 3, 4, 6), "85d807eee5edb6b8227091556109afd92dd94ba68df0e6237c53b12fddbea480", 69017064127453043),
]
AGGREGATE = [
    (8, (1, 2, 3), "193a4803dfa326555ce4228ee54d18677048ebc9816e7a483bebfd13ca6634a5", 70316957166248234),
    (9, (1, 2, 3), "4859a534c59092176f04ac2ae1ffa40a6f3ffcac901b2698d18f7e0278972bce", 70133908433100784),
]
CASES = ([(6, "phase", *case) for case in MOD6] +
         [(12, "phase", *case) for case in MOD12] +
         [(6, "aggregate", *case) for case in AGGREGATE])


def require(condition, label):
    if not condition:
        raise ValueError(label)


def log_bracket():
    # Integral of the geometric series from 0 to 1/2.
    n = 190
    lo = sum(F(1, j * 2**j) for j in range(1, n + 1))
    hi = lo + F(1, (n + 1) * 2**n)
    other = sum(F(2, j * 3**j) for j in range(1, 81, 2))
    require(other < lo < hi < other + F(9, 4 * 81 * 3**81), "log enclosure")
    return 1 - hi, 1 - lo


def enclose(coeff, s):
    a, b, c = coeff
    require(c > 0 and b + 2*c*s[0] > 0, "polynomial monotonicity")
    return tuple(a + u * (b + u*c) for u in s)


def bracket_text(interval, places=30):
    unit = 10**places
    lo, hi = interval
    return f"({lo*unit//1}, {-((-hi)*unit//1)}) / 10^{places}"


def support(d, offsets):
    return 1 | sum(1 << (d * h) for h in offsets)


def zeta(poly):
    values = list(poly)
    half = 1
    while half < len(values):
        for base in range(0, len(values), half * 2):
            for i in range(base, base + half):
                values[i + half] += values[i]
        half *= 2
    return values


def audit(P, mode, length, cuts, digest, expected_ceiling, s):
    name = f"L{length}-P{P}-D1_2_3-J{'_'.join(map(str, cuts))}-{mode}.json"
    data = (ROOT / name).read_bytes()
    require(sha256(data).hexdigest() == digest, name)
    cert = json.loads(data, parse_float=str)  # The search objective is ignored.
    require((cert["length"], cert["period"], cert["mode"], cert["divisors"],
             tuple(cert["cuts"]), cert["denominator"])
            == (length, P, mode, [1, 2, 3], cuts, S), "metadata")
    memory = 1 << length
    V = cert["potential"]
    require(len(V) == len(cuts) and all(
        len(v) == memory*P and all(type(i) is int for i in v) for v in V
    ), "potential dimensions and entries")
    limits = [F(1, a) for a in cuts] + [F(0)]
    widths = [a-b for a, b in zip(limits, limits[1:])]
    require(all(u > 0 for u in widths) and sum(widths) == 1, "cuts")
    poly = {(k, r): [0]*(memory*2) for k in range(len(cuts)) for r in range(P)}
    for f in poly.values():
        f[7] = -S
    # These sums are kept independent of the edge polynomials.
    cal = [[0, 0, 0] for _ in cuts]
    beta = Counter()
    counts = Counter()
    t_boundary = 0
    for k, tag, *args, w in cert["rows"]:
        require(all(type(i) is int for i in [k, *args, w]), "integral rows")
        counts[tag] += 1
        if tag in ("C", "A"):
            require(0 <= k < len(cuts), "local row")
            if tag == "C":
                require(not args, "C arity")
                for r in range(P):
                    poly[k, r][0] += w
                cal[k][0] += w
            else:
                r, h = args
                require(0 <= h <= length and 0 <= r < P, "A range")
                poly[k, r][1 | (1 << h)] += w * P
                cal[k][1 if h == 0 else 2] += w
            continue
        require(k == -1 and tag in ("T", "U"), "global row")
        a, d, *details = args
        require(a in cuts and d in (2, 3) and P % d == 0, "dilation")
        if tag == "T":
            c, *h = details
            require(a*d in cuts, "T cut")
            if mode == "phase":
                require(0 <= c < P//d, "T class")
                residues = [c]
            else:
                require(c == -1 and mode == "aggregate", "aggregate sentinel")
                residues = range(P//d)
            require(h == sorted(set(h)) and all(1 <= v <= length//d for v in h),
                    "T offsets")
            # For n = d*m, only floor(length/d) < m <= length is unpaired.
            for c in residues:
                t_boundary += d*abs(w)*sum(
                    m % (P//d) == c for m in range(length//d + 1, length + 1)
                )
                for j in range(cuts.index(a), len(cuts)):
                    poly[j, d*c][support(d, h)] += d*w
                for j in range(cuts.index(a*d), len(cuts)):
                    for r in range(c, P, P//d):
                        poly[j, r][support(1, h)] -= d*w
        else:
            require(not details and w >= 0 and 2*d <= length, "U conditions")
            beta[a*d] += w
            for f in poly.values():
                f[7] -= w
            for j in range(cuts.index(a), len(cuts)):
                for r in range(0, P, d):
                    poly[j, r][support(d, [1, 2])] += a*d*w

    # Walk every possible state and each of its two outgoing symbols.
    minima = []
    argmin = []
    edges = 0
    for k, v in enumerate(V):
        mins, witnesses = [], []
        for r in range(P):
            evaluated = zeta(poly[k, r])
            best = None
            for state in range(memory):
                src = memory*r + state
                for bit in (0, 1):
                    word = (state << 1) + bit
                    next_state = word % memory
                    dst = memory*((r+1) % P) + next_state
                    require(((word << 1) % (2*memory))//2 == next_state, "state join")
                    candidate = (evaluated[word] + v[dst] - v[src], word)
                    best = candidate if best is None else min(best, candidate)
                    edges += 1
            mins.append(best[0])
            witnesses.append(best[1])
        minima.append(mins)
        argmin.append(witnesses)
    require(edges == len(cuts)*P*2*memory, "edge count")
    require(minima == cert["phase_minimum"], "recorded minimum")
    M = sum(u*sum(row) for u, row in zip(widths, minima)) / P
    C = [sum(u*row[j] for u, row in zip(widths, cal)) for j in range(3)]
    coeff = [(C[0]-M)/S, C[1]/S, C[2]/S]
    tight = enclose(coeff, s)
    require(expected_ceiling-1 < 10**18*tight[0] < 10**18*tight[1] < expected_ceiling,
            "directed decimal rounding")
    print(name, digest, "edges", edges, "bound", bracket_text(tight))
    if length == 10 and (len(cuts) == 5 or P == 12):
        print("row census", dict(counts), "U", dict(sorted(beta.items())))
        print("segment calibration", cal, "C", list(map(str, C)))
        print("minimum by phase", minima, "M", M, "M/S", M/S)
        print("first witness words", argmin)
        spans = [max(v)-min(v) for v in V]
        print("potential spans", spans, "total", sum(spans))
        print("absolute bound for T lower endpoint discrepancy", t_boundary)
        print("coefficients", list(map(str, coeff)))
    if P == 6 and length == 10 and len(cuts) == 5:
        require(counts == {"C": 5, "A": 328, "T": 250, "U": 4}, "row census")
        require(beta == {8: 1, 9: 2, 12: 11466062, 18: 2}, "limsup weights")
        require(M == F(-19, 8), "edge slack")
        require(coeff == [F(v, 48000000000) for v in
                          (2847094817, -17804152218, 63064062578)], "target polynomial")
    if P == 12 and length == 10 and len(cuts) == 3:
        require(M == F(-28, 3) and beta == {6: 88160417, 9: 37890979}, "P12 costs")
        require(coeff == [F(v, 15000000000) for v in
                          (912497919, -5673855272, 19819053335)], "P12 polynomial")
    if P == 12 and length == 10 and len(cuts) == 5:
        require(counts == {"C": 5, "A": 656, "T": 500, "U": 5}, "P12 five segments")
        require(beta == {8: 2, 9: 34468112, 12: 5, 18: 5633376}, "P12 limsup weights")
        require(M == F(-7, 9), "P12 edge slack")
        require(coeff == [F(v, 360000000000) for v in
                          (21759547807, -136047511146, 476144850414)], "P12 linked polynomial")
    if length == 10 and (len(cuts) == 5 or P == 12):
        old = enclose([F(v, 180000000000) for v in
                       (11732102710, -71311096263, 242924807580)], s)
        difference = old[0]-tight[1], old[1]-tight[0]
        lower = {(6, 5): F(1480892, 10**9), (12, 3): F(15134825, 10**10),
                 (12, 5): F(166940463565, 10**14)}
        require(difference[0] > lower[P, len(cuts)], "improvement")
        print("previous bound", bracket_text(old), "decrease", bracket_text(difference))
    return edges


if __name__ == "__main__":
    s = log_bracket()
    print("s", bracket_text(s, 45))
    count = sum(audit(*case, s) for case in CASES)
    print("PASS", len(CASES), "certificates", count, "edges")
