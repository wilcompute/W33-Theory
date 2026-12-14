"""TOE 2026-12-14: vacuum competition, loop response, mobile-code RG, H27 collisions, two-fault hybrid gadget."""
import ast,itertools as it,math,json,sys
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path
import numpy as np
import sympy as s
from scipy.optimize import brentq
out={}
# 1. Competing microscopic vacuum terms and uniform remainder certificate.
a=1.25;qc=(math.sqrt(2)-1)**2
potential=lambda q:a*(6*q-q*q)/8-math.sqrt(1+2*q)
der=lambda q:a*(6-2*q)/8-1/math.sqrt(1+2*q)
q0=brentq(der,0,1/3)
assert der(0)<0<der(qc)
assert 1/(1+2/3)**1.5-a/4>0
kappa=.05
# Per site half-action Tr log(I-kW): dimension8 spin transport, no winding L>=9 through length7.
# leading -6*kappa^4*c(q); gauge doublet gives -12*kappa^4*c(q).
# multiply by a/(12*kappa^4); auxiliary ground energy -sqrt(1+2q).
rem=a*16*kappa**8/(8*(1-kappa))/(12*kappa**4)
lo,hi=.08,.15
gap=min(potential(lo),potential(hi))-potential(q0)
assert 0<lo<q0<hi<qc and gap>2*rem
out['vacuum']=dict(q=q0,beta=math.sqrt(q0),potential=potential(q0),critical_q=qc,certified_q_interval=[lo,hi],remainder_bound=rem,outside_gap=gap,auxiliary_mass=1,auxiliary_coupling_squared=2,relative_strength=a)
# Exact auxiliary eigenvalues for all sampled q, no inserted quartic Landau potential.
for q in np.linspace(0,1/3,31):
 H=np.array([[1,math.sqrt(2*q)],[math.sqrt(2*q),-1]])
 assert abs(np.linalg.eigvalsh(H)[0]+math.sqrt(1+2*q))<1e-12
# 2. Native loop area moments: exact electric onset at six exchanges, shear at eight.
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
steps=np.vstack([np.c_[np.zeros(4,int),tet],[1,0,0,0],[-1,0,0,0]])
def area4(p):
 A=sum((np.outer(steps[i],steps[j])-np.outer(steps[j],steps[i]) for i,j in it.combinations(p,2)),np.zeros((4,4),int))
 assert not (A%2).any()
 A//=2
 return np.r_[A[0,1:],A[2,3],A[3,1],A[1,2]]
M={}
for n in [4,6]:
 A=np.array([area4(p) for p in it.permutations(range(n))]);M[n]=A.T@A
assert np.array_equal(M[4],np.diag([0]*3+[32]*3))
assert np.array_equal(M[6],np.diag([480]*3+[960]*3))
assert Fraction(5,2)<1/qc
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);I=np.eye(2)
words=sorted(set(it.permutations([0,0,1,1,2,2,3,3])))
areas=np.array([sum((np.cross(tet[p[i]],tet[p[j]]) for i in range(8) for j in range(i+1,8)),np.zeros(3))/2 for p in words])
runs=[]
for p in words:
 k=next(i for i in range(8) if p[i]!=p[i-1]);q=p[k:]+p[:k];r=[]
 for i in q:
  if r and r[-1][0]==i:r[-1][1]+=1
  else:r.append([i,1])
 runs.append(r)
def moment(g):
 B=np.linalg.cholesky(g);E=[(I+np.einsum('i,ijk->jk',v@B,sig))/4 for v in tet]
 D=[[2*e,2*e@(2*e-I)] for e in E];w=[]
 for r in runs:
  m=I
  for i,n in r:m=m@D[i][n-1]
  w.append(np.trace(m).real)
 return np.einsum('n,ni,nj->ij',w,areas,areas)
