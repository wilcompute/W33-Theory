"""Exact graph-intrinsic 600-cell geodesic spin transport and regulated Dirac spectrum."""
import numpy as np, itertools, json, math
from collections import Counter
P=(1+math.sqrt(5))/2
def mul(x,y):
 a,b=x;c,d=y;return(a*c+b*d,a*d+b*c+b*d)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def pow2(x,n):
 s=(1,0)
 for _ in range(n):s=mul(s,x)
 return s
# All coordinates are (a+b*phi)/2. Construct graph with exact arithmetic.
v=[]
for i in range(4):
 for s in [-1,1]:
  a=np.zeros((4,2),int);a[i,0]=2*s;v.append(a)
for s in itertools.product([-1,1],repeat=4):
 a=np.zeros((4,2),int);a[:,0]=s;v.append(a)
for p in itertools.permutations(range(4)):
 if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
 for s in itertools.product([-1,1],repeat=3):
  a=np.array([[0,0],[s[0],0],[0,s[1]],[-s[2],s[2]]]);v.append(a[list(p)])
v=np.array(v);v0=v[:,:,0];v1=v[:,:,1]
assert len(set(map(tuple,v.reshape(120,8))))==120
m0=v0@v0.T+v1@v1.T;m1=v0@v1.T+v1@v0.T+v1@v1.T
assert np.all(m0.diagonal()==4) and np.all(m1.diagonal()==0)
A=((m0==0)&(m1==2)).astype(np.int64)
assert np.all(A.sum(1)==12)
assert np.sum(A)==1440
# exact minimal polynomial with integer factors
I=np.eye(120,dtype=np.int64)
R=A.copy()
for r in [12,3,-3,-2]:R=R@(A-r*I)
R=R@(A@A-6*A-36*I)@(A@A-4*A-16*I)
assert not R.any()
# The four coordinate columns are adjacency eigenspace E_(6 phi).
assert np.array_equal(A@v0,6*v1) and np.array_equal(A@v1,6*(v0+v1))
# q_i inverse q_j components in Q(phi), denominator 4.
def prod(a,b):
 x,y=a;u,w=b
 return x@u.T+y@w.T,x@w.T+y@u.T+y@w.T
C=[(v0[:,k:k+1],v1[:,k:k+1]) for k in range(4)]
b0=[m0];b1=[m1]
for x in range(3):
 a=x+1;y=(x+1)%3+1;z=(x+2)%3+1
 terms=[prod(C[0],C[a]),prod(C[a],C[0]),prod(C[y],C[z]),prod(C[z],C[y])]
 for k,b in enumerate([b0,b1]):
  b.append(terms[0][k]-terms[1][k]-terms[2][k]+terms[3][k])
for b in [b0,b1]:
 for Q in b:
  W=A*Q;assert np.array_equal(A@W,W@A)
# joint eigenvalue multiplicities certified with exact mixed trace moments.
lam=[(6,-6),(-3,0),(4,-4),(-2,0),(0,0),(3,0),(0,4),(0,6),(12,0)]
pairs=[(0,1,8),(1,3,24),(2,3,18),(3,4,30),(4,5,20),(5,6,12),(6,7,6),(7,8,2)]
pairs=pairs+[(j,i,n) for i,j,n in pairs]
assert sum(n for i,j,n in pairs)==240
powers=[I.astype(object)]
for _ in range(8):powers.append(powers[-1]@A.astype(object))
for a in range(9):
 for b in range(9):
  T=powers[a]*powers[b].T
  obs=(int(np.sum(T*m0)),int(np.sum(T*m1)))
  pred=(0,0)
  for i,j,n in pairs:
   p=mul(pow2(lam[i],a),pow2(lam[j],b))
   pred=add(pred,(2*n*p[0],2*n*p[1]))
  assert obs==pred,(a,b,obs,pred)
