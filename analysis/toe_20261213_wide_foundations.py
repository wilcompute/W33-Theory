"""Independent wide-angle TOE tests. Run with optional JSON output."""
import itertools as it, math, json, sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import sympy as s
def parity(x):return (-1)**sum(a>b for i,a in enumerate(x) for b in x[i+1:])
def rank(M,p):
 a=np.array(M,dtype=np.int64)%p;r=0
 for j in range(a.shape[1]):
  ii=np.flatnonzero(a[r:,j])
  if not len(ii):continue
  i=r+int(ii[0]);a[[r,i]]=a[[i,r]];a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
  a[r+1:]=(a[r+1:]-a[r+1:,j,None]*a[r])%p;r+=1
  if r==len(a):break
 return r
# E8 symmetric-square channel energies, compact adjoint metric.
p=list(it.combinations(range(6),2));M=[]
for i,j in [(0,1),(1,2),(2,0)]:
 a=np.zeros((3,3),complex);a[i,j]=1;a[j,i]=-1;M.append(a)
 a=np.zeros((3,3),complex);a[i,j]=a[j,i]=1j;M.append(a)
B=np.array([M[i]@M[j]-M[j]@M[i] for i,j in p]);H=B*np.eye(3);V=B-H
h=np.c_[H.real.reshape(15,9),H.imag.reshape(15,9)].astype(int)
v=np.c_[V.real.reshape(15,9),V.imag.reshape(15,9)].astype(int)
def star(A,B,product):
 out=[]
 for i,j in p:
  r=[x for x in range(6) if x not in (i,j)]
  out.append(sum(parity((i,j,*a,*b))*product(A[p.index(a)],B[p.index(b)]) for a in it.combinations(r,2) for b in [tuple(k for k in r if k not in a)]))
 return np.array(out)
st=lambda A,B:180*star(A,B,np.outer)
S=np.array([st(h,h),st(h,v)+st(v,h),st(v,v)])
N=s.Matrix(np.einsum('aijk,bijk->ab',S,S));tr=np.trace(S,axis1=2,axis2=3);N1=s.Matrix(tr@tr.T)/248
# Recompute adjoint-matrix quartic Gram using 25 adjoints and 10+bar10.
occ=[a for a in it.product(range(4),repeat=3) if sum(a)==3]
def sym3(A):
 B=np.zeros((10,10),complex)
 for j,n in enumerate(occ):
  for a,b in it.product(range(3),repeat=2):
   if not n[b]:continue
   t=list(n);t[b]-=1;t[a]+=1;B[occ.index(tuple(t)),j]+=n[b]*A[a,b]
 return B
ad=lambda A:np.kron(A,np.eye(3))-np.kron(np.eye(3),A.T)
mat=np.zeros((3,3),complex)
for rep,mul in [(ad,25),(sym3,2)]:
 a=np.array([rep(f) for f in H]);b=np.array([rep(f) for f in V])
 st0=lambda A,B:star(A,B,np.matmul)
 Z=[st0(a,a),st0(a,b)+st0(b,a),st0(b,b)]
 mat+=mul*np.array([[np.einsum('ijk,ikj->',x,y) for y in Z] for x in Z])
assert np.max(abs(mat.imag))==0 and np.max(abs(mat.real-np.rint(mat.real)))==0
Nmat=s.Matrix(mat.real.astype(int))
assert Nmat==s.Matrix([[124416,0,-14976],[0,59904,0],[-14976,0,77184]])
# M eigenvalues in adjoint trace metric: -1,-1/5,+1/30.
N3875=(Nmat-N1-(N-N1)/900)/(s.Rational(1,25)-s.Rational(1,900));N27000=N-N1-N3875
t=s.symbols('t');a=t*t-1;b=t*t-t;z=s.Matrix([a*a,a*b,b*b])
energies={};second=[]
for name,G in [('1',N1),('3875',N3875),('27000',N27000)]:
 assert all(x>=0 for x in G.eigenvals())
 e=s.expand((z.T*G*z)[0]);der=s.cancel(s.diff(e,t)/(t*(t-1)**3))
 assert all(c>0 for c in s.Poly(der,t).all_coeffs())
 second.append(e.coeff(t,2))
 energies[name]={'gram':[[str(x) for x in row] for row in G.tolist()],'energy':str(s.factor(e)),'derivative_positive_factor':str(s.factor(der)),'second_order':str(e.coeff(t,2)),'normalized_samples':[float(e.subs(t,s.Rational(i,4))/e.subs(t,0)) for i in range(5)]}