beta=.3;g0=beta**2*np.eye(3);mom=moment(g0)
assert np.max(np.abs(mom-np.eye(3)*mom[0,0]))<1e-10
jac=[]
for i,j in it.combinations_with_replacement(range(3),2):
 dg=np.zeros((3,3));dg[i,j]=dg[j,i]=1;eps=1e-5
 D=(moment(g0+eps*dg)-moment(g0-eps*dg))/(2*eps);D2=(moment(g0+eps/2*dg)-moment(g0-eps/2*dg))/eps
 assert np.max(np.abs(D-D2))<1e-5
 jac.append(D.tolist())
assert abs(jac[1][0][1]-7.468704)<1e-5
# Check loop formula against actual full 8x8 coin products for sample words.
E=[(I+beta*np.einsum('i,ijk->jk',v,sig))/4 for v in tet]
roots=[]
for e in E:
 a,Q=np.linalg.eigh(e);roots.append((Q*np.sqrt(a))@Q.conj().T)
V=np.vstack(roots);C=2*V@V.conj().T-np.eye(8)
for p,r in zip(words[::79],runs[::79]):
 prod=I
 for i,j in zip(p,p[1:]+p[:1]):prod=prod@C[2*i:2*i+2,2*j:2*j+2]
 R=I
 for i,n in r:R=R@(2*E[i]@np.linalg.matrix_power(2*E[i]-I,n-1))
 assert abs(np.trace(prod)-np.trace(R))<1e-12
