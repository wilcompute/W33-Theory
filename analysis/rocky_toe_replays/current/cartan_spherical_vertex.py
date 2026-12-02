"""Exact spherical Cartan displacement and broken fixed-normal curvature-square Ward."""
from fractions import Fraction as Q
from itertools import combinations, permutations
I=range(5)
Id=tuple(tuple(Q(i==j) for j in I) for i in I)
n=tuple(Q(i==4) for i in I)
def T(x):return tuple(zip(*x))
def mul(x,y):return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in T(y)) for r in x)
def mv(x,y):return tuple(sum(a*b for a,b in zip(r,y)) for r in x)
def rot(i,j,t):
    t=Q(t);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    r=[list(row) for row in Id]
    r[i][i]=r[j][j]=c;r[i][j]=-s;r[j][i]=s
    return tuple(map(tuple,r))
def B(x):
    v=x[:4];c=x[4];assert c>-1
    return tuple(tuple(Q(i==j)-v[i]*v[j]/(1+c) for j in range(4))+(v[i],) for i in range(4))+(tuple(-v[i] for i in range(4))+(c,),)
def geom(frames):
    G={(a,b):mul(T(frames[a]),frames[b]) for a,b in combinations(range(len(frames)),2)}
    edge={key:(B(mv(g,n)),mul(T(B(mv(g,n))),g)) for key,g in G.items()}
    for g,U in edge.values():
        assert mv(U,n)==n
        assert mul(g,T(g))==Id
        assert mul(U,T(U))==Id
    for a,b,c in combinations(range(len(frames)),3):
        b1,u1=edge[a,b]; b2,u2=edge[b,c]; b3,u3=edge[a,c]
        u1_b2=mul(u1,mul(b2,T(u1)))
        product=mul(b1,u1_b2)
        assert mv(product,n)==mv(b3,n)
        omega=mul(T(b3),product)
        assert mv(omega,n)==n
        assert u3==mul(omega,mul(u1,u2))
    return G,edge
frames=[Id,*(rot(4,i,Q(i+2,8)) for i in range(4))]
before,edge=geom(frames)
assert edge[1,2][1]!=Id
for i in range(1,5):
    paths=frames.copy();paths[i]=mul(paths[i],rot(4,0,Q(1,30+i)))
    after,new=geom(paths)
    assert mv(before[0,i],n)[4]!=mv(after[0,i],n)[4]
print("4 finite vertex displacements: all 10 geodesic triangle closures exact for each")
print("nontrivial projected SO(4) curvature at triangle 012:",edge[1,2][1][0][1])
print("edge 01 cos length before/after:",mv(before[0,1],n)[4],mv(geom([Id,mul(frames[1],rot(4,0,Q(1,31))),*frames[2:]])[0][0,1],n)[4])

# Curvature-square simplex term: secondary face curvature parallel transported to first face.
def skew(A):return tuple(tuple((A[i][j]-A[j][i])/2 for j in I) for i in I)
def epsilon(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(range(5),2))
def mm(A,C,y):
    P=skew(A);R=skew(C)
    return sum(epsilon((a,b,c,d,e))*P[a][b]*R[c][d]*y[e] for a,b,c,d,e in permutations(I))
A=rot(0,1,Q(1,5));C=rot(2,4,Q(1,7))
assert mm(A,C,n)==0
# These face-based holonomies can be realized with all simplex edges identity except links 12=A, 34=C.
for t in (Q(1,2),Q(1,10),Q(1,40)):
    H=rot(3,4,t)
    A1=mul(T(H),mul(A,H));C1=mul(T(H),mul(C,H))
    fixed=mm(A1,C1,n);co=mm(A1,C1,mv(T(H),n))
    assert fixed!=0 and co==0
    # derivative at t=0 is also exact; finite defect divided by sin of rotation is constant.
    print("fixed-normal action change, covariant-normal change, divided by sin:",fixed,co,fixed/H[4][3])
