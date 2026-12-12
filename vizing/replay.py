"""Check the public rectangular cuts against rows formed directly from the 7.15 statement.
All class totals are eliminated, and J has one variable per direction.
No author checker or LP package is used.
"""
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
from collections import Counter

bundle=Path(__file__).resolve().with_name('boxes.json').read_bytes()
assert sha256(bundle).hexdigest()=='96506fe586614fb74c93c4c00188222e7a00d187ad7c473a6c7f78fa1cfb74b4'
data=json.loads(bundle)
cuts=data['tree']
d=Q(1401,2000)
t=3*d-2
cap=Q(251,500)
class Aff(dict):
    def __add__(a,b):
        out=Aff(a)
        for k,h in (b if isinstance(b,Aff) else {'':b}).items():
            out[k]=out.get(k,0)+h
        return out
    __radd__=__add__
    def __mul__(a,u):
        assert isinstance(u,(int,Q))
        return Aff((k,h*u) for k,h in a.items())
    __rmul__=__mul__
    def __neg__(a):return a*(-1)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
def var(label):return Aff({label:1})
def ratio(x):return (d-x)/(1-x)
def costs(x,y,l):
    return [1-y,2-3*y/2-l/2,3-2*y-2*l/3-ratio(x),4-5*y/2-5*l/6-9*ratio(x)/4]
def den(c,y,s):
    b=Q(7,72*(c-1))
    return Q(7,12)*(y-Q(7,12))+(Q(119,144)-b)*(1-y)+b*s
def update(x,Y,L,U):
    for c,s in enumerate(costs(x,Y[1],U)[1:],2):
        if s>0 and all(den(c,y,s)>0 for y in Y):
            L=min(L,max((t+y)/den(c,y,s) for y in Y))
    return L
def init(Y):return min(4*(t+Y[1])/(2-Y[1]),2*ratio(Y[0]))
def make(P,Qbox):
    L,U=init(Qbox),init(P)
    for _ in range(2):
        L,U=update(P[0],Qbox,L,U),update(Qbox[0],P,U,L)
    p,q,w=map(var,'pqw')
    rows={1:p-P[1],2:P[0]-p,3:q-Qbox[1],4:Qbox[0]-q,5:q-p,6:p-q-t,7:p+q-w-d}
    for i,(a,b) in enumerate(((0,0),(1,1),(1,0),(0,1)),8):
        rows[i]=(1 if a==b else -1)*(p*Qbox[b]+q*P[a]-w-P[a]*Qbox[b])
    # k=sum K and ell=sum C are identities, with no free aggregate coordinates.
    for i in range(12,20):rows[i]=Aff()
    for b,(x,y,X,Y,l,u) in enumerate(((p,q,P,Qbox,L,U),(q,p,Qbox,P,U,L))):
        x0,x1=X;y0,y1=Y
        def letter(h):return var(h+str(b))
        M=lambda i,j:var('m%d%d'%((j,i) if b else (i,j)))
        e,j,h,eta,z,xi,mu,J=map(letter,['e','j','h','eta','z','xi','mu','J'])
        K,C,T,I=[[letter(s+str(i)) for i in range(3)] for s in 'KCTI']
        k=sum(K)
        for idx,vv in enumerate([y-w-e+j,w+2*e-j,d-y-e]):
            a=26-6*b+idx*2
            rows[a]=sum(M(i,idx) for i in range(3))-vv
            rows[a+1]=-rows[a]
        rows[49+b]=e+j+k+2*sum(C)+h+(2-x1)*eta-t-x+y
        rows[51+b]=z+xi-j
        rows[53+2*b]=sum(T)-w+z
        rows[54+2*b]=-rows[53+2*b]
        for i in range(3):
            a=57+9*b+3*i
            rows[a]=I[i]-T[i]
            rows[a+1]=I[i]-K[i]
            rows[a+2]=T[i]-M(i,1)
        rows[77+2*b]=M(0,0)+T[0]+T[1]-w
        rows[78+2*b]=M(0,0)+M(0,1)-xi+T[1]-w
        rows[82+3*b]=mu-e
        rows[83+3*b]=mu-j
        rows[87+b]=M(0,0)+M(0,1)+M(1,0)-w-mu-var('xi'+str(1-b))
        rows[90+b]=J-z-y*(t+y0+y1)+w+y0*y1
        for c,s in enumerate(costs(x0,y1,u),1):
            r=2*s-1+y0
            assert s>0 and r>0
            a=97+6*(c-1)+24*b
            rows[a]=r*(w-z-sum(I))-J-(2*c-1)*d*eta
            rows[a+1]=r*(T[1]+T[2]-I[1]-I[2])-J-(2*c-1)*(d+t+y1-x0*(2-y1))*eta
        rows[142+b]=M(0,1)+2*M(0,2)-K[0]-C[0]-x+w-x1*eta
        X0=M(1,2)+M(2,2)-C[1]-C[2]
        F=M(2,1)+M(2,2)-K[2]
        for a,scale,slope in [(148,2,3),(150,1,1)]:
            rows[a+b]=scale*(1-y)-slope*(x-w)+(scale-slope*x1)*eta+scale*(1-y1)*var('eta'+str(1-b))-scale*X0-F
        rows[154+b]=d-y+w+e-j-k-3*h-(1-y+eta)*l
    assert len(rows)==93
    return rows
