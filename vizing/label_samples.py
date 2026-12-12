"""Independent checks on the finite Vizing label statements."""
import json
from pathlib import Path
from itertools import combinations
from collections import Counter
from hashlib import sha256

folder = Path(__file__).resolve().parent
data = {k:t for k,t in json.loads((folder/'tasks.json').read_bytes()).items() if k.split('.')[0] in {'4','8','9','10'}}
for k,v in data.items():
    print(k,sha256(v['statement'].encode()).hexdigest())
valid = lambda k: data[k]['statement'].split('let valid ',1)[1].split('rank e.1 < rank e.2)',1)[0]
agrees = lambda k: data[k]['statement'].split('let agrees ',1)[1].split('i ≠ j)',3)[0:3]
for k,v in data.items():
    if 'let valid ' in v['statement']:
        assert valid(k) == valid('4.2')
    if 'let agrees ' in v['statement']:
        assert agrees(k) == agrees('4.1')
edges=[(0,1),(1,5),(2,5),(3,6),(4,7),(2,8),(3,8),(4,8),
      (2,9),(3,9),(4,9),(5,6),(5,7),(6,7)]
vertices=range(10)
def mask(x):
    return sum(1<<v for v in x)
nbr=[1<<i for i in vertices]
for u,v in edges:
    nbr[u] |= 1<<v
    nbr[v] |= 1<<u
cov=[0]*1024
for x in range(1,1024):
    cov[x]=cov[x&(x-1)]|nbr[(x&-x).bit_length()-1]
def recv(x,t):
    return (x&t)!=0 or (cov[x]&t)==t
rows=list(map(mask,[[0],[4,5],[3,7],[6,9],[1,2,6],[1,3,8],[1,7,8],[1,4,9]]))
weighted=list(zip(map(mask,[[0],[2,9],[5,6,7],[4,8],[4,7],[3,6],[3,8]]),[5,4,2,2,2,2,2]))
assert sum(n for x,n in weighted)==sum(x.bit_count() for x in rows)==19
assert min(x.bit_count() for x in range(1024) if cov[x]==1023)==4
hist=Counter(sum(recv(x,t) for x in rows) for t in range(1,1024))
assert min(hist)==5
def flags(x):
    return [recv(x,t) for t in (1,192,256,512)]
excess=[]
for x in range(1024):
    assert sum(n for t,n in weighted if recv(x,t))<=5*x.bit_count()
    f=flags(x)
    if sum(f)>x.bit_count():
        assert sum(f)==x.bit_count()+1 and all(f[-2:]) and not (x&768)
        missed=28&~cov[x]
        assert missed
        assert all(all(flags(y)[-2:]) for y in range(1024) if y&missed)
        excess.append(x)
print("hist",dict(sorted(hist.items())),"excess",len(excess))
mins={}
for x in range(1024):
    f=flags(x)
    a,b=int(f[1]),sum(f[-2:])-int(all(f[-2:]) and not (x&768) and bool(28&~cov[x]))
    for i in range(a+1):
        for j in range(b+1):
            mins[i,j]=min(mins.get((i,j),10),x.bit_count())
assert all(mins[i,j]==i+j for i in range(2) for j in range(3))
print("costs",mins)
pairs=list(combinations(vertices,2))
missing=[(u,v) for u,v in pairs if not (nbr[u]&(1<<v))]
rescued=set()
for u,v in missing:
    for x in map(mask,combinations(vertices,3)):
        cover=cov[x]|((1<<v) if x&(1<<u) else 0)|((1<<u) if x&(1<<v) else 0)
        witness=(cov[x]==1023-(1<<v) and x&(1<<u)) or (cov[x]==1023-(1<<u) and x&(1<<v))
        assert (cover==1023)==bool(witness)
        if witness:rescued.add((u,v))
assert len(rescued)==len(missing)==31
print("critical",len(missing),"checks",len(missing)*120)
for r in [1,2,3]:
    xrows=[]
    def lift(x,j):
        return (x & 3) | ((x&1020)<<(j*8))
    for x in rows:
        xrows.append((x & 3)|sum(lift(x&1020,j) for j in range(r)))
    assert sum(x.bit_count() for x in xrows)==5+14*r
    states=set()
    for i in range(2+8*r):
        v=i if i<2 else (i-2)%8+2
        state=(sum(1<<j for j,x in enumerate(xrows) if x&(1<<i)),sum(1<<j for j,x in enumerate(rows) if not(cov[x]&(1<<v))))
        states|={(a|state[0],b|state[1]) for a,b in states}|{state}
    worst=min((a|(~b&255)).bit_count() for a,b in states)
    assert worst>=5
    print("synchronized",r,len(states),worst)