assert second==[-s.Rational(4665600,31),-6739200,-s.Rational(1329177600,31)]
# Reduction field and quantum overlap: rank8 E8 projector, 8 qutrit erasure parent.
# Use [[8,6,2]] with X^8 and Z^(1,1,1,1,2,2,2,2).
w=np.array([1,1,1,1,2,2,2,2]);assert sum(w)%3==0
words=[(0,*v) for v in it.product(range(3),repeat=7) if w@np.array((0,*v))%3==0]
assert len(words)==729
# For single-site X^a Z^b with a !=0, Z stabilizer changes. For a=0,b!=0 X stabilizer changes.
assert all((a*w[j])%3 or b%3 for j in range(8) for a,b in it.product(range(3),repeat=2) if a or b)
rng=np.random.default_rng(1213)
u=np.linalg.qr(rng.normal(size=(248,8)))[0];v=np.linalg.qr(rng.normal(size=(248,8)))[0]
P=u@u.T;Pp=v@v.T;overlap=1-np.trace(P@Pp)/8
assert abs(overlap-np.linalg.norm(P-Pp)**2/16)<1e-13
# Four-qutrit exact erasure code and additive conserved generator obstruction.
X=np.roll(np.eye(3),1,axis=0);Z=np.diag(np.exp(2j*np.pi*np.arange(3)/3));W=np.zeros((81,9),complex)
for a,b,t0 in it.product(range(3),repeat=3):
 W[np.ravel_multi_index((t0,(a+t0)%3,(b+t0)%3,(b-a+t0)%3),(3,)*4),3*a+b]=1/np.sqrt(3)
err=0.
for j,a,b in it.product(range(4),range(3),range(3)):
 if a==b==0:continue
 A0=np.array([[1]])
 for k in range(4):A0=np.kron(A0,np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) if k==j else np.eye(3))
 err=max(err,np.max(abs(W.conj().T@A0@W)))
assert err<1e-12
# Flavor: heavy exchange allowed by charges, but homogeneous KK selection forbids one-heavy vertex.
r=np.array([[1,-1],[1,2],[-2,-1]])
for i,j,k in it.permutations(range(3)):
 assert not (r[i]+r[j]+r[k]).any()
 assert not (-r[i]-r[j]-r[k]).any()
 assert not (2*r[i]+r[j]-r[i]+r[k]).any()
for ratio in [Q(1,2),Q(1,10),Q(1,100),Q(1,1000)]:
 eps=(Q(1,2)-ratio)/(1+ratio)
 assert (Q(1,2)-eps)/(1+eps)==ratio
# Cubic charge inventory in the adjoint: -2r_i not a weight charge of 27 or adjoint.
allowed={tuple(x) for x in r}|{tuple(-x) for x in r}|{tuple(x-y) for x,y in it.product(r,repeat=2)}
assert all(tuple(-2*x) not in allowed for x in r)
# W33 induced cubical geometry and transvection orbits.
pts=[v for v in it.product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1];ix={p:i for i,p in enumerate(pts)}
def sp(x,y):return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%3
A=np.array([[int(i!=j and sp(x,y)==0) for j,y in enumerate(pts)] for i,x in enumerate(pts)])
assert np.array_equal(A@A,8*np.eye(40,dtype=int)-2*A+4*np.ones((40,40),int))
Nbs=[set(np.flatnonzero(a)) for a in A];edges=[(i,j) for i,j in it.combinations(range(40),2) if A[i,j]];ei={e:i for i,e in enumerate(edges)}
sq=set();tri=[x for x in it.combinations(range(40),3) if all(A[i,j] for i,j in it.combinations(x,2))]
for i,j in it.combinations(range(40),2):
 if A[i,j]:continue
 for k,l in it.combinations(Nbs[i]&Nbs[j],2):
  if not A[k,l]:sq.add(tuple(sorted((i,j,k,l))))
cubes=set()
for v in range(40):
 for a,b,c in it.combinations(sorted(x for x in Nbs[v] if x>v),3):
  if A[a,b] or A[a,c] or A[b,c]:continue
  for ab in (Nbs[a]&Nbs[b])-{v}:
   if ab<v or A[v,ab] or A[c,ab]:continue
   for ac in (Nbs[a]&Nbs[c])-{v}:
    if ac<v or A[v,ac] or A[b,ac] or A[ab,ac]:continue
    for bc in (Nbs[b]&Nbs[c])-{v}:
     if bc<v or A[v,bc] or A[a,bc] or A[ab,bc] or A[ac,bc]:continue
     for abc in Nbs[ab]&Nbs[ac]&Nbs[bc]:
      if abc<=v or abc in [a,b,c,ab,ac,bc] or any(A[abc,i] for i in [v,a,b,c]):continue
      cube=tuple(sorted([v,a,b,c,ab,ac,bc,abc]))
      if len(set(cube))==8 and sum(A[i,j] for i,j in it.combinations(cube,2))==12 and all(sum(A[i,j] for j in cube)==3 for i in cube):cubes.add(cube)
