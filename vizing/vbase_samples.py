"""Independent finite sanity checks for six relative and product bounds."""
from itertools import combinations,product
from collections import Counter
from functools import cache
from hashlib import sha256
from pathlib import Path

def family(A):
    return tuple(frozenset(C) for k in range(len(A)+1) for C in combinations(A,k))

@cache
def graphs(n):
    V=frozenset(range(n))
    rows=[]
    for E in family(list(combinations(V,2))):
        adj={x:frozenset(y for y in V if x==y or (min(x,y),max(x,y)) in E) for x in V}
        S=family(V)
        N={T:frozenset().union(*(adj[x] for x in T)) for T in S}
        pk={P for P in S if all(not adj[u]&adj[v] for u,v in combinations(P,2))}
        gm={T:min(len(P) for P in S if T<=N[P]) for T in S}
        rho={T:max(len(P) for P in pk if P<=T) for T in S}
        blocks={}
        clusters={}
        for T in S:
            blocks[T]=[]
            for Q in S:
                if len(Q)!=gm[T] or not T<=N[Q]: continue
                for f in product(*(Q&adj[v] for v in T)):
                    parts=tuple(frozenset(x for x,y in zip(T,f) if y==u) for u in Q)
                    blocks[T].append(parts)
            nbr=set(adj[v]&T for v in T)
            if all(not U&W for U,W in combinations(nbr,2)):
                clusters[T]=nbr
        rows.append((V,adj,S,N,pk,gm,rho,blocks,clusters))
    return rows

counts=Counter()
def check_one(G):
    V,adj,S,N,pk,gm,rho,blocks,clusters=G
    for T in S:
        assert blocks[T]
        for parts in blocks[T]:
            assert all(parts)
            for Q in family(parts):
                assert gm[frozenset().union(*Q)]==len(Q)
            for X in S:
                assert sum(P<=N[X] for P in parts)<=len(X)
            counts["1.1-partitions"]+=1
        assert 2*gm[T]<=len(T)+rho[T]
        counts["2.1-subsets"]+=1
        I=V-T
        if V and all(T<=adj[v] for v in T) and all(adj[v]&I=={v} for v in I):
            assert any(all(adj[v]&U=={v} for v in U) and gm[U]==gm[V] for U in S)
            counts["1.3-splits"]+=1
        for B in S:
            if N[T]|B==V:
                assert 2*gm[V]<=2*len(T)+len(B)+rho[V]
                counts["2.1-completions"]+=1

def check_two(G,H):
    V,adj,S,N,pk,gm,rho,blocks,clusters=G
    W,adjH,_,M,_,hh,qq,parts,_=H
    h,q=hh[W],qq[W]
    for D in family(list(product(V,W))):
        cover=set()
        for x,y in D:
            cover.update((a,y) for a in adj[x])
            cover.update((x,b) for b in adjH[y])
        for U,Cs in clusters.items():
            for T,lists in parts.items():
                if not all(z in cover for z in product(U,T)):continue
                for L in lists:
                    i=sum(len({y for x,y in D if x in C and y in M[T]}) for C in Cs)
                    j=sum(len({x for x,y in D if x in N[U]-U and y in P}) for P in L)
                    assert gm[U]*hh[T]<=i+j<=len(D)
                    counts["1.2-rectangles"]+=1
        if len(cover)!=len(V)*len(W):continue
        X={y:frozenset(u for u,v in D if v==y) for y in W}
        for P in pk:
            W0=V-N[P]
            a=sum(x in P for x,y in D)
            b=sum(x in N[P]-P for x,y in D)
            w=sum(x in W0 for x,y in D)
            assert len(P)*h<=a+b and len(P)*2*h<=2*a+b+len(P)*q
            counts["2.2-packings"]+=1
            for L in blocks[W0]:
                A=[sum(bool(U&X[y]) for y in W) for U in L]
                B=[sum(U<=N[X[y]] for y in W) for U in L]
                assert all(2*h<=2*i+j+q for i,j in zip(A,B))
                assert sum(A)<=w and sum(B)<=b+w
                assert gm[W0]*2*h<=3*w+b+gm[W0]*q
                counts["2.3-blockings"]+=1
assert __debug__
for n in range(5):
    for G in graphs(n):
        check_one(G)
        if n<=3:
            for m in range(3):
                for H in graphs(m): check_two(G,H)
for m in range(1,7):
    V=frozenset(range(2*m))
    outer=[frozenset(T) for T in combinations(V,m+1)]
    assert all(T&U for T,U in combinations(outer,2))
    for X in family(V):
        assert all(X&T for T in outer)==(len(V-X)<=m)
        counts["1.3-complements"]+=1
print(sha256(Path(__file__).read_bytes()).hexdigest())
print(dict(sorted(counts.items())))
