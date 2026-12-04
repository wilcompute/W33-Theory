"""Exact checks for a symmetry obstruction and parity-paired transverse control."""
from itertools import product
import sympy as s
a,b,c,t=s.symbols("a b c t")
q=s.Matrix([a,b,c])
J=s.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
L=(q.T*q)[0]
assert J*q==s.zeros(3,1) and J**2==q*q.T-L*s.eye(3)
assert s.expand((t*s.eye(3)+J).det() - t*(t*t+L))==0
eta=s.Rational(1,1024)
# alpha<3.5 and h<=55/729 S^6 for S<=3, so relative correction < .11.
ratio2=(eta*s.Rational(7,2)*s.Rational(55,729))**2*3**11
assert ratio2<s.Rational(11,100)**2
print("real relative parity perturbation bound",float(s.sqrt(ratio2)))

# A single symmetry-trivial vector: the three diagonal entries and six
# off-diagonals of a commuting matrix are separately equal.
one=s.ones(3,1)
M=t*s.eye(3)+b*s.ones(3)
assert M*one==one*(t+3*b)
assert s.ones(3).rank()==1
for perm in ((1,0,2),(1,2,0)):
    P=s.eye(3)[list(perm),:]
    qq=P*q
    C=s.Matrix([[0,-qq[2],qq[1]],[qq[2],0,-qq[0]],[-qq[1],qq[0],0]])
    assert C==P.det()*P*J*P.T
print("single-copy S3 diagonal rank <= 1; proper/improper parity covariance checked")

# F27=F3[x]/(x^3-x+1), alpha in disjoint F9 with alpha^2=i (i^2=-1).
def add(x,y):return tuple((u+v)%3 for u,v in zip(x,y))
def scale(x,n):return tuple(u*n%3 for u in x)
def mul(x,y):
    a=[0]*5
    for i,u in enumerate(x):
        for j,v in enumerate(y):a[i+j]+=u*v
    for j in (4,3):a[j-3]-=a[j];a[j-2]+=a[j]
    return tuple(x%3 for x in a[:3])
zero,one=(0,0,0),(1,0,0)
def power(x,n):
    y=one
    for _ in range(n):y=mul(x,y)
    return y
T=[z for z in product(range(3),repeat=3) if power(z,13)==one]
assert len(T)==13
D=[scale(add(z,scale(power(z,12),-1)),2) for z in T]
def m6(x,y):
    return (add(mul(x[0],y[0]),scale(mul(x[1],y[1]),-1)),add(mul(x[0],y[1]),mul(x[1],y[0])))
def a6(x,y):return tuple(add(a,b) for a,b in zip(x,y))
z6=(zero,zero)
def determinants(q):
    a,b,c=q;squares=[mul(x,x) for x in q]
    u,v,w=squares
    e1=add(add(u,v),w)
    e2=add(mul(u,v),add(mul(u,w),mul(v,w)))
    e3=mul(mul(u,v),w)
    h=add(power(e3,2),scale(power(e2,3),2))
    # Direct construction of J^2+h*alpha*J in F729; 1024=1 in F3.
    C=[[zero,scale(c,-1),b],[c,zero,scale(a,-1)],[scale(b,-1),a,zero]]
    K=[[(add(mul(q[i],q[j]),scale(e1,-int(i==j))),zero) for j in range(3)] for i in range(3)]
    for i,j in product(range(3),repeat=2):
        m=mul(h,C[i][j]);K[i][j]=a6(K[i][j],(scale(m,2),m))
    # If any 2x2 minor is nonzero, gauge null + rank >=2 gives rank 2.
    m=any(a6(m6(K[i][k],K[j][l]),tuple(scale(x,-1) for x in m6(K[i][l],K[j][k])))!=z6
        for i,j in ((0,1),(0,2),(1,2)) for k,l in ((0,1),(0,2),(1,2)))
    return e1,h,m
counts={'ordinary':0,'isotropic_nonzero':0,'homogeneous':0}
for q in product(D,repeat=3):
    ell,h,m=determinants(q)
    if q==(zero,)*3:assert not m;counts['homogeneous']+=1
    else:
        assert m
        if ell==zero:assert h!=zero;counts['isotropic_nonzero']+=1
        else:counts['ordinary']+=1
print("side13 exact all-momentum rank check per conjugate:",counts)