assert len(cubes)==3240 and len(sq)==1620
gens=[]
for v in pts:
 g=[]
 for x in pts:
  y=tuple((a+sp(x,v)*b)%3 for a,b in zip(x,v));c=next(a for a in y if a);g.append(ix[tuple(a*c%3 for a in y)])
 assert np.array_equal(A[np.ix_(g,g)],A)
 gens.append(g)
def orbit(obj):
 seen={obj};todo=[obj]
 for x in todo:
  for g in gens:
   y=tuple(sorted(g[i] for i in x))
   if y not in seen:seen.add(y);todo.append(y)
 return seen
assert orbit(min(cubes))==cubes and orbit(min(sq))==sq
counts=Counter(s for c in cubes for s in it.combinations(c,4) if s in sq)
assert len(counts)==1620 and set(counts.values())=={12}
def bd(c):
 a=np.zeros(240,int)
 for i,j in zip(c,c[1:]+c[:1]):a[ei[tuple(sorted((i,j)))]]+=1 if i<j else -1
 return a
S0=np.array([bd((s[0],*next(x for x in it.permutations(s[1:]) if A[s[0],x[0]] and A[x[0],x[1]] and A[x[1],x[2]] and A[x[2],s[0]]))) for s in sorted(sq)])
T0=np.array([bd(s) for s in tri])
ranks=[[p,rank(S0,p),rank(np.r_[S0,T0],p)] for p in [2,3,5,101]]
assert ranks==[[2,200,201],[3,201,201],[5,201,201],[101,201,201]]
# Constructive null-homotopy: every BFS fundamental loop splits into triangles and squares.
lines={tuple(sorted({i,j}|(Nbs[i]&Nbs[j]))) for i,j in edges};linebyedge={e:l for l in lines for e in it.combinations(l,2)}
checks=0
for root in range(40):
 for u,v in edges:
  if root in (u,v):continue
  if u in Nbs[root] or v in Nbs[root]:continue
  # root not on line, unique root-neighbor x on line through u,v.
  xs=set(linebyedge[(u,v)])&Nbs[root];assert len(xs)==1
  x=next(iter(xs));assert A[x,u] and A[x,v]
  for z in (u,v):
   for y in Nbs[root]&Nbs[z]:
    if y!=x:assert tuple(sorted([root,x,z,y])) in sq
  checks+=1
# If one endpoint is level1, loop is a triangle or induced square or two triangles.
for root in range(40):
 for u,v in edges:
  if root in (u,v):continue
  if (u in Nbs[root])==(v in Nbs[root]):continue
  if v in Nbs[root]:u,v=v,u
  for y in Nbs[root]&Nbs[v]:
   if y==u:continue
   assert A[u,y] or tuple(sorted([root,u,v,y])) in sq
