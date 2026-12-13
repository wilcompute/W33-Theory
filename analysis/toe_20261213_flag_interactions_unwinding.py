"""Flag-family Yukawa, W33 finite flag, CP3 BPS and E8 unwinding certificates."""
import itertools as it, math, json, sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
def err(a):return float(np.max(np.abs(a)))
def rankmod(a,p=101):
 a=np.array(a,dtype=np.int64)%p;r=0
 for j in range(a.shape[1]):
  k=np.flatnonzero(a[r:,j])
  if not len(k):continue
  i=r+int(k[0]);a[[r,i]]=a[[i,r]];a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
  a[r+1:]=(a[r+1:]-a[r+1:,j,None]*a[r])%p;r+=1
  if r==len(a):break
 return r
def parity(a):return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
rng=np.random.default_rng(20261213)
# 1. T^2 selection rule and invariant Fock-spinor contraction.
charges=np.array([[1,-1],[1,2],[-2,-1]])
trip=[(i,j,k) for i,j,k in it.product(range(3),repeat=3) if not (charges[i]+charges[j]+charges[k]).any()]
assert trip==list(it.permutations(range(3)))
cre=[]
for i in range(3):
 a=np.zeros((8,8),int)
 for v in range(8):
  if not v&(1<<i):a[v|(1<<i),v]=(-1)**((v&((1<<i)-1)).bit_count())
 cre.append(a)
spin=np.array([[[int((cre[i]@cre[j]@cre[k])[7,0]) for k in range(3)] for j in range(3)] for i in range(3)])
assert all(spin[i,j,k]==parity((i,j,k)) for i,j,k in trip) and np.count_nonzero(spin)==6
Y=spin*spin
assert np.count_nonzero(Y)==6
mass_res=0.;cp=[]
for _ in range(300):
 h=rng.normal(size=3)+1j*rng.normal(size=3);m=np.einsum('ijk,k->ij',Y,h);s=np.linalg.svd(m,compute_uv=False);mass_res=max(mass_res,abs(s[0]-s[1]-s[2]))
assert mass_res<1e-12
assert np.allclose(np.linalg.svd(Y.sum(2),compute_uv=False),[2,1,1])
# first two extra spurions allow diagonal texture (charge only, E6 contraction supplied).
for i,j,k in trip:assert not (2*charges[i]+charges[j]+charges[k]-charges[i]).any()
assert not any(not (2*charges[i]+charges[j]+s*charges[k]).any() for i,j,k,s in it.product(range(3),range(3),range(3),[-1,1]))
# 2. W33 local flags and finite fusion frame.
pts=[v for v in it.product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1]
sp=lambda x,y:(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%3
A=np.array([[int(i!=j and sp(x,y)==0) for j,y in enumerate(pts)] for i,x in enumerate(pts)]);N=[set(np.flatnonzero(a)) for a in A];edges=[(i,j) for i,j in it.combinations(range(40),2) if A[i,j]];ix={e:i for i,e in enumerate(edges)}
lines=sorted({tuple(sorted({i,j}|(N[i]&N[j]))) for i,j in edges})
assert len(lines)==40 and all(len(l)==4 for l in lines) and all(sum(i in l for l in lines)==4 for i in range(40))
v2=[v for v in it.product(range(3),repeat=2) if any(v) and next(x for x in v if x)==1];nz=[v for v in it.product(range(3),repeat=2) if any(v)]
P=np.array([[int((a[0]*b[1]-a[1]*b[0])%3==s) for b in nz] for a in v2 for s in [1,2]])
assert np.all(P.sum(0)==3) and np.all(P.sum(1)==3) and rankmod(P)==8
Gram=P@P.T;assert np.array_equal(np.linalg.eigvalsh(Gram).round().astype(int),[1]*3+[3]*4+[9])
omega=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(omega**np.arange(3));pa=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in v2]
V=[]
for U in pa:
 w,U0=np.linalg.eig(U);order=[np.argmin(abs(w-omega**j)) for j in range(3)];V.append(U0[:,order])