out['gauge']=dict(area_moments={str(n):M[n].tolist() for n in M},electric_to_magnetic_leading='10*kappa^2*lambda^2',convergence_bound_ratio=2.5,required_metric_ratio_min=1/qc,eight_step_words=len(words),eight_step_area_types=len(set(map(tuple,areas))),eight_step_moment=mom.tolist(),eight_step_derivatives=jac,shear_sign='positive; minimal Maxwell negative')
# 3. Full polynomial RG in multigraded residue sectors, all operations unit eliminations.
U,F,G=s.symbols('U F G');u,f,g=s.symbols('u f g')
D=[s.Matrix([[g,u*f,f*f]]),s.Matrix([[-u*f,-f*f,0],[g,0,-f],[0,g,u]]),s.Matrix([f,-u,g])]
sh=[[(0,0,0)],[(0,0,1),(1,1,0),(0,2,0)],[(1,1,1),(0,2,1),(1,2,0)],[(1,2,1)]]
red=lambda x:s.Poly(s.expand(x),U,F,G,modulus=3).as_expr()
counts=Counter();blocks=[];cancellations=Counter()
for r in it.product(range(3),repeat=3):
 A=[]
 for k,d in enumerate(D):
  mat=s.zeros(*d.shape)
  for i,j in it.product(range(d.rows),range(d.cols)):
   if d[i,j]==0:continue
   p,c=s.Poly(d[i,j],u,f,g).terms()[0]
   res=[(r[l]-sh[k+1][j][l])%3 for l in range(3)]
   tar=[(r[l]-sh[k][i][l])%3 for l in range(3)]
   ex=[(res[l]+p[l]-tar[l])//3 for l in range(3)];assert all(v>=0 for v in ex)
   mat[i,j]=c*U**ex[0]*F**ex[1]*G**ex[2]
  A.append(mat)
 assert A[0]*A[1]==s.zeros(1,3) and A[1]*A[2]==s.zeros(3,1)
 ops=[]
 while True:
  found=next(((k,i,j) for k,a in enumerate(A) for i,j in it.product(range(a.rows),range(a.cols)) if a[i,j] in [1,-1]),None)
  if found is None:break
  k,i,j=found;a=A[k];val=a[i,j];rs=[p for p in range(a.rows) if p!=i];cs=[p for p in range(a.cols) if p!=j]
  ops.append(dict(differential=k+1,pivot=[i,j],value=int(val),row_coefficients=[str(a[p,j]/val) for p in rs],column_coefficients=[str(a[i,p]/val) for p in cs]))
  cancellations[k+1]+=1
  A[k]=(a.extract(rs,cs)-a.extract(rs,[j])*a.extract([i],cs)/val).applyfunc(red)
  if k>0:A[k-1]=A[k-1].extract(range(A[k-1].rows),rs)
  if k<2:A[k+1]=A[k+1].extract(cs,range(A[k+1].cols))
  assert (A[0]*A[1]).applyfunc(red)==s.zeros(A[0].rows,A[1].cols) and (A[1]*A[2]).applyfunc(red)==s.zeros(A[1].rows,A[2].cols)
 dims=(A[0].rows,A[0].cols,A[1].cols,A[2].cols);counts[dims]+=1
 if dims==(1,2,1,0):assert A[0]==s.Matrix([[G,F]]) and A[1]==s.Matrix([-F,G])
 elif dims==(1,3,3,1):
  assert A[0]==s.Matrix([[G,U,F]]) and A[1]==s.Matrix([[-U,-F,0],[G,0,-F],[0,G,U]]) and A[2]==s.Matrix([F,-U,G])
 blocks.append(dict(residue=r,dimensions=dims,matrices=[str(a) for a in A],operations=ops))
assert counts=={(0,0,0,0):23,(1,2,1,0):3,(1,3,3,1):1}
assert cancellations=={1:23,2:49,3:26}
out['mobile_RG']=dict(blocks=blocks,unit_cancellations=dict(cancellations),active=9,product=72)
# Original-coordinate exact distance L3; stabilizer quotient tested, not merely syndrome.
L=3;N=L**3;I=np.eye(N,dtype=int);grid=np.arange(N).reshape((L,)*3)
shift=lambda j:I[np.roll(grid,1,axis=j).ravel()]
x,y,z=[shift(j) for j in range(3)];u=x-I;v=y-I;w=z-I;F=I+x+y;G=I+x@x+z;O=0*I
H1=np.column_stack([G,u@F,v@F,w@F])%3
H2=np.block([[-F,O,O,O],[x+I,-v,-w,O],[O,u,O,-w],[I,O,u,v]])%3
assert not (H1@H2%3).any()
distance=[];loops=[]
for H,S in [(H1,H2.T),(H2.T,H1)]:
 A=S.copy();r=0;piv=[]
 for j in range(A.shape[1]):
  ix=np.flatnonzero(A[r:,j])
  if not len(ix):continue
  k=r+ix[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3;A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%3;piv.append(j);r+=1
  if r==len(A):break
 def reduce(v):
  for j,p in enumerate(piv):v=(v-v[p]*A[j])%3
  return v
 labels={}
 for i in range(H.shape[1]):
  for c in [1,2]:
   sy=tuple(H[:,i]*c%3);vec=np.zeros(H.shape[1],int);vec[i]=c
   if not any(sy):assert not reduce(vec.copy()).any()
   for j,d in labels.get(sy,[]):
    if j==i:continue
    v0=vec.copy();v0[j]=-d%3;assert not reduce(v0).any()
   labels.setdefault(sy,[]).append((i,c))
 assert len(labels)==2*H.shape[1] and (0,)*H.shape[0] not in labels
 distance.append(dict(syndrome_rows=H.shape[0],distinct_weight_one_labels=len(labels),stabilizer_rank=r))
 if H.shape[0]==N:
  for j in range(3):
   p=[0,0,0];ids=[]
   for k in range(L):p[j]=k;ids.append(grid[tuple(p)])
   v0=np.zeros(4*N,int);v0[(j+1)*N+np.array(ids)]=1
   assert not (H@v0%3).any() and reduce(v0).any()
   loops.append(reduce(v0))
  assert len({tuple(sum((a*b for a,b in zip(c,loops)),np.zeros(4*N,int))%3) for c in it.product(range(3),repeat=3)})==27
assert sum(a['stabilizer_rank'] for a in distance)==99
out['mobile_distance']=dict(L=3,n=108,k=9,d=3,census=distance,independent_strings=3)
# 4. H27 braided, label-changing collision; common qutrit phase-space geometry.
H=list(it.product(range(3),repeat=3));e=(0,0,0)
def mul(a,b):return ((a[0]+b[0])%3,(a[1]+b[1])%3,(a[2]+b[2]+a[0]*b[1])%3)
def inv(a):return (-a[0]%3,-a[1]%3,(-a[2]+a[0]*a[1])%3)
def pair(a,b):return (a[0]*b[1]-a[1]*b[0])%3
def braid(a,b):
 return mul(mul(a,b),inv(a)),a,pair(a,b)
def apply(a,i):
 a=list(a);x,y,p=braid(a[i],a[i+1]);a[i:i+2]=[x,y];return tuple(a),p
def word(a,w):
 p=0
 for i in w:a,c=apply(a,i);p+=c
 return a,p%3
assert all(word(a,[0,1,0])==word(a,[1,0,1]) for a in it.product(H,repeat=3))
assert all(mul(*braid(a,b)[:2])==mul(a,b) for a,b in it.product(H,repeat=2))
conj={tuple(sorted({mul(mul(b,a),inv(b)) for b in H})) for a in H}
assert Counter(map(len,conj))=={1:3,3:8}
# Exact non-Abelian braiding phase and label changes; guard vacuum to obtain sparse spacetime RG.
P={p:tuple(p) for p in H};idx={p:i for i,p in enumerate(H)}
def coll(a,b,c):
 if e in [a,b,c]:return a,b,c,0
 x,z,p=braid(a,c);return x,b,z,p
assert len({coll(a,b,c)[:3] for a,b,c in it.product(H,repeat=3)})==27**3
# Collision conserves sum abelianized charges, swaps moving labels and preserves occupied supports.
changed=0
for a,b,c in it.product(H,repeat=3):
 x,y,z,p=coll(a,b,c)
 assert (x==e)==(a==e) and (y==e)==(b==e) and (z==e)==(c==e)
 assert tuple((a[i]+b[i]+c[i])%3 for i in [0,1])==tuple((x[i]+y[i]+z[i])%3 for i in [0,1])
 changed+= (a,b,c)!=(x,y,z)
# Non-Clifford on three ternary digit registers: group conjugation has bilinear central shift.
def tick(A):
 A=A.copy();p=0
 for j in range(A.shape[1]):
  a,b,c,r=coll(*(H[i] for i in A[:,j]));A[:,j]=[idx[a],idx[b],idx[c]];p+=r
 return np.array([np.roll(A[0],-1),A[1],np.roll(A[2],1)]),p%3
def embed(A,b):
 B=np.zeros((3,b*A.shape[1]),int);B[:,::b]=A;return B
rng=np.random.default_rng(12142026)
cases=0
for L,b in [(1,3),(3,3),(4,9),(5,5)]:
 for _ in range(100):
  A=rng.integers(0,27,size=(3,L));a,p=tick(A);B=embed(A,b);q=0
  for j in range(b):B,t=tick(B);q+=t
  assert np.array_equal(B,embed(a,b)) and p==q%3;cases+=1
# W33 symplectic projective labels for two H27 abelianized charges.
def norm(a):
 a=np.array(a,dtype=int);p=np.flatnonzero(a);return tuple(a*a[p[0]]%3)
pts={norm(a) for a in it.product(range(3),repeat=4) if any(a)}
symp=lambda a,b:(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2])%3
edges=sum(symp(a,b)==0 for a,b in it.combinations(pts,2))
assert len(pts)==40 and edges==240
assert all(symp(a,b)==symp(a[2:]+a[:2],b[2:]+b[:2]) for a,b in it.product(pts,repeat=2))
out['braided_QCA']=dict(group_order=27,conjugacy_class_counts=dict(Counter(map(len,conj))),braid_cases=27**3,guarded_collision_changed=changed,RG_tests=cases,W33_points=len(pts),W33_edges=edges)
# Actual charge module local fusion: q_0 -> -q_x^2-q_z differs by -G, not translation.
# Local spectral-projector partial isometry on syndrome G support: swap 100 with 022, all others fixed.
synd=list(it.product(range(3),repeat=3));S=np.eye(27);i=synd.index((1,0,0));j=synd.index((0,2,2));S[[i,j]]=S[[j,i]]
assert np.array_equal(S@S,np.eye(27)) and np.array_equal((np.array(synd[i])-np.array(synd[j]))%3,[1,1,1])
out['module_collision']=dict(initial=synd[i],final=synd[j],difference='G',weight_change=[1,2])
# 5. Reuse prior audited circuit construction without executing its other simulations.
source=Path(__file__).with_name('toe_20261214_interacting_rg_induced_fields.py').read_text(encoding='utf-8')
tree=ast.parse(source);wanted={'rank','null','words','Zlogical','echelon','hybrid_audit'}
for n in tree.body:
 if isinstance(n,ast.FunctionDef) and n.name in wanted-{'hybrid_audit'}:exec(compile(ast.Module(body=[n],type_ignores=[]),'<prior>','exec'))
node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='hybrid_audit')
src=ast.get_source_segment(source,node)
src=src.replace('tally=Counter();prob=Counter()','tally=Counter();prob=Counter();loc=[]')
src=src.replace('  for p in choices:\n','  loc.append([])\n  for p in choices:\n')
src=src.replace('   v=A[:,cols]@p%3','   v=A[:,cols]@p%3\n   loc[-1].append((tuple(v[:nf]),tuple(v[nf:]),80//den))')
src=src.replace(' return dict(source=',' return (dict(source=')
src=src.replace('weighted_numerator_over80=dict(prob))','weighted_numerator_over80=dict(prob)),loc,key,codeZs,Cs,zs,ls,lt,zt,nf)')
exec(src)
pts=np.array([p for p in it.product(range(3),repeat=2) if any(p)])
CA=np.array([[1,1,1]]);la=np.array([0,1,2]);CB=pts.T;lb=np.ones(8,dtype=int)
A=hybrid_audit(CA,la,CB,lb);B=hybrid_audit(CB,lb,CA,la)
def neg(k):return tuple(-int(x)%3 for x in k)
def aggregate(loc,key):
 a=Counter()
 for ls in loc:
  for f,v,w in ls:a[f+key(np.array(v))]+=w
 return a