# Exact affine E8 McKay support: dimensions from scalar multiplicities.
mc=np.zeros((9,9),dtype=int)
dims=np.array([2,4,3,6,5,4,3,2,1])
for i,j,n in pairs:
 mc[i,j]=1
 assert n==dims[i]*dims[j]
C=2*np.eye(9,dtype=int)-mc
assert np.array_equal(C@dims,np.zeros(9,dtype=int))
branches=[i for i in range(9) if mc.sum(1)[i]==3]
assert len(branches)==1
arm=[];center=branches[0]
for i in np.flatnonzero(mc[center]):
 prev=center;curr=i;l=1
 while mc.sum(1)[curr]>1:
  nxt=next(j for j in np.flatnonzero(mc[curr]) if j!=prev)
  prev,curr=curr,nxt;l+=1
 arm.append(l)
assert sorted(arm)==[1,2,5]
# exact finite E8 Cartan determinant, removing trivial leaf
import sympy as sy
E8=sy.Matrix(C[:-1,:-1])
assert E8.det()==1 and all(E8[:k,:k].det()>0 for k in range(1,9))
# spectra from graph alone, compare point coordinates afterward only.
vals,U=np.linalg.eigh(A);X=math.sqrt(30)*U[:,-5:-1]
V=(v0+P*v1)/2
gram= float(np.max(abs(X@X.T-V@V.T)))
assert gram<1e-12
# Optional unknown orientation chosen from eigenspace; never align to V.
def mat(q):
 w,x,y,z=q
 return np.array([[w-1j*z,-y-1j*x],[y-1j*x,w+1j*z]])
def adjoint(G):
 return G.conj().T
def qmul(a,b):
 return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def inv(q):return q*np.array([1,-1,-1,-1])
def sqrtq(q):return (q+np.array([1,0,0,0]))/np.linalg.norm(q+np.array([1,0,0,0]))
G=np.zeros((240,240),complex)
for i,q in enumerate(X):G[2*i:2*i+2,2*i:2*i+2]=mat(q)
K=np.kron(A,np.eye(2));B=adjoint(G)@K@G
theta=math.acos(P/2);den=8*(1-P/2)
D=(B-K)/den;W=((12+6*P)*np.eye(240)-K-B)/den
const=np.tile(np.eye(2),(120,1))/math.sqrt(120)
assert np.linalg.norm(D@const+1.5*const)<1e-12
assert np.linalg.norm(D@adjoint(G)@const-1.5*adjoint(G)@const)<1e-12
assert np.linalg.norm(W@const)<1e-12 and np.linalg.norm(W@adjoint(G)@const)<1e-12
ft=lambda x:x[0]+P*x[1]
joint=[]
for i,j,n in sorted(pairs):
 d=(ft(lam[j])-ft(lam[i]))/den;w=(12+6*P-ft(lam[i])-ft(lam[j]))/den
 joint.append(dict(a=list(lam[i]),b=list(lam[j]),mult=n,D=d,W=w))
theory=sorted([r["D"] for r in joint for _ in range(r["mult"])])
assert np.max(abs(np.linalg.eigvalsh(D)-theory))<1e-12
assert np.linalg.eigvalsh(W).min()>-1e-12
threshold=max(math.sqrt(max(0,2.25-r["D"]**2))/r["W"] for r in joint if r["W"]>1e-8)
below=sum(r["mult"] for r in joint if abs(r["D"])<1.5-1e-8)
reg=[]
for t in [0,.05,.1,.2,.25,.5,1]:
 eig=np.linalg.svd(D+1j*t*W,compute_uv=False)
 pred=sorted([math.hypot(r["D"],t*r["W"]) for r in joint for _ in range(r["mult"])])
 err=float(np.max(abs(np.sort(eig)-pred)));assert err<2e-12
 vals,counts=np.unique(np.round(eig,8),return_counts=True)
 reg.append(dict(r=t,lowest=[[float(x),int(y)] for x,y in zip(vals[:5],counts[:5])],maxerr=err))