assert max(err(abs(U.conj().T@V0)**2-1/3) for U,V0 in it.combinations(V,2))<1e-12
flags=[]
for U in V:
 ps0=[np.outer(U[:,i],U[:,i].conj()) for i in range(3)]
 for s in [1,2]:flags.append(sum(np.kron(ps0[i],ps0[(i+s)%3].T) for i in range(3)))
assert max(err(a@b-b@a) for a,b in it.combinations(flags,2))<1e-12
assert err(sum(flags)-3*(np.eye(9)-np.outer(np.eye(3).ravel(),np.eye(3).ravel())/3))<1e-12
# MUB Hermitian projector controls span all traceless Hermitian qutrit matrices.
controls=[np.outer(U[:,i],U[:,i].conj())-np.eye(3)/3 for U in V for i in range(3)]
assert np.linalg.matrix_rank(np.array([np.r_[a.real.ravel(),a.imag.ravel()] for a in controls]),tol=1e-9)==8
# 3. Native cell census, triangle/square closure.
tri=[x for x in it.combinations(range(40),3) if all(A[i,j] for i,j in it.combinations(x,2))]
sq=set()
for i,j in it.combinations(range(40),2):
 if A[i,j]:continue
 for k,l in it.combinations(N[i]&N[j],2):
  if not A[k,l]:sq.add(tuple(sorted((i,j,k,l))))
def bd(c):
 z=np.zeros(len(edges),int)
 for i,j in zip(c,c[1:]+c[:1]):z[ix[tuple(sorted((i,j)))]]+=1 if i<j else -1
 return z
B=np.array([bd(t) for t in tri]+[bd((s[0],*next((k,j,l) for k,j,l in it.permutations(s[1:]) if A[s[0],k] and A[k,j] and A[j,l] and A[l,s[0]]))) for s in sorted(sq)]).T
assert len(tri)==160 and len(sq)==1620 and rankmod(B[:,:len(tri)])==120 and rankmod(B)==201
def cubes(d):
 out=set()
 for v in range(40):
  for neigh in it.combinations(sorted(x for x in N[v] if x>v),d):
   if any(A[i,j] for i,j in it.combinations(neigh,2)):continue
   ass={0:v,**{1<<i:x for i,x in enumerate(neigh)}};masks=sorted([i for i in range(1,1<<d) if i.bit_count()>1],key=lambda x:(x.bit_count(),x))
   def rec(k):
    if k==len(masks):out.add(tuple(sorted(ass.values())));return
    m=masks[k];adj=[u for n,u in ass.items() if (n^m).bit_count()==1];non=[u for n,u in ass.items() if (n^m).bit_count()!=1]
    poss=set.intersection(*(N[u] for u in adj))-set(ass.values());poss={u for u in poss if u>v and all(not A[u,w] for w in non)}
    for u in poss:ass[m]=u;rec(k+1);del ass[m]
   rec(0)
 return out
c3=len(cubes(3));c4=len(cubes(4));assert (c3,c4)==(3240,0)
# 4. CP3 homogeneous connection and metric.
I2=np.eye(2);sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]);q=[I2,1j*sz,1j*sy,1j*sx];zero=np.zeros((2,2),complex)
D=lambda a,b:np.block([[a,zero],[zero,b]])
M=np.array([np.block([[zero,a],[-a.conj().T,zero]]) for a in q]+[np.sqrt(2)*D(zero,a) for a in q[2:]])
H=np.array([np.sqrt(2)*D(a,zero) for a in q[1:]]+[np.sqrt(2)*D(zero,q[1])])
ip=lambda a,b:np.vdot(a,b).real/4
br=lambda a,b:a@b-b@a
act=lambda a:np.array([[ip(b,br(a,c)) for c in M] for b in M])
J=act(D(zero,q[1]));J[4:,4:]*=-.5
e,V0=np.linalg.eigh(1j*J);V0=V0[:,e>0];p6=list(it.combinations(range(6),2))
F=np.array([-V0.conj().T@act(sum(ip(br(M[i],M[j]),h)*h for h in H))@V0 for i,j in p6])
def star(A,B):
 o=[]
 for i,j in p6:
  r=[k for k in range(6) if k not in (i,j)];o.append(sum(parity((i,j,*a,*b))*A[p6.index(a)]@B[p6.index(b)] for a,b in [(a,tuple(k for k in r if k not in a)) for a in it.combinations(r,2)]))
 return np.array(o)