stats=Counter()
used=set()
margins=[]
def visit(tree,P,Qbox,path=''):
    tag=tree[0]
    if tag.startswith('split_'):
        axis=0 if tag=='split_p' else 1
        assert tag in ('split_p','split_q')
        initial=[P,Qbox]
        a,b=initial[axis]
        c=Q(*tree[1])
        assert a<c<b
        initial[axis]=(a,c)
        visit(tree[2],*initial,path+'L')
        initial[axis]=(c,b)
        visit(tree[3],*initial,path+'R')
        return
    stats[tag]+=1
    if tag!='farkas':
        assert P[1]<Qbox[0] or P[0]-Qbox[1]>t or P[0]+Qbox[0]-P[0]*Qbox[0]>d
        return
    rows=make(P,Qbox)
    ray=tree[1]
    total=Aff()
    for i,f in ray:
        assert isinstance(f,int) and f>0
        total+=rows[i+1]*f
        used.add(i+1)
    assert total['']>0 and min(total.values())>=0
    margins.append(total[''])
visit(cuts,(Q(0),cap),(Q(0),cap))
assert len(margins)==97 and sum(stats.values())==122
assert used==set(data['used'])
print(stats,'support',len(used),'minimum constant',min(margins))
# 7.B scalar obstruction, direct evaluation with the substituted density.
d=Q(71,100); t=3*d-2
p=q=Q(2,5); w=p*q
eta=Q(19,260); J=Q(63,1300); L=Q(103,100)
m=[[Q(v,1300) for v in row] for row in [(192,8,112),(8,8,192),(112,192,99)]]
assert all(m[i][j]==m[j][i]>=0 for i in range(3) for j in range(3))
T=[m[i][1] for i in range(3)]
assert p-q<=t and p+q-w<=d and 3*d<2+w
assert list(map(sum,m))==[q-w,w,d-q] and sum(T)==w
assert m[0][0]+T[0]+T[1]<=w and m[0][0]+m[0][1]+m[1][0]<=w
assert m[0][1]+2*m[0][2]<=p-w+p*eta
assert (2-p)*eta<=t+p-q and J<=q*(t+q-p)
assert d-q+w<=(1-q+eta)*L and L<=init((q,q))
for a,C in [(1,1-p),(2,2-3*p)]:
    assert (a+1)*(m[1][2]+m[2][2])>=(1-q+eta)*C+a*(1-q)*eta
for c,s in enumerate(costs(p,q,L),1):
    r=2*s-1+q
    assert c==1 or L*den(c,q,s)<=t+q
    assert max(r*w-(2*c-1)*d*eta,r*(T[1]+T[2])-(2*c-1)*(d+t+q-p*(2-q))*eta)<=J
print('7.B scalar obstruction',d,'target',(2+w)/3)

