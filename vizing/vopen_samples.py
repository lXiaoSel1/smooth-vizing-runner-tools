from itertools import combinations
def graphs(n):
    e=list(combinations(range(n),2))
    for f in range(1<<len(e)):
        g=[1<<j for j in range(n)]
        for k,(u,v) in enumerate(e):
            if f>>k&1:
                g[u]|=1<<v;g[v]|=1<<u
        yield g
def gamma(g):
    p=set(g); p={a for a in p if not any(a!=b and a|b==b for b in p)}
    target=(1<<len(g))-1
    if not target:return 0
    for k in range(1,len(p)+1):
        for c in combinations(p,k):
            m=0
            for t in c:m|=t
            if m==target:return k
def box(g,h):
    return [(b<<(len(h)*i))|sum(1<<(k*len(h)+j) for k in range(len(g)) if a>>k&1)
            for i,a in enumerate(g) for j,b in enumerate(h)]
def pairs(ns,ms,four):
    t=e=0
    for n in ns:
        for g in graphs(n):
            a=gamma(g)
            if four and a!=4:continue
            for m in ms:
                for h in graphs(m):
                    b=gamma(h);c=gamma(box(g,h))
                    assert c>=a*b
                    t+=1;e+=c==a*b
    print(t,e)
pairs([4,5],range(1,4),True)
pairs(range(4),range(4),False)