def groups(a):
 g=Counter()
 for k,w in a.items():g[k[:-2]]+=w
 return g
def ordered(a):
 g=groups(a)
 return sum(w*(g[neg(k[:-2])]-a[neg(k)]) for k,w in a.items())
def within(obj):
 loc,key=obj[1:3];a=aggregate(loc,key)
 n=ordered(a)-sum(ordered(aggregate([l],key)) for l in loc)
 assert n%2==0
 return n//2,a
nA,aA=within(A);nB,aB=within(B)
assert nA>0 and nB>0
# Every accepted single fault in A is equivalent to unique or chosen one-site residual.
keyA=A[2];paulis={}
for i,a,b in it.product(range(8),range(3),range(3)):
 if not (a or b):continue
 v=np.zeros(16,int);v[i]=a;v[8+i]=b
 paulis.setdefault(keyA(v),(i,a,b))
dist=Counter()
for ls in A[1]:
 for f,v,w in ls:
  if any(f):continue
  k=keyA(np.array(v))
  if any(k):dist[paulis[k]]+=w
# Tdag X^a Z^b T has 3 equal squared Fourier coefficients when a nonzero.
ell=lambda x:(x+1)%3-1
omega=np.exp(2j*np.pi/3);zeta=np.exp(2j*np.pi/9)
after=Counter()
for (i,a,b),w in dist.items():
 coeff=[sum(zeta**(ell(t)-ell((t+a)%3))*omega**((b-c)*t) for t in range(3))/3 for c in range(3)]
 target=[1/3]*3 if a else [int(c==b) for c in range(3)]
 assert np.max(np.abs(np.abs(coeff)**2-target))<1e-12
 for c in range(3):
  if target[c]:after[(i,a,c)]+=w*(1 if a else 3)