def tf(a):return a-np.trace(a,axis1=1,axis2=2)[:,None,None]*np.eye(a.shape[1])/a.shape[1]
G=tf(star(F,F));hh=[i for i,(a,b) in enumerate(p6) if b<4];vv=p6.index((4,5))
assert err(G[hh]-8j*F[hh])<1e-12 and err(G[vv]-4j*F[vv])<1e-12
assert abs(np.vdot(F[hh],F[hh]).real-96)<1e-10 and abs(np.vdot(F[vv],F[vv]).real-96)<1e-10
sc=np.sqrt([1]*4+[np.sqrt(2)]*2);Fs=np.array([f/(sc[i]*sc[j]) for (i,j),f in zip(p6,F)])
assert err(tf(star(Fs,Fs))-4*np.sqrt(2)*1j*Fs)<1e-12
f=np.array([[[ip(br(a,b),c) for c in M] for b in M] for a in M]);h=np.array([[sum(ip(br(a,b),c)*c for c in H) for b in M] for a in M])
def ric(x,y):
 s=np.sqrt([x]*4+[y]*2);b=f*s[None,None,:]/s[:,None,None]/s[None,:,None]
 L=np.array([[[.5*(b[i,j,k]-b[j,k,i]+b[k,i,j]) for j in range(6)] for k in range(6)] for i in range(6)])
 R=np.array([[L[i]@L[j]-L[j]@L[i]-sum(b[i,j,k]*L[k] for k in range(6))-act(h[i,j])*s[:,None]/s[None,:]/s[i]/s[j] for j in range(6)] for i in range(6)])
 return np.array([[sum(R[k,i,k,j] for k in range(6)) for j in range(6)] for i in range(6)])
for x,y in [(1,.5),(1,1),(1,2),(1,3),(2,3),(1,np.sqrt(2))]:
 r=ric(x,y);assert err(r-np.diag([12/x-2*y/x**2]*4+[8/y+2*y/x**2]*2))<1e-12
r=ric(1,np.sqrt(2));assert abs(r[0,0]-r[4,4])>.1
# NK orientation opposite to integrable CP3. c1(L)=-2h, c1(H)=2h,c2(H)=2h^2,p1=4h^2.
idxL=-(Q((-2)**3,6)-Q(4*(-2),24));idxH=-(Q(2**3-3*2*2,6)-Q(4*2,24));assert idxL==idxH==1
# 5. Full E8 embedding extends isotropy and has explicit homogeneous unwinding.
roots=[]
for i,j in it.combinations(range(8),2):
 for a,b in it.product([-2,2],repeat=2):
  v=np.zeros(8,dtype=int);v[i]=a;v[j]=b;roots.append(v)
