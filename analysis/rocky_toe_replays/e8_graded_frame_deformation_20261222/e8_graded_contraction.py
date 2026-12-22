"""Exact E8 root-frame grading mismatch, low-grade no-contraction certificate."""
import itertools,collections,json,sympy as sp
# Bourbaki simple roots in doubled Euclidean coordinates.
S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),(0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),(0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
A=[[sum(a*b for a,b in zip(u,v))//4 for v in S] for u in S]
Q=sp.Matrix(S).T;inv=Q.inv()
def coords(v):
    x=inv*sp.Matrix(v);assert all(i.q==1 for i in x);return tuple(map(int,x))
roots=[]
for i,j in itertools.combinations(range(8),2):
    for u,v in itertools.product((-2,2),repeat=2):
        x=[0]*8;x[i]=u;x[j]=v;roots.append(tuple(x))
for v in itertools.product((-1,1),repeat=8):
    if sum(x<0 for x in v)%2==0:roots.append(v)
R={coords(v) for v in roots};assert len(R)==240
frame=[]
for i in range(0,8,2):
    for v in (2,-2):
        x=[0]*8;x[i]=2;x[i+1]=v;z=coords(x);frame.append(z if sum(z)>0 else tuple(-a for a in z))
F=set(frame)|{tuple(-a for a in v) for v in frame}
heights=[sum(v) for v in frame]
simple=[tuple(int(i==j) for i in range(8)) for j in range(8)]
# Each frame grade1 root is a simple positive root; finite Dynkin tree has a perfect matching,
# hence any orthogonal set has at most 4 such roots.
edges=[(i,j) for i in range(8) for j in range(i+1,8) if A[i][j]==-1]
inds=[]
for mask in range(256):
    if all(not(mask>>i&1 and mask>>j&1) for i,j in edges):inds.append(mask)
assert max(x.bit_count() for x in inds)==4 and heights.count(1)==4
# finite grade <= 8 only real roots; all affine positive real roots with grade=31n+height
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def eps(a,b):
    t=sum(a[i]*b[i] for i in range(8))+sum(a[i]*b[j]*A[i][j] for i in range(8) for j in range(i))
    return (-1)**(t%2)
def bracket(p,q):
    a,n=p;b,m=q;c=add(a,b)
    return ((c,n+m),eps(a,b)) if c in R else (None,0)
def modes(W):
    B=[]
    for a in sorted(R):
        for n in range(0,2):
            w=sum(a)+31*n
            if 1<=w<=W:B.append((a,n))
    return sorted(B,key=lambda p:(sum(p[0])+31*p[1],p))
B=modes(4);grade=lambda p:sum(p[0])+31*p[1];G1=[p for p in B if grade(p)==1];G2=[p for p in B if grade(p)==2]
assert len(G1)==len(G2)==8
def nested(i,j,y):
    a,c=bracket(j,y)
    if not c:return None,0
    b,d=bracket(i,a);return b,c*d
for x in G1:
    for y in G2:assert nested(x,x,y)[1]==0
conf=[];witness=[]
for i,j in itertools.combinations(range(8),2):
    for y in G2:
        a,c=nested(G1[i],G1[j],y);b,d=nested(G1[j],G1[i],y)
        if c and d:assert a==b
        if c+d:
            conf.append((i,j));witness.append((i,j,y,a or b,c+d));break
sq=[]
for mask in range(256):
    if all(not(mask>>i&1 and mask>>j&1) for i,j in conf):sq.append(mask)
maximal=[m for m in sq if not any(m!=n and m&n==m for n in sq)]
# A1 direct: ad_x^2 on grade2 diagonal sqrt2^2 times x_i² with sign. No nonzero x.
# E8 and embedded frame indices under true shared grading.
N=30
def series(weights):
    c=[1]+[0]*N
    for a in weights:
        for j in range(N,a-1,-1):c[j]-=c[j-a]
    return c
frame_weights=[grade(p) for p in modes(N) if p[0] in F]
euler8=series([i for i in range(1,N+1) for _ in range(8)])
embedded=series(frame_weights)
assert len([i for i in frame_weights if i==1])==4
print(json.dumps({'frame_heights':heights,'frame_grade1':4,'max_orthogonal_simple_roots':4,'dynkin_edges':edges,'ad_square_zero_checks':64,'square_conflict_edges':conf,'square_null_max_dim':max(m.bit_count() for m in sq),'square_null_maximal_coordinate_spaces':[[i for i in range(8) if m>>i&1] for m in maximal],'square_null_witnesses':witness,'rank8_equal_grade_index':euler8,'embedded_frame_index':embedded},indent=2))