# after has units 1/(3*80); phase-gate faults have units 1/80.
Tdist=Counter({(i,a,b):10 for i,a,b in it.product(range(8),range(3),range(3)) if a or b})
def vec(p):
 i,a,b=p;v=np.zeros(16,int);v[i]=a;v[8+i]=b;return v
def bad(k):return not any(k[:-2]) and any(k[-2:])
def both(d1,d2,distinct=False):
 return sum(w*z for p,w in d1.items() for q,z in d2.items() if (not distinct or p[0]!=q[0]) and bad(keyA((vec(p)+vec(q))%3)))
nTT=both(Tdist,Tdist,True)//2
assert nTT==800 # 8 malignant choices times 10^2
nAT=both(after,Tdist)
# Cross B converter: incoming one-site Pauli shifts its Bell flags and the logical correction.
_,locB,keyB,Zs,Cs,zs,ls,lt,zt,nf=B
gB=groups(aB)
def second(p):
 v=vec(p);x,z=v[:8],v[8:]
 f=(0,)*(nf-len(Zs)-len(Cs))+tuple(-Zs@x%3)+tuple(Cs@z%3)
 k=keyB(np.r_[lt*(zs@x),zt*(ls@z)]%3)
 assert not any(k[:-2])
 return gB[neg(f+k[:-2])]-aB[neg(f+k)]