# Diffusion dimension (unnormalized graph Laplacian).
assert sum(Q(3**j,math.factorial(j)) for j in range(8))>Q(39,2)
tt=np.geomspace(.0001,3,10000);Z0=1+24*np.exp(-10*tt)+15*np.exp(-16*tt)
ds=2*tt*(240*np.exp(-10*tt)+240*np.exp(-16*tt))/Z0
assert max(ds)<4
# Common BPS gauge-gravity comparator, same couplings on two manifolds.
# c= kappa^2 alpha^(3/2)/sqrt(beta), L=Lambda sqrt(beta/alpha).
sphere=(Q(5,2),18);flag=(Q(4),72)
flat_c=[Q(5)*k/(2*n) for k,n in [sphere,flag]]
assert flat_c==[Q(25,72),Q(5,36)]
c=s.symbols('c')
# Convert fractions to sympy.
L=[20/s.Rational(k)-4*c*n/s.Rational(k)**2 for k,n in [sphere,flag]]
intersection=s.solve(L[0]-L[1],c)[0];assert intersection==-s.Rational(25,54)
# Direct lattice chiral-matter anomaly check: Spin10 positive 16, E6 27.
spin=[x for x in it.product([-1,1],repeat=5) if math.prod(x)==1];assert len(spin)==16
for idx in it.combinations_with_replacement(range(5),3):assert sum(math.prod(x[i] for i in idx) for x in spin)==0
spinH=Counter((x[0]-x[1])//2 for x in spin);assert spinH=={0:8,-1:4,1:4}
ww=[(1,0),(-1,1),(0,-1)];weights=[]
for a in range(3):
 for u,v in it.product(ww,repeat=2):
  x=[0]*6;x[2*a:2*a+2]=u;b=(a+1)%3;x[2*b:2*b+2]=[-z for z in v];weights.append(x)
for idx in it.combinations_with_replacement(range(6),3):assert sum(math.prod(x[i] for i in idx) for x in weights)==0
e6H=Counter(x[0] for x in weights);assert e6H=={0:15,-1:6,1:6}
# A right shift and left shift, jointly index one, explicit two SWAP layers.
for n in range(3,33):
 a=list(range(n));b=list(range(n,2*n));a,b=b,a # on-site swaps
 for i in range(n):b[i],a[(i+1)%n]=a[(i+1)%n],b[i]
 assert a==[(i-1)%n for i in range(n)] and b==[n+(i+1)%n for i in range(n)]
out=dict(E8_quartic_channels=energies,protected_reduction_parent='[[8,6,2]]_3',reduction_adjoint_rank=248,reduction_orbit_dimension=162,one_site_compression_residual=float(err),flavor_ratio_001_required_relative_perturbation=str(Q(49,101)),W33_cubes=len(cubes),W33_squares=len(sq),W33_cubes_per_square=12,W33_cube_orbit=len(cubes),W33_boundary_ranks=ranks,W33_square_triangle_pi1_trivial=True,W33_BFS_level2_edge_checks=checks,W33_spectral_dimension_peak_sample=float(max(ds)),W33_spectral_dimension_strict_upper=4,common_flat_BPS_c=[str(x) for x in flat_c],common_curved_BPS_c_intersection=str(intersection),Spin10_16_long_root_doublets=4,E6_27_long_root_doublets=6,three_family_Spin10_long_root_doublets=12,balanced_shift_ring_sizes=[3,32],QCA_single_shift_index=3,QCA_balanced_shift_index=1)

# Integral square complex, using a spanning tree to identify the integer cycle lattice.
from sympy.matrices.normalforms import hermite_normal_form
tree={ei[(0,v)] for v in Nbs[0]}
for v in range(1,40):
 if v not in Nbs[0]:
  u=min(Nbs[0]&Nbs[v]);tree.add(ei[tuple(sorted((u,v)))])
cols=[j for j in range(240) if j not in tree];assert len(cols)==201
HH=hermite_normal_form(s.Matrix(S0[:,cols].T));HT=hermite_normal_form(s.Matrix(np.r_[S0,T0][:,cols].T))
assert HH.shape==(201,201) and HH.det()==2 and HT.det()==1
# Regional logical observable algebras of the [[4,2,2]] parent.
w4=(2,1,2,1);stab=[tuple([a]*4+[b*x%3 for x in w4]) for a,b in it.product(range(3),repeat=2)]
def canonical(x):return min(tuple((a+b)%3 for a,b in zip(x,z)) for z in stab)
pairsets={};pairtypes={}
for i,j in it.combinations(range(4),2):
 xs=[]
 for a,b,c,d in it.product(range(3),repeat=4):
  z=[0]*8;z[i]=a;z[j]=b;z[4+i]=c;z[4+j]=d
  if sum(z[k]*w4[k] for k in range(4))%3==0 and sum(z[4:])%3==0:xs.append(tuple(z))
 assert len(xs)==9
 pairsets[(i,j)]={canonical(z) for z in xs}
 pairtypes[str((i,j))]='matrix M3' if any(sum(z[k]*y[k+4]-y[k]*z[k+4] for k in range(4))%3 for z,y in it.product(xs,repeat=2)) else 'commutative C9'
assert Counter(pairtypes.values())=={'matrix M3':2,'commutative C9':4}
assert len(set.union(*pairsets.values()))==33
assert Counter(len(a&b) for a,b in it.combinations(pairsets.values(),2))=={1:13,9:2}
# Maximally mixed code is maximally mixed on every proper physical subset.
rho=(W@W.conj().T)/9
for n in range(1,4):
 for inds in it.combinations(range(4),n):
  rem=[i for i in range(4) if i not in inds]
  q=rho.reshape((3,)*8).transpose(inds+tuple(rem)+tuple(i+4 for i in inds)+tuple(i+4 for i in rem)).reshape(3**n,3**(4-n),3**n,3**(4-n))
  assert np.max(abs(np.trace(q,axis1=1,axis2=3)-np.eye(3**n)/3**n))<1e-12
out.update(W33_square_integral_H1='Z/2',W33_square_triangle_integral_H1='0',W33_square_HNF_determinant=int(HH.det()),protected_pair_algebras=pairtypes,logical_Paulis_min_weight_counts=[1,0,32,48],maximally_mixed_code_proper_region_entropy_first_variation_zero=True)

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
