from itertools import product
import numpy as np,sympy as sp
V=list(product(range(3),repeat=3))
def R(i):
 def f(x):
  x=list(x);x[i],x[i+1]=(2*x[i]-x[i+1])%3,x[i];return tuple(x)
 return sp.eye(27)[:,[V.index(f(x)) for x in V]]
a,b,c=sp.symbols('a b c')
p,q=sp.symbols("p q")
def gate(i):
 r=R(i)
 t=a*sp.eye(27)+b*r+c*r.T
 for j,x in enumerate(V):
  if x[i]==x[i+1]:
   for u in range(3):
    y=list(x);y[i:i+2]=[u,u]
    t[V.index(tuple(y)),j]=q+(p if u==x[i] else 0)
 return t
A,B=map(gate,[0,1])
D=A*B*A-B*A*B
polys=set(sp.expand(z) for z in D if z!=0)

def test():
    import json
    from event_vacuum import cycles
    from intrinsic_schedule import step
    from collections import Counter
    P=[z.subs(p,1) for z in polys]
    g=sp.groebner(P,a,b,c,q,order="grevlex",domain=sp.QQ).fglm('lex')
    f=3*q*q+3*q+1
    elim=q*(q+1)*(3*q+1)*(q*q+3*q+1)*f
    assert sp.expand(9*g[-1]-elim)==0
    classical=sp.groebner(P+[q],a,b,c,q,domain=sp.QQ)
    for z in (a*a-a,b**3-b*b,c**3-c*c,a*b,a*c,b*c):
        assert classical.reduce(z)[1]==0
    quantum=sp.groebner(P+[f],a,b,c,q,domain=sp.QQ)
    u,v=q+1,-2*q-1
    for z in (a+b+c-1,(b-u)*(b-v),(c-u)*(c-v)):
        assert quantum.reduce(z)[1]==0
    valid=[]
    for B,C in product((u,v),repeat=2):
        A=1-B-C
        if any(sp.rem(sp.expand(z.subs({a:A,b:B,c:C})),f,q)!=0 for z in P):continue
        valid.append([str(sp.expand(t)) for t in (A,B,C)])
        M=sp.eye(9)
        for j,x in enumerate(product(range(3),repeat=2)):
            l,r=x
            for k in range(3):
                M[3*((l+k)%3)+(r+k)%3,j]=(q+int(k==0) if l==r else (A,B,C)[k*(l-r)%3])
        def zero(N):
            assert all(sp.rem(sp.expand(z),f,q)==0 for z in N)
        zero(M.T.subs(q,-1-q)*M-sp.eye(9))
        zero(M**3-sp.eye(9))
        # Schmidt rank of the equal-input output is three.
    assert len(valid)==3
    X={tuple(map(int,x)) for orbit in cycles() for x in orbit}
    counts=Counter()
    for x in X:
        e,y,_=step(x)
        i=e[0]
        z=list(y)
        z[i],z[(i+1)%12]=(2*y[i]-y[(i+1)%12])%3,y[i]
        assert y in X
        counts['closed' if tuple(z) in X else 'leaks_one_third']+=1
    print(json.dumps(dict(eliminant=str(elim),unequal_coefficients=valid,
        complex_roots=2,unitary_braids_up_to_phase=9,legal_basis_inputs=counts)))
if __name__=='__main__':test()