nAB=sum(w*second(p) for p,w in after.items())
nTB=sum(w*second(p) for p,w in Tdist.items())
coeff=Fraction(3*(nA+nB+nTT+nTB)+nAT+nAB,19200)
assert coeff>0
# 1st order flags plus ideal terminal syndrome: exact single-location loss coefficient.
# A residual from first converter is projected out after T and second ideal conversion.
# B residual is flagged by ideal terminal syndrome; all T nonidentity single faults flagged.
single_flags=0
for obj in [A,B]:
 for ls in obj[1]:
  for f,v,w in ls:
   if any(f) or any(obj[2](np.array(v))):single_flags+=w
single_flags+=8*80
# rigorous union bound using exact two-fault coefficient, all >=3 errors union bound.
locations=A[0]['locations']+B[0]['locations']+8
assert locations==746
def bound(p):return locations*p+4*(coeff*p*p+math.comb(locations,3)*p**3)
p=Fraction(1,10000)
assert bound(p)<Fraction(1,12)
out['hybrid_pair_audit']=dict(locations=locations,within_A_numerator_over6400=nA,within_B_numerator_over6400=nB,phase_pair_numerator_over6400=nTT,A_phase_numerator_over19200=nAT,A_B_numerator_over19200=nAB,phase_B_numerator_over6400=nTB,accepted_logical_coefficient=float(coeff),coefficient_exact=str(coeff),single_rejection_coefficient=single_flags/80,ideal_outer_p=float(p),contraction_upper=float(bound(p)))

# 6. The first radial minimum is not generally stable to anisotropic deformations.
# Average four-step coefficient at zero tilt:
# cbar=(1-2Tr(g)+(4 sum diag(g)^2-(Tr g)^2-4 sum offdiag(g)^2)/3)/8.
X,Y,Z,Axy,Axz,Ayz=s.symbols('X Y Z Axy Axz Ayz')
gs=s.Matrix([[X,Axy,Axz],[Axy,Y,Ayz],[Axz,Ayz,Z]])
vs=[s.Matrix(v.tolist()) for v in tet];dot=lambda i,j:(vs[i].T*gs*vs[j])[0]
P=dot(0,1)*dot(2,3)+dot(0,2)*dot(1,3)+dot(0,3)*dot(1,2)
assert s.expand(P-(4*(X*X+Y*Y+Z*Z)-(X+Y+Z)**2-4*(Axy*Axy+Axz*Axz+Ayz*Ayz)))==0
# isotropic extension of first auxiliary spectral potential: -1/3 Tr sqrt(I+2g).
radial_q=out['vacuum']['q']
old_shear_hessian=1/(3*(1+2*radial_q)**1.5)-1.25/3
assert old_shear_hessian<0
# Alternative microscopic three-mode auxiliary with H_i = sigma_z+sqrt(b)*s_i(B)*sigma_x.
# More invariant realization is chiral block [[I,sqrt(b)B],[sqrt(b)B^T,-I]], 3 negative levels.
b=20.;qstar=.05;A=(3-qstar)*math.sqrt(1+b*qstar)/(2*b)
# dimensionless potential -cbar (up to additive const) - A/3 Tr sqrt(I+b*g)
def vfull(g):
 T=np.trace(g);P=4*np.sum(np.diag(g)**2)-T*T-4*sum(g[i,j]**2 for i,j in it.combinations(range(3),2))
 return (2*T-P/3)/8-A*np.sqrt(1+b*np.linalg.eigvalsh(g)).mean()