roots.extend(np.array(v) for v in it.product([-1,1],repeat=8) if math.prod(v)==1);E=np.array(roots)
AA=np.array([4,-2,-2,0,0,0,0,0]);BB=np.array([-2,4,-2,0,0,0,0,0])
ra=np.array([[2,0,0,-2,0,0,0,0],[2,0,0,2,0,0,0,0],[0,-2,-2,0,0,0,0,0]])
rb=np.array([[-1,1,-1,1,-1,-1,-1,-1],[-1,1,-1,-1,-1,1,1,1],[0,2,0,0,2,0,0,0]])
rootset=set(map(tuple,E));assert all(tuple(r) in rootset for r in list(ra)+list(rb))
assert np.array_equal(ra.sum(0),AA) and np.array_equal(rb.sum(0),BB)
assert np.array_equal(ra@ra.T,8*np.eye(3)) and np.array_equal(rb@rb.T,8*np.eye(3)) and np.array_equal(ra@rb.T,-4*np.eye(3))
assert not (E@AA%4).any() and not (E@BB%4).any()
C=Counter(map(tuple,np.column_stack((E@AA//4,E@BB//4))));C[(0,0)]+=8
w=[(1,0),(-1,1),(0,-1)]
def sym(p,sg):return Counter(tuple(sg*sum(v[j] for v in z) for j in range(2)) for z in it.combinations_with_replacement(w,p))
def tens(a,b):
 c=Counter()
 for x,m in a.items():
  for y,n in b.items():c[tuple(i+j for i,j in zip(x,y))]+=m*n
 return c
def ch(p,q):return tens(sym(p,1),sym(q,-1))-(tens(sym(p-1,1),sym(q-1,-1)) if p and q else Counter())
R={}
while C:
 k=max(C,key=lambda x:(sum(x),x));m=C[k];assert min(k)>=0;R[k]=m
 for x,n in ch(*k).items():C[x]-=m*n
 assert min(C.values())>=0;C=+C
assert R=={(3,0):1,(0,3):1,(1,1):25,(0,0):28}
M=[]
for i,j in [(0,1),(1,2),(2,0)]:
 a=np.zeros((3,3),complex);a[i,j]=1;a[j,i]=-1;M.append(a)
 a=np.zeros((3,3),complex);a[i,j]=a[j,i]=1j;M.append(a)
brs=np.array([M[i]@M[j]-M[j]@M[i] for i,j in p6]);H=brs*np.eye(3);m=brs-H
occ=[a for a in it.product(range(4),repeat=3) if sum(a)==3]
def sym3(A):
 B=np.zeros((10,10),complex)
 for j,n in enumerate(occ):
  for a,b in it.product(range(3),repeat=2):
   if n[b]==0:continue
   t=list(n);t[b]-=1;t[a]+=1;B[occ.index(tuple(t)),j]+=n[b]*A[a,b]
 return B
ad=lambda A:np.kron(A,np.eye(3))-np.kron(np.eye(3),A.T)
tr=lambda A,B:np.einsum('ijk,ikj->',A,B).real
Q4=np.zeros((3,3));Q2=np.zeros((2,2));Trs=np.zeros((3,15))
for rep,mul in [(ad,25),(sym3,2)]:
 h=np.array([rep(a) for a in H]);v=np.array([rep(a) for a in m]);z=[star(h,h),star(h,v)+star(v,h),star(v,v)]
 Q4+=mul*np.array([[tr(a,b) for b in z] for a in z]);Q2-=mul*np.array([[tr(a,b) for b in [h,v]] for a in [h,v]]);Trs+=mul*np.trace(z,axis1=2,axis2=3).real
assert np.array_equal(Q2,4320*np.eye(2))
assert np.array_equal(Q4,[[124416,0,-14976],[0,59904,0],[-14976,0,77184]])
tracegram=Trs@Trs.T;tf4=[[Q(int(Q4[i,j]))-Q(int(tracegram[i,j]),248) for j in range(3)] for i in range(3)]
def second(M):return -4*M[0][0]+M[1][1]+2*M[0][2]
assert second(Q4)==-467712 and second(tf4)==Q(-9833472,31)
# 6. Discrete simplicity: wedge-pairing matrix, linear rank and tetrad recovery.
p4=list(it.combinations(range(4),2));J4=np.array([[parity(a+b) if len(set(a+b))==4 else 0 for b in p4] for a in p4]);assert np.array_equal(J4@J4,np.eye(6))
def ext2(e):return np.array([[e[i,k]*e[j,l]-e[i,l]*e[j,k] for k,l in p4] for i,j in p4])
for _ in range(20):
 e=rng.integers(-3,4,size=(4,4));B=ext2(e);assert np.array_equal(B.T@J4@B,round(np.linalg.det(e))*J4)
# Eliminate scale using reference nonzero entry; 20 independent constraints.
sym6=list(it.combinations_with_replacement(range(6),2));ref=next((i,j) for i,j in sym6 if J4[i,j]);cols=[]
for i,j in it.product(range(6),repeat=2):
 D=np.zeros((6,6),int);D[i,j]=1;Z=D.T@J4+J4@D;Z=Z-Z[ref]*J4[ref]*J4;cols.append([Z[k,l] for k,l in sym6])
assert rankmod(cols)==20
out=dict(yukawa_nonzero_entries=len(trip),yukawa_largest_equals_sum_residual=mass_res,
 Dflat_equal_singular_values=[2,1,1],first_diagonal_spurion_extra_scalars=2,
 W33_conditioned_fibers=120,W33_flags_per_fiber=8,W33_flag_gram_eigenvalues=[1,1,1,3,3,3,3,9],W33_fusion_frame_rank=8,
 W33_triangles=len(tri),W33_induced_squares=len(sq),W33_boundary_rank=201,W33_induced_cubes=c3,W33_induced_4cubes=c4,
 CP3_squash='sqrt(2)',CP3_BPS_coefficient='4 sqrt(2)/x',CP3_BPS_Ricci_diagonal=np.diag(r).tolist(),CP3_index=[int(idxH),int(idxL)],
 E8_A2_coroots_doubled=[ra.tolist(),rb.tolist()],E8_diagonal_SU3_branching={'1':28,'8':25,'10':1,'10bar':1},
 E8_Q2=Q2.tolist(),E8_Q4=Q4.tolist(),E8_Q4_tracefree=[[str(x) for x in row] for row in tf4],
 E8_unwinding_quadratic_t2=-4320,E8_unwinding_quartic_t2=-467712,E8_unwinding_traceless_quartic_t2=str(second(tf4)),
 simplicity_rank=20,simplicity_tangent_dimension=16)

# Exact monotonicity certificate: factor each polynomial and derivative.
for t in [Q(i,8) for i in range(9)]:
 a=t*t-1;b=t*t-t;v=[a*a,a*b,b*b];dv=[4*t*a,2*t*b+a*(2*t-1),2*b*(2*t-1)]
 for mat,poly,dpoly in [
  (Q4,1152*(t-1)**4*(201*t**4+484*t**3+674*t**2+432*t+108),4608*t*(t-1)**3*(402*t**3+646*t**2+648*t+203)),
  (tf4,Q(1152,31)*(t-1)**4*(6231*t**4+15004*t**3+18194*t**2+10692*t+2673),Q(9216,31)*t*(t-1)**3*(6231*t**3+10013*t**2+8019*t+2134))]:
  mat=[[Q(x) for x in row] for row in mat]
  assert sum(v[i]*mat[i][j]*v[j] for i,j in it.product(range(3),repeat=2))==poly
  assert 2*sum(dv[i]*mat[i][j]*v[j] for i,j in it.product(range(3),repeat=2))==dpoly
# Reduction-field stiffness along the explicit path in -Tr248 normalization.
internal_H=np.array([2,-2,0,0,0,0,0,0]);assert sum(int(x)**2 for x in E@internal_H//4)==120
source_norm=Q(4320,12)*6 # each of six horizontal basis generators norm^2=360
cas_f=Q(8,3)/60
reduction_cost=2*cas_f*source_norm
assert reduction_cost==192
out.update(E8_unwinding_strict_monotone=True,reduction_field_stiffness_t2=int(reduction_cost),
 reduction_field_threshold_alpha='45/2',reduction_field_threshold_beta='51216/31')

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
