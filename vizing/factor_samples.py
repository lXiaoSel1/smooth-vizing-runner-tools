"""Local finite stress tests for 7.1--12 and 7.A/B. No archive or solver inputs."""
from itertools import combinations,product
from fractions import Fraction as R

def subs(S):
    return [set(a) for k in range(len(S)+1) for a in combinations(S,k)]

def image(A,S):
    return set().union(*(A[i] for i in S))

class Graph:
    def __init__(self,n,edges):
        self.V=V=set(range(n))
        self.N=N=[{i} for i in V]
        for i,j in edges:N[i].add(j);N[j].add(i)
        self.all=subs(V)
        self.cov={frozenset(A):next(B for B in self.all if A<=image(N,B)) for A in self.all}
        self.k=len(self.cov[frozenset(V)])
        self.pack=[A for A in self.all if all(len(A&n)<=1 for n in N)]
        self.P=self.pack[-1]
        self.u=len(self.P)
        self.two=[A for A in self.all if all(len(A&n)<=2 for n in N)]
        self.L=R(len(self.two[-1]),self.k)
        for A in self.all:
            ga=self.gamma(A)
            good=[B for B in subs(A) if 3*self.gamma(A-B)<=len(A-B)]
            assert any(B in self.two for B in good)
            assert min(map(len,good))>=len(A)-3*(len(A)+self.u-2*ga)

    def gamma(self,A):
        return len(self.cov[frozenset(A)])