radius=.02;gstar=qstar*np.eye(3)
assert qstar-radius>0 and 3*(qstar+radius)<1
hmin=A*b*b/(12*(1+b*(qstar+radius))**1.5)-1/3
assert hmin>0
gap=.5*hmin*radius**2
rem=16*kappa**8/(8*(1-kappa))/(12*kappa**4)
assert gap>2*rem
# Full zero-tilt ball all six metric directions; finite determinant has local interior minimum.
for i in range(32):
 d=rng.normal(size=(3,3));d=(d+d.T)/2;d*=radius/np.linalg.norm(d)
 assert vfull(gstar+d)-vfull(gstar)>=gap-1e-12
 B=np.linalg.cholesky(gstar+d)
 H=np.block([[np.eye(3),math.sqrt(b)*B],[math.sqrt(b)*B.T,-np.eye(3)]])
 assert abs(np.linalg.eigvalsh(H)[:3].sum()+np.sqrt(1+b*np.linalg.eigvalsh(B@B.T)).sum())<1e-12
out['vacuum'].update(old_tracefree_diagonal_hessian=old_shear_hessian,stable_local_metric=dict(q=qstar,beta=math.sqrt(qstar),auxiliary_strength=A,coupling_squared=b,radius=radius,hessian_lower=hmin,boundary_gap=gap,remainder_bound=rem))
# 7. Phase-gate loss sensitivity: exact erasure of 1 physical share is correctable;
# any two erased antipodal affine sites expose logical Z and destroy full quantum recovery.
# Enumerate 28 pairs and all nonzero Z patterns; independent loss two-fault leading coefficient4.
pairs=[]
for i,j in it.combinations(range(8),2):
 detectable=any((a+b)%3 and not ((a*pts[i]+b*pts[j])%3).any() for a,b in it.product([1,2],repeat=2))
 assert detectable==bool(not ((pts[i]+pts[j])%3).any())
 if detectable:pairs.append([i,j])
assert len(pairs)==4
out['photonic_loss']=dict(affine_phase_layer_sites=8,uncorrectable_two_erasure_pairs=pairs,leading_known_erasure_failure_coefficient=4,scope='ideal independent known losses, affine layer only')


# 8. Universal encoded gate algebra: A-code transversal Fourier, quadratic phase and SUM.
F3=omega**np.outer(np.arange(3),np.arange(3))/math.sqrt(3)
VA=np.zeros((27,3),complex)
for a,t in it.product(range(3),repeat=2):VA[np.ravel_multi_index((t,(t+a)%3,(t-a)%3),(3,)*3),a]=1/math.sqrt(3)
Fk=np.kron(np.kron(F3,F3),F3)
assert np.max(np.abs(Fk@VA-VA@F3.conj()))<1e-12
S3=np.diag(omega**(np.arange(3)**2));Sk=np.kron(np.kron(S3,S3),S3)
assert np.max(np.abs(Sk@VA-VA@np.diag(omega**(2*np.arange(3)**2))))<1e-12
# Transversal SUM maps affine classical code words by addition, permuting gauges.
for a,b,t,h in it.product(range(3),repeat=4):
 x=np.array([t,t+a,t-a]);y=np.array([h,h+b,h-b])
 assert np.array_equal((x+y)%3,np.array([h+t,h+t+a+b,h+t-a-b])%3)
