"""Nearest-link gauge gradient parity-paired Laurent symbol checks."""
from itertools import product
import sympy as s
z=s.symbols('x y z',nonzero=True)
col=s.Matrix([v-1 for v in z])
star=lambda A:A.T.xreplace({v:1/v for v in z})
lam=[2-v-1/v for v in z];L=sum(lam)
T=L*s.eye(3)-col*star(col)
R=s.Matrix(3,3,lambda i,j:0 if i==j else sum(
    s.LeviCivita(i,k,j)*(z[i]+1)*(1+1/z[j])*(z[k]-1/z[k])/8 for k in range(3)))
f=s.prod([(2+v+1/v)/4 for v in z])
Z=s.zeros(3)
def eq(A,B):return all(s.expand(a-b)==0 for a,b in zip(A,B))
assert eq(R,star(R))
assert eq(R*col,s.zeros(3,1))
assert eq(R**2,f*T) and eq(T*R,L*R) and eq(T*T,L*T)
print("exact Laurent Ward, adjoint, and square identities passed")
eta=s.Rational(1,2**20)
r2=(eta*s.Rational(7,2)*s.Rational(55,729))**2*12**11
assert r2<s.Rational(22,100)**2
print("real perturbation relative norm <",float(s.sqrt(r2)))
for p in product((1,-1),repeat=3):
    if p==(1,1,1):continue
    Zp=dict(zip(z,p))
    assert R.subs(Zp)==Z
    assert T.subs(Zp).rank()==2
print("real rank 2 at all seven previously doubled corners, per internal branch")
assert s.Matrix(T.subs(dict.fromkeys(z,-1))).applyfunc(lambda x:int(x)%3).rank()==1
print("characteristic-three side 2 has a diagonal rank-one obstruction")

# Independent F729 exhaustive check at side 13; basis F27 + i F27.
def a(x,y):return tuple((u+v)%3 for u,v in zip(x,y))
def k(x,c):return tuple(u*c%3 for u in x)
def m(x,y):
    b=[0]*5
    for i,u in enumerate(x):
        for j,v in enumerate(y):b[i+j]+=u*v
    for j in (4,3):b[j-3]-=b[j];b[j-2]+=b[j]
    return tuple(i%3 for i in b[:3])
O,I=(0,0,0),(1,0,0)
def pw(x,n):
    y=I
    for _ in range(n):y=m(x,y)
    return y
U=[x for x in product(range(3),repeat=3) if pw(x,13)==I]
iv={x:pw(x,12) for x in U}
lam={x:a((2,0,0),k(a(x,iv[x]),-1)) for x in U}
eps={(i,j,l):int(s.LeviCivita(i,l,j)) for i,j,l in product(range(3),repeat=3)}
def m6(x,y):return a(m(x[0],y[0]),k(m(x[1],y[1]),-1)),a(m(x[0],y[1]),m(x[1],y[0]))
def sub6(x,y):return tuple(a(b,k(c,-1)) for b,c in zip(x,y))
n_iso=0
for zz in product(U,repeat=3):
    u,v,w=map(lam.get,zz);s1=a(a(u,v),w);s2=a(a(m(u,v),m(u,w)),m(v,w));s3=m(m(u,v),w)
    h=a(pw(s3,2),k(pw(s2,3),2))
    d=[a(x,k(I,-1)) for x in zz]; d0=[a(iv[x],k(I,-1)) for x in zz]
    K={}
    for i,j in product(range(3),repeat=2):
        t=a(k(s1,int(i==j)),k(m(d[i],d0[j]),-1))
        if i==j:b=O
        else:
            l=3-i-j
            b=k(m(m(m(a(zz[i],I),a(iv[zz[j]],I)),a(zz[l],k(iv[zz[l]],-1))),h),2*eps[i,j,l])
        K[i,j]=(a(t,k(b,2)),b)
    phys=any(sub6(m6(K[i,k0],K[j,l]),m6(K[i,l],K[j,k0]))!=(O,O) for i,j in ((0,1),(0,2),(1,2)) for k0,l in ((0,1),(0,2),(1,2)))
    assert phys == (zz!=(I,)*3)
    n_iso+=s1==O and phys
print("side",len(U),"exact nonhomogeneous full quotient rank",len(U)**3-1,"including",n_iso,"isotropic momenta")