def trial(G,H,D):
    V,W,P,Q=G.V,H.V,G.P,H.P
    T=[{h for h in W if (g,h) in D} for g in V]
    A=[{g for g in V if (g,h) in D} for h in W]
    x=list(map(len,A));y=list(map(len,T))
    M,k,l,u,v=len(D),G.k,H.k,G.u,H.u
    n=k*l;d=R(M,n);p=R(u,k);q=R(v,l);t=3*d-2
    assert 2000*M>1401*n and 3*M>=2*n+u*v and d>=p+q-p*q
    for S in H.all:
        i=max(len(U&S) for U in H.N)
        assert len(S)*(1-p)<=i*l*(d-p)
    E=[sum(x[j] for j in H.N[h])-k for h in W]
    J=[E[h]+x[h]-k+u for h in W]
    U=[V-image(G.N,A[h]) for h in W]
    b0=[E[h]+k-x[h] for h in W]
    xi=[E[h]+k-len(image(A,H.N[h])) for h in W]
    mu=[b0[h]-len(U[h]) for h in W]
    assert all(0<=xi[h]<=mu[h]<=min(J[h],E[h]) for h in W)
    for S in H.all:
        Z=W-image(H.N,S)
        I=H.cov[frozenset(Z)]
        parts={i:set() for i in I}
        for z in Z:parts[min(H.N[z]&I)].add(z)
        X=[image(A,part) for part in parts.values()]
        F=[V-image(G.N,Y) for Y in X]
        B=W-S-Z
        a=[len(R&S) for R in T];b=[len(R&B) for R in T];w=[len(R&Z) for R in T]
        m=[sum(g in R for R in F) for g in V];c=[sum(g in R for R in X) for g in V]
        K=[y[g]-a[g]-m[g] for g in V];L=[w[g]-c[g] for g in V]
        de=len(I)+len(S)-l
        for g in V:
            C={h for h in S-T[g] if H.N[h]<=image(H.N,T[g])}
            assert m[g]+c[g]<=len(I) and K[g]>=max(0,len(C)-de) and L[g]>=0
        om=sum(x[h]*max(0,len(H.N[h]&S)-1) for h in W)
        defects=sum(len(R)+u-2*G.gamma(R) for R in F)
        B0=(2*k-u)*de+sum(K)+2*sum(L)+defects
        es=sum(E[h] for h in S);js=sum(J[h] for h in S)
        assert 3*M-len(S)*k-l*(2*k-u)==es+js-2*om+B0+2*sum(len(y0)+G.gamma(F0)-k for y0,F0 in zip(X,F))
        if S in H.pack:
            assert es+js+B0<=3*M-len(S)*k-l*(2*k-u)
            assert (sum(a),sum(b),sum(w))==(len(S)*(k-u)-es+js,len(S)*u+2*es-js,M-len(S)*k-es)
        if S==Q:
            main=(a,b,w,K,L,de,B,Z,I,defects)
    a,b,w,K,L,de,B,Z,I,defects=main
    R0={h:next(A0 for A0 in G.pack if A0<=U[h] and len(A0)>=b0[h]-2*E[h]+xi[h] and
               all(H.N[h]<=image(H.N,T[g]) and not ((G.N[g]-{g})&image(A,H.N[h])) for g in A0)) for h in Q}
    assert all(u-len(R0[h])+xi[h]<=J[h] for h in Q)
    f=[sum(g in R0[h] for h in Q) for g in V]
    assert all(max(0,f[g]-de)<=min(f[g],K[g]) and f[g]<=b[g] for g in V)
    B1=image(G.N,P)-P;Z1=V-P-B1
    pp=sum(a[g] for g in P);pb=sum(b[g] for g in P);bp=sum(a[g] for g in B1)
    assert pp+sum(f[g] for g in P|B1)<=u*v
    assert pp+pb-sum(xi[h] for h in Q)+sum(f[g] for g in B1)<=u*v
    assert pb+sum(2*w[g]-K[g]-L[g] for g in P)<=u*len(I)
    Es=[sum(y[j] for j in G.N[g])-l for g in V]
    Ss=[2*Es[g]+y[g]-l+v for g in V]
    assert pp+pb+bp-u*v<=sum(mu[h] for h in Q)+sum(Es[g]+l-len(image(T,G.N[g])) for g in P)
    pairs=[(1,1-q),(2,2-3*q/2-H.L/2)]
    if p<1:
        Rr=(d-p)/(1-p)
        pairs.extend([(3,3-2*q-2*H.L/3-Rr),(4,4-5*q/2-5*H.L/6-9*Rr/4)])
    assert sum(f[g]*Ss[g] for g in V)<=l*sum(u-len(r0) for r0 in R0.values())+v*n*(t+q-p)
    j0=sum(min(f[g],de)*Ss[g] for g in V)
    for c0,s0 in pairs:
        assert all(s0*l<=Es[g]+c0*y[g] for g in V)
        c1=2*c0-1;s1=2*s0-1+q
        assert s1*l*sum(min(fi,de) for fi in f)<=j0+c1*M*de
        assert s1*l*sum(min(f[g],de) for g in V-P)<=j0+c1*n*(d+t+q-p*(2-q))*de
        if c0>1:
            beta=R(7,72*(c0-1))
            den=R(7,12)*(q-R(7,12))+(R(119,144)-beta)*(1-q)+beta*s0
            assert G.L*den<=t+q
    for th in [R(1,2),R(7,12),R(2,3),R(1)]:
        for S in G.two:
            assert th*(q-th)*len(S)*l+th*(2-th)*sum(Es[g] for g in S)+(th+min(th**2,2*(1-th)**2))*sum(y[g] for g in S)<=(t+q)*n
    if q<1:assert G.L<=min(4*(t+q)/(2-q),2*(d-q)/(1-q))
    assert M-pp-bp-sum(a[g] for g in Z1)-sum(K)-3*defects<=len(I)*G.L*k
    X0=R(sum(w[g]-L[g] for g in V-P),n);F0=R(sum(b[g]+w[g]-K[g] for g in Z1),n)
    for a0,c0 in [(1,1-p),(2,2-3*p)]:
        assert (1-q)*c0+c0*de/l+a0*(1-q)*R(u+G.gamma(Z1)-k,k)<=a0*X0+F0

def test():
    Gs=[Graph(n,edges) for n in range(1,4) for edges in subs(set(combinations(range(n),2)))]
    Gs.append(Graph(4,[(0,1),(1,2),(2,3),(3,0)]))
    checks=0
    for G,H in product(Gs,Gs):
        if len(G.V)*len(H.V)>8:continue
        for D in subs(set(product(G.V,H.V))):
            if not all(any((a==g and b in H.N[h]) or (b==h and a in G.N[g]) for a,b in D) for g,h in product(G.V,H.V)):continue
            trial(G,H,D)
            checks+=1
    print("graphs",len(Gs),"ordered placements",checks)
if __name__=='__main__':test()