# Exact pair coefficient cross-check, including distinct-location restriction via alternative grouping.
# Reconstruct audits because A symbol was reused by auxiliary model.
auditA=hybrid_audit(CA,la,CB,lb);auditB=hybrid_audit(CB,lb,CA,la)
def independent_pair(obj):
 grouped=defaultdict(list);loc,key=obj[1:3]
 for i,ls in enumerate(loc):
  for f,v,w in ls:grouped[f].append((i,key(np.array(v)),w))
 total=0
 for f,ls in grouped.items():
  opp=neg(f)
  if opp not in grouped or f>opp:continue
  # group by syndrome; compare logical classes using aggregate weight.
  other=grouped[opp];G=defaultdict(Counter);L=defaultdict(Counter)
  for j,k,w in other:G[k[:-2]][k[-2:]]+=w;L[(j,k[:-2])][k[-2:]]+=w
  count=0
  for i,k,w in ls:
   d=G[neg(k[:-2])];e=L[(i,neg(k[:-2]))]
   count+=w*(sum(d.values())-d[neg(k[-2:])]-sum(e.values())+e[neg(k[-2:])])
  if f==opp:assert count%2==0;count//=2
  total+=count
 return total
assert independent_pair(auditA)==nA and independent_pair(auditB)==nB
# First-order flag coefficient plus union bounds for higher faults; ideal Pauli twirl of accepted relative channel.
p=Fraction(115,1000000);s1=Fraction(13757,20)
assert float(s1)==out['hybrid_pair_audit']['single_rejection_coefficient']
bnd=s1*p+math.comb(locations,2)*p*p+4*(coeff*p*p+math.comb(locations,3)*p**3)
assert bnd<Fraction(1,12)
options=188*8+362*80+188*2+8*8
pair_options=(options**2-(188*64+362*6400+188*4+8*64))//2
assert pair_options==476363560
out['hybrid_pair_audit'].update(pair_configurations=pair_options,location_pairs=math.comb(locations,2),improved_ideal_twirl_outer_p=float(p),improved_contraction_upper=float(bnd),universal_gate_checks=['Fourier inverse','quadratic phase inverse','SUM','T by code conversion'])
# 9. Non-Abelian fusion on H27, exact character calculation.
# Characters of 9 one-dimensional irreps and 2 Schrödinger irreps.
Hlist=list(it.product(range(3),repeat=3))
chars=[np.array([omega**(a*x+b*y) for x,y,z in Hlist]) for a,b in it.product(range(3),repeat=2)]
chars.extend(np.array([3*omega**(a*z) if x==y==0 else 0 for x,y,z in Hlist]) for a in [1,2])
C=np.array(chars)
assert np.max(np.abs(C@C.conj().T/27-np.eye(11)))<1e-12
def fusion(i,j):
 n=C.conj()@(C[i]*C[j])/27
 assert np.max(np.abs(n-n.real.round()))<1e-12
 return n.real.round().astype(int)
assert np.array_equal(fusion(9,9),np.r_[np.zeros(10,int),3])
assert np.array_equal(fusion(10,10),np.r_[np.zeros(9,int),3,0])
assert np.array_equal(fusion(9,10),np.r_[np.ones(9,int),0,0])
for a in Hlist:
 centralizer=[b for b in Hlist if mul(a,b)==mul(b,a)]
 if a[:2]!=(0,0):
  assert len(centralizer)==9 and all(mul(b,c)==mul(c,b) for b,c in it.product(centralizer,repeat=2))
assert 27+78*9==27**2
out['H27_quantum_double']=dict(pure_electric_fusion={'rho1*rho1':'3 rho2','rho2*rho2':'3 rho1','rho1*rho2':'sum 9 characters'},anyon_types=105,dimension_1=27,dimension_3=78,total_quantum_dimension=27,scope='standard D(H27) construction, not the CSS model or guarded collision QCA')

encode=lambda x:x.item() if isinstance(x,np.generic) else str(x)
print(json.dumps({k:v for k,v in out.items() if k!='mobile_RG'},indent=2,default=encode))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=encode)+'\n')
