"""Recompute every integer inequality. No Lean syntax or network calls are executed."""
from pathlib import Path
from itertools import combinations_with_replacement as multi
from fractions import Fraction as F
from collections import Counter
import json

root=Path(__file__).resolve().parent
p=443
k=43
A=[1,2,3,4,5,6,7,8,9,10,12,71]
B=[1,2,3,4,5,6,7,8,9,10,135,150]
extra=[2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,21,24,27,28,32,35,46,56,63,
       126,153,162,202,214,217,218,219,220]
masks=(8,10)
def norm(a):
    t=a%p
    return min(t,p-t)

def cap(w,d,phases):
    inv=pow(d,-1,p)
    return max(sum(w[((s+j)*inv)%p] for j in range(k)) for s in phases)

def cells(t):
    v=(A,B)[t]
    for b in range(3):
        path=root/"seeds"/("Rows%d%d.json"%(t,b))
        rows=json.loads(path.read_bytes())
        assert len(rows)==48
        for n,(x,limits) in enumerate(rows):
            q=48*b+n
            r,s=divmod(q,12)
            num=int(x,16)
            assert num<65536**p and len(limits)==12
            w=[num>>(16*j)&65535 for j in range(p)]
            assert max(w)<=511 and sum(limits)<num%65535<=sum(w)
            def phases(i):
                if i==0: return [0]
                if i in (masks[t],11):
                    lo=(r if i==masks[t] else s)*37
                    return range(lo,min(lo+37,p))
                return range(p)
            got=[cap(w,d,phases(i)) for i,d in enumerate(v)]
            assert got==limits
            yield q,r,s,w,limits

def replay():
    out=[]
    def add(tag,q,r,s,w,cost,h,check=True):
        gap=sum(w)-cost
        if check: assert gap>511*(h-1)
        out.append(dict(tag=tag,q=q,r=r,s=s,W=sum(w),cost=cost,gap=gap,h=h))
    for q,r,s,w,c in cells(0):
        add("original A",q,r,s,w,sum(c),2)
        cp=sum(c[i] for i in [0,1,2,5,8,11])+2*max(c[3],c[7])+4*max(c[i] for i in [4,6,9,10])
        add("alphabet A",q,r,s,w,cp,2)
    for q,r,s,w,c in cells(1):
        add("original B",q,r,s,w,sum(c),4)
        other=[cap(w,d,range(p)) for d in [12,14,16]]
        anchors=c[0]+c[10]+c[11]
        cost=anchors+8*max(c[1:9])+max(c[1:10]+other)
        add("alphabet B",q,r,s,w,cost,3)
        swap=max(cap(w,d,range(p)) for d in extra)
        cost=anchors+sum(c[j] for j in [1,2,3,5,6,7,8])+2*swap
        add("alphabet D",q,r,s,w,cost,1)
        cost=anchors+9*max(c[1:10])
        add("C before",q,r,s,w,cost,1,False)
        if q==45:
            assert (r,s,w[180],sum(w))==(3,9,158,45984)
            w=w.copy()
            w[180]+=267
            ph=[range(p) for _ in range(12)]
            ph[0]=[0]
            ph[10]=range(37*r,37*(r+1))
            ph[11]=range(37*s,37*(s+1))
            c=[cap(w,d,ph[i]) for i,d in enumerate(B)]
            assert max(w)<=511 and sum(w)==46251 and c==[0,5076,5081,4983,5122,5118,5053,4979,5109,5122,0,0]
            cost=c[0]+9*max(c[1:10])+c[10]+c[11]
            assert sum(w)-cost==153
        add("alphabet C",q,r,s,w,cost,1)
    for tag in sorted({z["tag"] for z in out}):
        zz=[z for z in out if z["tag"]==tag]
        assert len(zz)==144
        lo=min(zz,key=lambda z:z["gap"])
        fail=[z["q"] for z in zz if z["gap"]<=511*(z["h"]-1)]
        assert fail==([45] if tag=="C before" else [])
        print(tag,'min gap',lo["gap"],'at cell',(lo["r"],lo["s"]),'W',lo["W"],'cost',lo["cost"],'fails',fail)
    return out

scales={a: [norm(b*pow(a,-1,p)) for b in range(222)] for a in range(1,222)}
def orbit(d):
    # A lexicographic minimum must begin with 1, so one entry maps to ±1.
    return min(tuple(sorted(scales[a][b] for b in d)) for a in set(d))
def count_classes():
    classes={}
    aa=[(1,2,3,6,9,71)+t+u for t in multi([4,8],2) for u in multi([5,7,10,12],4)]
    bb=[(1,135,150)+t for t in multi(range(2,10),9)]
    bb.extend((1,135,150)+t+(u,) for t in multi(range(2,10),8) for u in (10,12,14,16))
    cc=[(1,135,150)+t for t in multi(range(2,11),9)]
    dd=[(1,2,3,4,6,7,8,9,135,150)+t for t in multi(extra,2)]
    assert [len(aa),len(bb),len(cc),len(dd)]==[105,37180,24310,561]
    for name,h,seq in [('A',2,aa),('B',3,bb),('C',1,cc),('D',1,dd),('old B',4,[B])]:
        key={orbit(d) for d in seq}
        print(name,'orbits',len(key),'new to running union',len(key-classes.keys()),'distinct',sum(len(set(d))==12 for d in key))
        for x in key: classes[x]=max(h,classes.get(x,0))
    assert classes[orbit(A)]>=2 and classes[orbit(B)]>=4
    print("distinct orbits",len(classes),"guarantees",sorted(Counter(classes.values()).items()))
    print("all-distinct-slope orbits",sum(len(set(d))==12 for d in classes))

def continuous():
    for h in range(1,5):
        threshold=F(h+12*k,16*h+12*p*2)
        print("h",h,"positive below",threshold)
        for r in (F(1,21),F(43,886),F(5,103)):
            assert 2*p*r<44
            val=(h*(1-16*r)-12*max(F(),2*p*r-k))/p
            print(r,val)
            if r==F(5,103): assert val==F(23*h-12,45629)
    # Open arcs only. For left endpoint t and length 43+delta, the
    # 44th integer exists iff frac(t)>1-delta. Include exact endpoints.
    n=103;delta=F(1,n)
    for start in (-900,-1,0,420,443):
        for y in range(n*3):
            t=start+F(y,3*n)
            arc=[m%p for m in range(start,start+46) if t<m<t+43+delta]
            assert len(arc)==43+int(y>3*(n-1))
            assert arc[:43]==[(start+j+1)%p for j in range(43)]
    print("strict endpoint tests",5*n*3)
    # Length 43 closed would contain 44 integers. R04 has width only 43.
    assert len(range(44))==44
    print("PASS")

if __name__=="__main__":
    replay()
    count_classes()
    continuous()
