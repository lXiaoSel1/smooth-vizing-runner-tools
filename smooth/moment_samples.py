from math import *
from cmath import phase
from itertools import product
from fractions import Fraction as Q
X=100000
N=X-1;L=log(X);R=log(L);s=1-log(2);W=log(R/(20*log(R)))
lp=[0]*(X+1)
for i in range(2, X+1):
 if not lp[i]:
  for j in range(i,X+1,i):lp[j]=i
A=[[]]*(X+1)
for i in range(2,X+1):
 p=lp[i]; A[i]=A[i//p]+[p]
P=[p for p in range(2,N+1) if lp[p]==p and X<p*p];S=[0]+[int(lp[n]**2<=X) for n in range(1,X+1)]
B=[0]+[(S[n-1]-s)*(S[n+1]-s) for n in range(1,X)]
print("C305 D,W",fsum(B[n] for p in P for n in range(p,X,p))/X,W)
E=M=ct=0
for p in P:
 for d in range(1,1+min(int(L),N//p)):
  m=d*p;h=N//m; M+=h;ct+=1
  E+=fsum(B[n] for n in range(m,X,m))**2/h
print("C302",ct,M/X,E/X)
u=[0]+[log(n)/L for n in range(1,X+1)];c=2/9
Z=[fsum(u[p]**2 for p in a)-.5 for a in A];G=[fsum(u[p]*(u[p]-c) for p in set(a) if p**3>X) for a in A]
z=[0,0]+[Z[n-1]*Z[n+1] for n in range(2,X)]
I=[p for p in range(2,round(X**.33334)+7) if p**3<=X and p==lp[p]]
w=[u[p]*(u[p]-c) for p in range(X+1)];mu=fsum(w[p]/p for p in I)
V=N*fsum(w[p]**2/p for p in I)+2*fsum(abs(w[p]) for p in I)**2
df=fsum(1-fsum(u[p] for p in set(A[n])) for n in range(1,X))
print("C402",abs(fsum(z[n]*(Z[n]+.5-G[n]-c-mu) for n in range(1,X)))/X,(sqrt(fsum(y*y for y in z)*V)+df)/X,df/X)
print("C403 C404",*[fsum(z[n]*F[n] for n in range(2,X))/X for F in [G,Z]])
for i in [0,6]:
 H=[]
 for k,b in enumerate([1,sqrt(2),sqrt(3)]):
  y=(1/(i+4))**b
  H.append([prod((1-y*u[p])**(2-y) for p in A[n-1+k]) for n in range(2,X)])
 av=[fsum(h)/(N-1) for h in H]
 print("C406",i,fsum(prod(v-a for v,a in zip(vs,av)) for vs in zip(*H))/(N-1))
print("C407",*[max(abs(fsum(phase(1-(2+eps*1j)*u[p])+pi*(u[p]>.5) for p in a)) for a in A if all(abs(u[p]-.5)>sqrt(eps) for p in a)) for eps in [.01,.0001,1e-8]])
print("C303 C304",.005*(1+log(2)),.016*(1-log(1.6)),.00005-(.01*31/32-.00875)/(4*pi))
print("C403 C404",1/4400+1/1296,log(2)/96)
weights=sorted(a+b*sqrt(2)+c*sqrt(3) for a,b,c in product(range(21),repeat=3))
print("C405",len(weights),min(b-a for a,b in zip(weights,weights[1:])))
ct=0
for h in range(1,6):
 for a in product(((0,0),(0,1),(1,0),(1,1)),repeat=h):
  for s in [Q(-1,7),Q(0),Q(2,7),Q(1),Q(3,2)]:
   kval=sum(f*F*(s if g+G==0 else 0 if g+G==1 else 1-s) for f,g in a for F,G in a)
   af=sum(f-s for f,g in a);bg=sum(g-s for f,g in a);cc=sum((f-s)*(g-s) for f,g in a)
   assert kval==s*(1-s)*(s*h+af)**2+(cc+s*bg)**2
   ct+=1
print("C301",ct)
ct=0
for Z in [-1,0,2,6,180]:
 for u in [.1,.52,1,1.2,3]:
  fsum1=fsum2=l=0
  for h in range(1,101):
   if len(set(A[h]))==1:l+=log(lp[h])
   assert l<=2*h
   v=u**sum(p<=Z for p in set(A[h]))
   fsum1+=v;fsum2+=v/h
   assert fsum1*log(h)<=7*h*fsum2
   ct+=1
print("C306",ct)
ct=0
for I in [[],[2],[3,11,101],[2,7,101,103]]:
 for w in product([Q(-3,2),Q(0),Q(5,3)],repeat=len(I)):
  mu=sum(x/p for p,x in zip(I,w)); v=sum(x*x*(Q(1,p)-Q(1,p*p)) for p,x in zip(I,w))
  T=0
  for h in range(101):
   if h:T+=(sum(x for p,x in zip(I,w) if h%p==0)-mu)**2
   assert abs(T-h*v)<=2*sum(map(abs,w))**2;ct+=1
print("C401",ct)
