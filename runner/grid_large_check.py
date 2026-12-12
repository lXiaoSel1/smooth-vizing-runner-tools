"""Arithmetic companion to B-grid-large.zh.md. No input or external packages."""
from fractions import Fraction as F
from math import isqrt


# Bounds for the merged arcs.
def core(m):
    return 1-F(m, 10)+F(3, 190)+F(7, 500)*(m-3)


assert core(8) == F(543, 1900)
assert core(11) > F(1, 40) and core(10) > F(1, 20)
assert core(8)-F(1, 4) == F(17, 475)
for n, hK, factor in ((11, F(1, 40), F(1, 4)), (10, F(1, 20), F(1, 10))):
    excess = F(n, 10)+hK-1
    assert factor == 2*excess and factor**2/2/(factor-excess) == factor


# Row norms, maximal minors, two units and merged unit.
B = 378
D2 = 3**9*39**16*49**2
T2 = 40**2*22*B**2*D2
T = isqrt(T2)+1
assert (T-1)**2 < T2 < T*T
assert T == 2609286180043468971676
assert 4800**2*30*D2 < T2
assert T > max(40, 50, 379)**3
assert core(8)*(F(1, 4000)-F(11, T)) > F(17, 950*T)
assert (core(8)-F(1, 10))*F(4, T) > F(17, 950*T)
print("core for m=8,10,11:", core(8), core(10), core(11))
print("D^2:", D2)
print("rank 10 integer threshold:", T)
print("two-component integer threshold:", isqrt(4800**2*30*D2)+1)
print("uniform strict duration:", F(17, 950*T))
