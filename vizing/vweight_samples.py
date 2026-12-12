"""Enumerate small exact clique multicovers and the product layer bound."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from functools import lru_cache
def graphs(n):
    edges=list(combinations(range(n),2))
    for z in range(1<<len(edges)):
        h=[1<<i for i in range(n)]
        for i,(a,b) in enumerate(edges):
            if z>>i&1:
                h[a]|=1<<b
                h[b]|=1<<a
        yield h
def covers(g):
    c=[0]*(1<<len(g))
    for x in range(1,len(c)):
        c[x]=c[x&(x-1)]|g[(x&-x).bit_length()-1]
    return c
def gamma(g):
    c=covers(g)
    return min(i.bit_count() for i,v in enumerate(c) if v==len(c)-1)
def prod(g,h):
    return [(h[j]<<(i*len(h)))|sum(1<<(k*len(h)+j) for k in range(len(g)) if g[i]>>k&1)
            for i in range(len(g)) for j in range(len(h))]
def cliques(g):
    return [x for x in range(1,1<<len(g)) if all(not(x>>i&1) or x&g[i]==x for i in range(len(g)))]
ncover=nrows=npartners=0
for r in range(1,5):
    for g in graphs(r):
        k=gamma(g)
        c=covers(g)
        C=cliques(g)
        partners=[(gamma(h),gamma(prod(g,h))) for s in range(3) for h in graphs(s)]
        for n in range(1,6):
            for cs in combinations_with_replacement(C,n):
                deg={sum(x>>j&1 for x in cs) for j in range(r)}
                if len(deg)>1 or 0 in deg:continue
                a=deg.pop()
                assert n>=a*k
                ncover+=1
                for x,nb in enumerate(c):
                    assert sum(bool(x&t) or t&nb==t for t in cs)<=(n-a*k+a)*x.bit_count()
                    nrows+=1
                for h,j in partners:
                    assert n*h<=(n-a*k+a)*j
                    npartners+=1
print('covers, rows, products',ncover,nrows,npartners)
for m in [1,2,3]:
    edges=list(combinations(range(2*m),2))
    G=[sum(1<<i for i,e in enumerate(edges) if set(a)&set(e)) for a in edges]
    C=cliques(G)
    stars=[sum(1<<i for i,e in enumerate(edges) if u in e) for u in range(2*m)]
    assert all(s in C for s in stars)
    assert all(sum(s>>j&1 for s in stars)==2 for j in range(len(G)))
    @lru_cache(None)
    def tau(rem):
        if rem==0:return 0
        return 1+min(tau(rem&~s) for s in C if (rem&-rem)&s)
    a=tau((1<<len(G))-1)
    assert gamma(G)==m and (a>m)==(m>=3)
    print('m, vertices, gamma, largest clique, min ordinary cover',m,len(G),gamma(G),max(x.bit_count() for x in C),a)