# direct geodesic spin triangle traces, covariant against arbitrary frame gauges.
edges=np.argwhere(np.triu(A,1));T=[(i,j,k) for i,j in edges for k in range(j+1,120) if A[i,k] and A[j,k]]
assert len(T)==1200
al=math.acos((P/2)/(1+P/2));area=3*al-math.pi
sp={ (int(i),int(j)): sqrtq(qmul(inv(X[i]),X[j])) for i,j in edges }
def link(i,j):return sp[i,j] if i<j else inv(sp[j,i])
hol=np.array([qmul(qmul(link(i,j),link(j,k)),link(k,i))[0] for i,j,k in T])
err=float(np.max(abs(hol-math.cos(area/2))))
assert err<1e-12 and hol.min()>0
# Check direct spin operator assembly equals graph difference. Along orientation i<-j use sqrt(q_i^-1 q_j), direction n.
Q=np.zeros_like(D)
for i,j in edges:
 s=qmul(inv(X[i]),X[j]);n=np.r_[0,s[1:]/np.linalg.norm(s[1:])]
 block=mat(qmul(n,link(i,j)))/(8*math.sin(theta/2))
 Q[2*i:2*i+2,2*j:2*j+2]=block
 Q[2*j:2*j+2,2*i:2*i+2]=adjoint(block)
assert np.max(abs(Q-D))<1e-12
# Cohomology rank and exact sign repair: rows triangle-edge parity, S3 H1=0.
eid={tuple(e):k for k,e in enumerate(edges)}
def rank_gf2(rows):
 basis={}
 for x in rows:
  while x:
   b=x.bit_length()-1
   if b not in basis:basis[b]=x;break
   x^=basis[b]
 return len(basis)
rows=[(1<<eid[i,j])^(1<<eid[i,k])^(1<<eid[j,k]) for i,j,k in T]
rk=rank_gf2(rows)
assert rk==720-119
# Inject unknown edge signs and recover up to gauge via exact elimination.
rng=np.random.default_rng(13146)
rep=[]
for mutations in [1,5,30,120,360]:
 s=sum(1<<int(e) for e in rng.choice(720,mutations,replace=False))
 rhs=[(r&s).bit_count()%2 for r in rows]
 basis={}
 for r,b in zip(rows,rhs):
  while r:
   j=r.bit_length()-1
   if j not in basis:basis[j]=(r,b);break
   r^=basis[j][0];b^=basis[j][1]
  else:assert b==0
 y=0
 for j,(r,b) in sorted(basis.items()):
  if b^((r&y).bit_count()%2):y^=1<<j
 assert all(((r&y).bit_count()%2)==b for r,b in zip(rows,rhs))
 # residual is vertex gauge: integrate along edges and verify.
 z=s^y;lab={0:0}
 while len(lab)<120:
  for h,(i,j) in enumerate(edges):
   bit=(z>>h)&1
   if i in lab and j not in lab:lab[j]=lab[i]^bit
   if j in lab and i not in lab:lab[i]=lab[j]^bit
 assert all(((z>>h)&1)==(lab[i]^lab[j]) for h,(i,j) in enumerate(edges))
 rep.append(dict(flips=mutations,original_negative_triangles=sum(rhs),remaining=0))
out=dict(vertices=120,edges=720,triangles=len(T),scalar_spectrum=[dict(value=ft(l),pair=list(l),multiplicity=sum(n for i,j,n in pairs if lam[i]==l)//2) for l in lam],exact_joint_mixed_moments=81,affine_E8=dict(arm_lengths=sorted(arm),dimensions=dims.tolist(),cartan=C.tolist(),finite_determinant=int(E8.det())),exact_commutation=True,gram_residual=gram,theta=theta,radius=theta/(2*math.sin(theta/2)),triangle_area=area,holonomy_halftrace=float(hol.mean()),holonomy_error=err,triangle_boundary_rank=rk,H1_mod2=720-rk-119,sign_repair=rep,joint=joint,bare_below_3_over_2=below,wilson_threshold=threshold,regulator=reg)
print(json.dumps(out,indent=2))
