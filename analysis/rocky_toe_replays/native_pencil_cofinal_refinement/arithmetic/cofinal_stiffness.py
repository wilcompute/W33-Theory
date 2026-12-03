"""Exact checks for the symmetric characteristic-three cofinal stiffness."""
from itertools import product
import sympy as s

x,u,v,w=s.symbols('x u v w')
p=(x-4)**3-10*(x-4)+1
A=s.Matrix([[0,0,23],[1,0,-38],[0,1,12]])
assert s.expand(A.charpoly(x).as_expr()-p)==0
assert all(p.subs(x,i)%3 for i in range(3))
intervals=((0,1),(4,5),(7,8))
assert all(p.subs(x,a)*p.subs(x,b)<0 for a,b in intervals)
G=s.Matrix(3,3,lambda i,j:s.trace(A**(i+j)))
assert (G*A).is_symmetric() and all(G[:j,:j].det()>0 for j in (1,2,3))
print('symmetrizer:',G.tolist(), 'determinant:', G.det())
e1=u+v+w
e2=u*v+u*w+v*w
e3=u*v*w
K=e1*s.eye(3)+e2*A+e3*A**2
assert pow(3,8,17)==16 and pow(3,16,289)!=1
print('3^16 mod 17^2:',pow(3,16,289))
for r in range(1,13):
    N=17**r
    d=16*17**(r-1)
    assert pow(3,d,N)==1 and pow(3,d//2,N)!=1
    assert r==1 or pow(3,d//17,N)!=1
    assert d%3
print('exact order tested for 17^r, r=1..12')
# Independent finite checks for the no-spurious kernel at N=17.
# Represent 17th roots in F3[t]/(1+t+...+t^16).
def add33(a,b): return tuple((i+j)%3 for i,j in zip(a,b))
def minus33(a): return tuple(-i%3 for i in a)
def mul33(a,b):
    c=[0]*17
    for i,aa in enumerate(a):
        if aa:
            for j,bb in enumerate(b):
                if bb: c[(i+j)%17]+=aa*bb
    return tuple((c[i]-c[-1])%3 for i in range(16))
basis=[tuple(int(j==i) for j in range(16)) for i in range(16)]+[(2,)*16]
L=[add33(add33(basis[0],basis[0]),minus33(add33(basis[j],basis[-j%17]))) for j in range(17)]
assert len(set(L))==9 and L.count((0,)*16)==1
p2={(a,b):mul33(a,b) for a,b in product(set(L),repeat=2)}
zeros17=[]
for ijk in product(range(17),repeat=3):
    a,b,c=map(L.__getitem__,ijk)
    if not any(add33(add33(a,b),c)) and not any(add33(add33(p2[a,b],p2[a,c]),p2[b,c])) and not any(mul33(p2[a,b],c)):
        zeros17.append(ijk)
assert zeros17==[(0,0,0)]
print('N=17 checked',17**3,'momenta; zeros',zeros17)
# Exhaustively find explicit off-tower zeros in F27=F3[a]/(a^3-a+1)
z0,z1,al=(0,0,0),(1,0,0),(0,1,0)
def plus(a,b): return tuple((i+j)%3 for i,j in zip(a,b))
def neg(a): return tuple(-i%3 for i in a)
def mul(a,b):
    q=[0]*5
    for i,ai in enumerate(a):
        for j,bj in enumerate(b): q[i+j]+=ai*bj
    for j in (4,3):
        q[j-3]-=q[j];q[j-2]+=q[j]
    return tuple(i%3 for i in q[:3])
def power(a,r):
    b=z1
    for _ in range(r): b=mul(a,b)
    return b
def order(a): return next(i for i in range(1,27) if power(a,i)==z1)
Z=[a for a in product(range(3),repeat=3) if a!=z0]
ell={a:plus((2,0,0),neg(plus(a,power(a,25)))) for a in Z}
def symbol(A):
    a,b,c=map(ell.__getitem__,A)
    return plus(plus(a,plus(b,c)),plus(mul(al,plus(mul(a,b),plus(mul(a,c),mul(b,c)))),mul(mul(al,al),mul(mul(a,b),c))))
bad=[t for t in product(Z,repeat=3) if symbol(t)==z0 and t!=(z1,)*3]
from math import lcm
census={n:sum(lcm(*map(order,t))==n for t in bad) for n in (2,13,26)}
assert bad and min(n for n,m in census.items() if m)>1
print('F27 nonhomogeneous zeros by minimum side length:',census)
t=min(bad,key=lambda t:lcm(*map(order,t)))
print('witness in basis 1,a,a^2:',t,'orders:',tuple(map(order,t)), 'lambda:',tuple(map(ell.__getitem__,t)))
# Two real branches, exact common quadratic cone, but cubic rotation
# symmetry broken at quartic order.
p2=x*x-4*x+2
A2=s.Matrix([[0,-2],[1,4]])
assert s.expand(A2.charpoly(x).as_expr()-p2)==0
assert all(p2.subs(x,i)%3 for i in range(3))
G2=s.Matrix(2,2,lambda i,j:s.trace(A2**(i+j)))
assert (G2*A2).is_symmetric() and G2.det()==8
assert pow(3,3,13)==1 and pow(3,3,13**2)==27
for r in range(1,13):
    n=13**r
    d=3*13**(r-1)
    assert pow(3,d,n)==1 and pow(3,d//3,n)!=1 and d%2
    assert r==1 or pow(3,d//13,n)!=1
print('two-branch symmetrizer:',G2.tolist())
print('odd cyclotomic degrees checked for 13^r, r=1..12')
# Exact counterexample to all sizes for the two-branch real operator.
# F9 = F3[i] with i^2=-1. alpha=2+i since 2 is -1 and sqrt(2)=i mod 3.
def m9(a,b):
    return ((a[0]*b[0]-a[1]*b[1])%3,(a[0]*b[1]+a[1]*b[0])%3)
def a9(a,b):return tuple((i+j)%3 for i,j in zip(a,b))
def q9(a,r):
    b=(1,0)
    for _ in range(r):b=m9(a,b)
    return b
Z9=[a for a in product(range(3),repeat=2) if a!=(0,0)]
for n in (2,4,8):
    nz=[a for a in Z9 if q9(a,n)==(1,0)]
    def l9(a):return a9((2,0),tuple(-x%3 for x in a9(a,q9(a,7))))
    bad=[]
    for t in product(nz,repeat=3):
        a,b,c=map(l9,t)
        if t!=((1,0),)*3 and a9(a9(a9(a,b),c),m9((2,1),a9(m9(a,a),m9(b,b))))==(0,0):
           bad.append(t)
    print('two-branch N=',n,'nonhomogeneous root points of one factor:',len(bad),'witness:',bad[:1])
