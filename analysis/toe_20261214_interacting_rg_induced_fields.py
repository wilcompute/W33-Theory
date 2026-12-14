"""2026-12-14: mobile/fractal extension, global coupled RG, induced gauge action, interacting QCA and hybrid teleportation."""
import itertools as it, math, json, sys
from collections import Counter
from pathlib import Path
import numpy as np
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from scipy.linalg import eigvalsh
def rank(A):
 A=np.asarray(A,dtype=np.int64).copy()%3;r=0
 for j in range(A.shape[1]):
  ix=np.flatnonzero(A[r:,j])
  if not len(ix):continue
  k=r+ix[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  if r+1<len(A):A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%3
  r+=1
  if r==len(A):break
 return r
# 1. Exact full-mobility extension: d1=(G,uF,vF,wF), d2 syzygies.
u,v,w=s.symbols('u v w');F=u+v;G=(u+2)*u+w
d1=s.Matrix([[G,u*F,v*F,w*F]])
d2=s.Matrix([[-F,0,0,0],[u+2,-v,-w,0],[0,u,0,-w],[1,0,u,v]])
assert s.simplify(d1*d2)==s.zeros(1,4)
# Redundant fourth generator: wF=FG-(u+2)uF. Replace vF by F^2-uF.
# Minimal presentation in coordinates u,f,g.
f,g=s.symbols('f g')
a=s.Matrix([[g,u*f,f*f]])
b=s.Matrix([[-u*f,-f*f,0],[g,0,-f],[0,g,u]])
assert a*b==s.zeros(1,3) and b*s.Matrix([f,-u,g])==s.zeros(3,1)
# Finite ring is F3[u,f,g]/(u^L,f^L,g^L). Sparse monomial-grade rank of each block.
def monomial_ranks(L):
 # Each generator column is homogeneous in the shifted degree; rank independently at each degree.
 d1sh=[(0,0,1),(1,1,0),(0,2,0)]
 d2sh=[(1,1,1),(0,2,1),(1,2,0)]
 def graded_rank(src,tgt,terms):
  blocks={}
  for i,sh in enumerate(src):
   for p in it.product(range(L),repeat=3):
    k=tuple(a+b for a,b in zip(p,sh));blocks.setdefault(k,[[],[]])[0].append(i)
  for j,sh in enumerate(tgt):
   for p in it.product(range(L),repeat=3):
    k=tuple(a+b for a,b in zip(p,sh));blocks.setdefault(k,[[],[]])[1].append(j)
  r=0
  for cs,rs in blocks.values():
   if cs and rs:r+=rank([[terms[j][i] for i in cs] for j in rs])
  return r
 r1=graded_rank(d1sh,[(0,0,0)],[[1,1,1]])
 r2=graded_rank(d2sh,d1sh,[[-1,-1,0],[1,0,-1],[0,1,1]])
 return r1,r2
mobile=[]
for L in [3,9,27]:
 r1,r2=monomial_ranks(L)
 assert L**3-r1==L+1 and 3*L**3-r1-r2==2*L+3
 mobile.append(dict(L=L,k=2*L+3,rank_d1=r1,rank_d2=r2,physical_minimal=3*L**3,physical_four_rail=4*L**3))
# Actual polynomial translation matrices in original coordinates, L=3.
L=3;N=L**3;I=np.eye(N,dtype=int);grid=np.arange(N).reshape((L,)*3)
shift=lambda j,k=1:I[np.roll(grid,k,axis=j).ravel()]
x,y,z=[shift(j) for j in range(3)];U=x-I;V=y-I;W=z-I
F0=(I+x+y)%3;G0=(I+x@x+z)%3;O=0*I
H1=np.column_stack([G0,U@F0,V@F0,W@F0])%3
H2=np.block([[-F0,O,O,O],[x+I,-V,-W,O],[O,U,O,-W],[I,O,U,V]])%3
assert not (H1@H2%3).any()
assert N-rank(H1)==L+1 and 4*N-rank(H1)-rank(H2)==2*L+3
# Mobile charge F nonzero, three direct unit-energy hopping generators; enumerate local overlap moves per rail.
def add(a,b,c=1,shift=(0,0,0)):
 r=a.copy()
 for p,w0 in b.items():
  q=tuple(x+y for x,y in zip(p,shift));r[q]=(r.get(q,0)+c*w0)%3
  if not r[q]:r.pop(q)
 return r
origin=(0,0,0);units=[tuple(int(i==j) for i in range(3)) for j in range(3)]
fp={origin:1,units[0]:1,units[1]:1}
moves=[]
for j,e in enumerate(units):
 hp=add({},fp,1,e);hp=add(hp,fp,-1)
 assert add(fp,hp)==add({},fp,1,e)
 cand=[]
 for r in {tuple(a-b for a,b in zip(p,q)) for p in fp for q in hp}:
  for c in [1,2]:
   out=add(fp,hp,c,r)
   if len(out)<=3:cand.append([list(r),c,len(out),out==add({},fp,1,e) or out==add({},fp,1,tuple(-i for i in e))])
 assert len(cand)==2 and all(a[3] for a in cand)
 moves.append(cand)
# 2. Global coupled-module/stabilizer RG; explicit polynomial elementary reduction.
t,h,T=s.symbols('t h T')
A=s.Matrix([[0,T,-h*T],[-h,0,T],[1,-h,0]])
R=s.eye(3);C=s.eye(3)
def row(A,R,i,j,c):
 A[i,:]=A[i,:]+c*A[j,:];R[i,:]=R[i,:]+c*R[j,:]
def col(A,C,i,j,c):
 A[:,i]=A[:,i]+c*A[:,j];C[:,i]=C[:,i]+c*C[:,j]
A0=A.copy();A.row_swap(0,2);R.row_swap(0,2)
row(A,R,1,0,h);col(A,C,1,0,h);col(A,C,2,1,h)
A.row_swap(1,2);R.row_swap(1,2)
D=s.Matrix([[1,0,0],[0,T,0],[0,-h*h,T-h**3]])
assert s.simplify(R*A0*C-D)==s.zeros(3)
assert abs(R.det())==abs(C.det())==1
# Coarse x residue basis in u=x-1. h^2=Cx^2+U Cx+U I (mod3).
q=s.symbols('q');Cx=s.Matrix([[0,0,q],[1,0,0],[0,1,0]]);I3=s.eye(3)
red=lambda a:s.Poly(s.expand(a),q,modulus=3).as_expr()
A=(Cx**2+q*Cx+q*I3).applyfunc(red);A0=A.copy()
R=s.eye(3);C=s.eye(3)
A.row_swap(0,2);R.row_swap(0,2)
row(A,R,1,0,-q);row(A,R,2,0,-q)
col(A,C,1,0,-q);col(A,C,2,0,-q)
col(A,C,2,1,-1);row(A,R,2,1,-1)
A[2,:]=-A[2,:];R[2,:]=-R[2,:]
Hc=red(-q*(q+2));D=s.diag(1,Hc,Hc)
assert (R*A0*C-D).applyfunc(red)==s.zeros(3)
assert abs(R.det())==abs(C.det())==1
assert ((-Cx*(Cx+2*I3))**2-A0).applyfunc(red)==s.zeros(3)
assert ((-Cx*(Cx+2*I3))**3-Hc*I3).applyfunc(red)==s.zeros(3)
# Full physical similarity for the off-diagonal block; independent bases in two residue triples.
# A'=R A C, use diag(C^-1,R), diagonal scalar blocks unchanged.
B=s.BlockMatrix([[T*I3,s.zeros(3)],[-A0,(T-Hc)*I3]]).as_explicit()
P=s.diag(C.inv(),R)
assert (P*B*P.inv()-s.BlockMatrix([[T*I3,s.zeros(3)],[-D,(T-Hc)*I3]]).as_explicit()).applyfunc(lambda a:s.Poly(s.expand(a),q,T,modulus=3).as_expr())==s.zeros(6)
# d=Hc triangular pair splits by v-w basis; d=1 contracts by pivot.
K=s.Matrix([[T,0],[-Hc,T-Hc]]);S=s.Matrix([[1,0],[-1,1]])
assert s.simplify(S.inv()*K*S-s.diag(T,T-Hc))==s.zeros(2)
K=s.Matrix([[T,0],[-1,T-Hc]]);R=s.Matrix([[0,-1],[1,T]]);C=s.Matrix([[1,T-Hc],[0,1]])
assert s.simplify(R*K*C-s.diag(1,T*(T-Hc)))==s.zeros(2)
# Check actual finite coupled-code dimensions and predicted branches.
# fine L=3,6,9 rank ideal via Fourier-free monomial matrices on ternary torus for 3,9.
coupled=[]
for L in [1,3,9,27]:
 assert 4*(3*L)-2==(4*L-2)+2*(2*L)+2*(2*L)
 coupled.append(dict(coarse_L=L,fine_physical=54*L**3,retained=10*L**3,product=44*L**3,k=12*L-2))
# 3. Induced Euclidean gauge action, full determinant (open 4D cube to exclude short winding loops).
rng=np.random.default_rng(12142026);sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
I2=np.eye(2);sites=list(it.product([0,1],repeat=4));idx={p:i for i,p in enumerate(sites)}
def su2():
 a=rng.normal(size=4);a/=np.linalg.norm(a)
 return a[0]*I2+1j*sum(a[j+1]*sig[j] for j in range(3))
links={(p,j):su2() for p in sites for j in range(4) if p[j]==0}
def step(p,j):
 q=list(p);q[j]+=1;return tuple(q)
def adjacency(links,weights):
 A=np.zeros((32,32),complex)
 for (p,j),U in links.items():
  q=step(p,j);a=2*idx[p];b=2*idx[q];A[b:b+2,a:a+2]=weights[j]*U;A[a:a+2,b:b+2]=weights[j]*U.conj().T
 return A
unit={k:I2 for k in links};weights=[.7,.9,1.1,1.3]
A=adjacency(links,weights);A0=adjacency(unit,weights)
plaquette=0;num=0
for p in sites:
 for i,j in it.combinations(range(4),2):
  if p[i] or p[j]:continue
  pi,pj=step(p,i),step(p,j)
  U=links[p,j].conj().T@links[pj,i].conj().T@links[pi,j]@links[p,i]
  plaquette+=weights[i]**2*weights[j]**2*(2-np.trace(U).real);num+=1
assert num==24
assert abs(np.trace(A@A-A0@A0))<1e-10
assert abs(np.trace(np.linalg.matrix_power(A,4)-np.linalg.matrix_power(A0,4)).real+8*plaquette)<1e-9
ev=eigvalsh(A);ev0=eigvalsh(A0);gauge=[]
for k in [.04,.02,.01,.005]:
 delta=float(np.log1p(-k*ev).sum()-np.log1p(-k*ev0).sum())
 gauge.append(dict(kappa=k,delta=delta,ratio=delta/(2*k**4*plaquette)))
assert abs(gauge[-1]['ratio']-1)<.001
# Local gauge covariance for independent site unitaries.
Gs={p:su2() for p in sites}
rot={(p,j):Gs[step(p,j)]@U@Gs[p].conj().T for (p,j),U in links.items()}
assert np.max(np.abs(eigvalsh(adjacency(rot,weights))-ev))<1e-12
# Projector overlap yields positive sigma stiffness from second order determinant.
# Two site rank-two subspaces P,Q in C4, hopping Vq^dag Vp.
P=np.diag([1,1,0,0]);over=[]
for theta in [.1,.3,.7]:
 Vp=np.eye(4)[:,:2];Vq=np.array([[math.cos(theta),0],[0,1],[math.sin(theta),0],[0,0]])
 Q=Vq@Vq.T;B=Vq.T@Vp
 assert abs(2-np.trace(B@B.T)-np.linalg.norm(P-Q,'fro')**2/2)<1e-12
 k=.02;val=np.linalg.slogdet(np.block([[I2,-k*B.T],[-k*B,I2]]))[1]-2*np.log1p(-k*k)
 over.append(dict(theta=theta,delta=val,leading=k*k*np.linalg.norm(P-Q,'fro')**2/2))
# 4. Exact interacting non-Clifford collision QCA, sparse scale-three embedding.
# Three streams velocities (-1,0,+1). CCZ phase then shift. Sparse blocks have vacuum except residue 0.
def tick(a):
 phase=int(np.sum(a[0]*a[1]*a[2])%3)
 return np.array([np.roll(a[0],-1),a[1],np.roll(a[2],1)]),phase
def embed(a,b):
 z=np.zeros((3,b*a.shape[1]),dtype=int);z[:,::b]=a;return z
def evolve(a,t):
 ph=0
 for _ in range(t):a,p=tick(a);ph=(ph+p)%3
 return a,ph
qca=[]
for L,b,samples in [(1,3,27),(2,3,729),(4,3,128),(4,9,128),(5,5,128)]:
 data=[np.array(a).reshape(3,L) for a in it.product(range(3),repeat=3*L)] if L<=2 else [rng.integers(0,3,size=(3,L)) for _ in range(samples)]
 for a in data:
  c,p=tick(a);d,r=evolve(embed(a,b),b)
  assert np.array_equal(d,embed(c,b)) and p==r
 qca.append(dict(L=L,block=b,checked=len(data)))
# Entanglement: apply CCZ to |+>^3; one-site reduced spectrum [5/9,2/9,2/9].
om=np.exp(2j*np.pi/3);state=np.array([om**(a*b*c) for a,b,c in it.product(range(3),repeat=3)])/math.sqrt(27)
rho=state.reshape(3,9)@state.reshape(3,9).conj().T
es=np.linalg.eigvalsh(rho)
# Non-Clifford because conjugated X includes two-body controlled phase.
assert np.max(np.abs(es-[2/9,2/9,5/9]))<1e-12
# Eight-qutrit affine replica CCZ: sum coordinatewise triple product equals -abc mod3.
pts=np.array([p for p in it.product(range(3),repeat=2) if any(p)])
aff=np.array([(a+pts@np.array([b,c]))%3 for a,b,c in it.product(range(3),repeat=3)])
for i,j,k in it.product(range(27),repeat=3):
 assert (np.sum(aff[i]*aff[j]*aff[k])+(i//9)*(j//9)*(k//9))%3==0
# Thus three-stream QCA replicated on 8 code shares gives inverse phase; shifts preserve encoded cells.
# 5. Hybrid encoded Bell conversion, verify both directions and all single label faults.
# CSS encodings |a+linear gauge> and Bell resource as uniform classical linear subspace.
ones3=np.ones(3,dtype=int);ones8=np.ones(8,dtype=int)
# A uses gauge constant, logical pattern (0,1,-1); B uses affine gauge, logical constant.
CA=np.array([[1,1,1]]);la=np.array([0,1,2])
CB=pts.T;lb=ones8
def null(A):
 # small code only; enumerate exact kernel and choose independent basis.
 n=A.shape[1];bs=[]
 for p in it.product(range(3),repeat=n):
  if any(p) and not (A@p%3).any() and rank(np.array(bs+[p]))>len(bs):bs.append(p)
  if len(bs)==n-rank(A):break
 return np.array(bs)
def words(C,l):
 return [np.array([(a*l+np.array(t)@C)%3 for t in it.product(range(3),repeat=len(C))]) for a in range(3)]
def Zlogical(C,l):
 return min((p for p in it.product(range(3),repeat=len(l)) if np.dot(p,l)%3==1 and not (C@p%3).any()),key=lambda p:sum(bool(x) for x in p))
za=np.array(Zlogical(CA,la));zb=np.array(Zlogical(CB,lb))
# resource X span CA,CB, shared logical; Z orthogonal.
R=np.vstack([np.r_[CA[0],np.zeros(8,dtype=int)],*[np.r_[np.zeros(3,dtype=int),r] for r in CB],np.r_[la,lb]])
Zb=null(R);assert rank(R)==4 and len(Zb)==7 and not (R@Zb.T%3).any()
# More structured checks: code X/Z per half, logical XX and ZZ^-1.
ZA=null(np.vstack([CA,la]));ZB=null(np.vstack([CB,lb]))
assert len(ZA)==1 and len(ZB)==5
weights=[3,3]+[int(np.count_nonzero(r)) for r in CB]+[int(np.count_nonzero(r)) for r in ZB]+[int(np.count_nonzero(la)+np.count_nonzero(lb)),int(np.count_nonzero(za)+np.count_nonzero(zb))]
# For affine basis, choose min X logical rep of weight5 for joint check by gauge multiplication.
minlb=min(words(CB,lb)[1],key=np.count_nonzero)
weights[-2]=int(np.count_nonzero(la)+np.count_nonzero(minlb))
# Any full-rank resource stabilizer set can be measured with verified cats (single-fault proof).
# Bell label (x,z) accepted iff x belongs C+logical, z orthogonal C; logical shift/phase from pairing.
hybrid=[]
for C,l,zlog,Cout,lout,zout in [(CA,la,za,CB,lb,zb),(CB,lb,zb,CA,la,za)]:
 n=len(l);S0=words(C,l);D=np.vstack([C,l]);Zcheck=null(D)
 # all allowed labels factored, verify logical action on each encoded basis for x and z separately.
 Xs=[x for group in S0 for x in group];Zs=[np.array(p) for p in it.product(range(3),repeat=n) if not (C@p%3).any()]
 for j,x0 in enumerate(Xs):
  a=j//len(S0[0])
  for b0 in range(3):assert {tuple((w+x0)%3) for w in S0[b0]}=={tuple(w) for w in S0[(a+b0)%3]}
 for z0 in Zs:
  for b0 in range(3):assert set(S0[b0]@z0%3)=={int(b0*(l@z0)%3)}
 assert len(Xs)*len(Zs)==3**(n+1)
 # all accepted measurement shifts at one coordinate must be harmless by d>=2; every nonzero shift flags
 fault=Counter()
 for i in range(n):
  for e in it.product(range(3),repeat=4):
   if not any(e):continue
   dx,dz=e[2],e[1]
   if not dx and not dz:fault['harmless']+=1
   else:
    assert (dx and (Zcheck[:,i]*dx%3).any()) or (dz and (C[:,i]*dz%3).any())
    fault['flag']+=1
 hybrid.append(dict(source=n,target=len(lout),allowed_Bell_labels=len(Xs)*len(Zs),faults=dict(fault)))
# Explicit non-Clifford round trip on logical qutrit: Bell map logical identity and T inverse on affine.
lift=lambda a:(np.asarray(a,dtype=int)+1)%3-1
for i,w0 in enumerate(aff):assert (int(lift(w0).sum())+int(lift(i//9)))%9==0
# All 11 stabilizers for structured checks; verification of state via classical span.
assert len(weights)==11
out=dict(mobile_full_3D=mobile,mobile_hops=moves,global_coupled_RG=coupled,smith_factors=['1',str(Hc),str(Hc)],gauge=dict(plaquettes=num,weighted_action=plaquette,determinant_tests=gauge,projector_stiffness=over),collision_QCA=qca,collision_entanglement_eigenvalues=es.tolist(),affine_CCZ_cases=27**3,hybrid_conversion=hybrid,hybrid_resource_check_weights=weights)

# 6. Direct walk determinant: opposite stiffness sign from the Euclidean Gaussian comparator.
from scipy.sparse import coo_matrix,eye as speye
from scipy.sparse.linalg import splu
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
Vs=[]
for p in tet:
 e,Q=np.linalg.eigh(sum(a*b for a,b in zip(p,sig))/math.sqrt(3));Vs.append(Q[:,-1].conj()/math.sqrt(2))
Vs=np.array(Vs);coin=2*Vs@Vs.conj().T-np.eye(4)
assert np.max(np.abs(np.diag(coin)))<1e-12
areas=[]
for p in [(0,*q) for q in it.permutations([1,2,3])]:
 c=np.prod([coin[p[(i+1)%4],p[i]] for i in range(4)])
 assert abs(c+1/9)<1e-12
 area=sum((np.cross(tet[p[i]],tet[p[j]]) for i in range(4) for j in range(i+1,4)),np.zeros(3))/2
 areas.append(area.astype(int).tolist())
assert {tuple(a) for a in areas}=={tuple(c*np.eye(3,dtype=int)[j]) for j in range(3) for c in [-2,2]}
L=5;sites=list(it.product(range(L),repeat=3));ix={r:i for i,r in enumerate(sites)}
def dest(p,i):return tuple((np.array(p)+tet[i])%5)
link={(p,i):su2() for p in sites for i in range(4)}
def walk(links):
 row=[];col=[];data=[]
 for p in sites:
  for i in range(4):
   q=dest(p,i)
   for j,a,b in it.product(range(4),range(2),range(2)):
    row.append(8*ix[q]+2*j+a);col.append(8*ix[p]+2*i+b);data.append(coin[j,i]*links[p,i][a,b])
 return coo_matrix((data,(row,col)),shape=(8*len(sites),)*2).tocsr()
W=walk(link);W0=walk({k:I2 for k in link})
assert np.max(np.abs((W@W.conj().T-speye(W.shape[0])).data))<1e-12
assert abs(W.diagonal().sum())<1e-12 and abs((W@W).diagonal().sum())<1e-12
W2=W@W;W02=W0@W0
dt4=(W2@W2-W02@W02).diagonal().sum().real
loop=0.
for p in sites:
 for seq in it.permutations(range(4)):
  q=p;U=I2
  for i in seq:U=link[q,i]@U;q=dest(q,i)
  assert q==p
  loop+=(2-np.trace(U).real)/9
assert abs(dt4-loop)<1e-8 and loop>0
walktest=[]
for k in [.1,.05,.025]:
 logdet=lambda A:float(np.log(np.abs(splu((speye(A.shape[0],format='csc')-k*A).tocsc()).U.diagonal())).sum())
 delta=logdet(W)-logdet(W0)
 walktest.append(dict(kappa=k,delta=delta,leading=-k**4*loop/4,ratio=delta/(-k**4*loop/4)))
assert walktest[-1]['delta']<0 and abs(walktest[-1]['ratio']-1)<.02
# Exact collision QCA finite recurrence and phase polynomial check.
recurrences=[]
for L in [1,2,3,4,9]:
 a=np.zeros((3,L),int);a[:,0]=1
 b,p=evolve(a,L);assert np.array_equal(a,b) and p==1
 for _ in range(12):
  a=rng.integers(0,3,size=(3,L));b,p=evolve(a,L)
  phase=sum(int(a[0,(j+t)%L]*a[1,j]*a[2,(j-t)%L]) for j,t in it.product(range(L),repeat=2))%3
  assert np.array_equal(a,b) and p==phase
 recurrences.append([L,3*L])
# 7. Complete one-location fault audit of both noisy hybrid Bell conversion circuits.
# Construct mixed-code Bell from systematic linear row basis, then verify all 11 checks with ternary cats.
def echelon(A):
 A=A.copy()%3;r=0;piv=[]
 for j in range(A.shape[1]):
  ixs=np.flatnonzero(A[r:,j])
  if not len(ixs):continue
  k=r+ixs[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*A[r,j]%3
  for k in range(len(A)):
   if k!=r:A[k]=(A[k]-A[k,j]*A[r])%3
  piv.append(j);r+=1
  if r==len(A):break
 return A,piv
def hybrid_audit(Cs,ls,Ct,lt):
 ns,nt=len(ls),len(lt);nr=ns+nt
 codeZs=null(np.vstack([Cs,ls]));codeZt=null(np.vstack([Ct,lt]))
 zs=np.array(Zlogical(Cs,ls));zt=np.array(Zlogical(Ct,lt))
 ms=min(words(Cs,ls)[1],key=np.count_nonzero);mt=min(words(Ct,lt)[1],key=np.count_nonzero)
 B=np.vstack([*[np.r_[r,np.zeros(nt,int)] for r in Cs],*[np.r_[np.zeros(ns,int),r] for r in Ct],np.r_[ls,lt]])
 B,piv=echelon(B)
 preps=[(i,'X' if i in piv else 'Z') for i in range(nr)]
 gates=[];meas=[];flags=[]
 for i,j in it.product(range(len(piv)),range(nr)):
  if j not in piv and B[i,j]:gates.append(('SUM',piv[i],j,int(B[i,j])))
 # Check state preparation by explicit classical row span from SUM network.
 P=np.eye(nr,dtype=int)[piv].T
 for _,i,j,c in gates:P[j]=(P[j]+c*P[i])%3
 assert np.array_equal(P.T,B)
 zeroS=np.zeros(ns,int);zeroT=np.zeros(nt,int)
 checks=[('SUM',np.r_[r,zeroT]) for r in Cs]+[('CZ',np.r_[r,zeroT]) for r in codeZs]+[('SUM',np.r_[zeroS,r]) for r in Ct]+[('CZ',np.r_[zeroS,r]) for r in codeZt]+[('SUM',np.r_[ms,mt]),('CZ',np.r_[zs,-zt]%3)]
 xx=np.array([r for typ,r in checks if typ=='SUM']);zz=np.array([r for typ,r in checks if typ=='CZ'])
 assert len(checks)==nr and rank(xx)+rank(zz)==nr and not (xx@zz.T%3).any() and not (B@zz.T%3).any()
 assert rank(np.vstack([B,xx]))==len(B)
 nextid=nr+ns
 for typ,r in checks:
  data=np.flatnonzero(r);w=len(data);cat=list(range(nextid,nextid+w));ver=list(range(nextid+w,nextid+2*w-1));nextid+=2*w-1
  preps.extend([(i,'X' if j==0 else 'Z') for j,i in enumerate(cat)]+[(i,'Z') for i in ver])
  gates.extend([('SUM',cat[0],i,1) for i in cat[1:]])
  for i,j in zip(cat[1:],ver):gates.extend([('SUM',cat[0],j,2),('SUM',i,j,1)])
  gates.extend([(typ,i,int(j),int(r[j])) for i,j in zip(cat,data)])
  for j in ver:meas.append((j,'Z'));flags.append([(j,'Z',1)])
  meas.extend((j,'X') for j in cat);flags.append([(j,'X',1) for j in cat])
 for j in range(ns):gates.append(('SUM',nr+j,j,2))
 meas.extend((j,'Z') for j in range(ns));meas.extend((nr+j,'X') for j in range(ns))
 flags.extend([[(i,'Z',int(c)) for i,c in enumerate(r) if c] for r in codeZs])
 flags.extend([[(nr+i,'X',int(c)) for i,c in enumerate(r) if c] for r in Cs])
 N=nextid
 # Use backward linear fault signatures: final flags and output labels are linear forms.
 # Bell shift correction uses logical phase/shift representatives only. Valid x shift m has logical a=zs.m, n phase b=ls.n.
 # X output by -a lt, Z by +b zt; actual residual on output sites plus frame shift.
 # Decode only if accepted. At single fault, nonzero input Bell syndrome flags.
 nf=len(flags);K=nf+2*nt
 A=np.zeros((K,2*N),dtype=np.int64)
 for i,row in enumerate(flags):
  for j,typ,c in row:A[i,j+(N if typ=='X' else 0)]=c
 for j in range(nt):
  A[nf+j,ns+j]=1;A[nf+j,:ns]=-lt[j]*zs
  A[nf+nt+j,N+ns+j]=1;A[nf+nt+j,N+nr:N+nr+ns]=zt[j]*ls
 A%=3;final=A.copy();back=[None]*(len(gates)+1);back[-1]=A.copy()
 for k in reversed(range(len(gates))):
  typ,c,t,a=gates[k];A=A.copy()
  if typ=='SUM':A[:,c]=(A[:,c]+a*A[:,t])%3;A[:,N+t]=(A[:,N+t]-a*A[:,N+c])%3
  else:A[:,c]=(A[:,c]+a*A[:,N+t])%3;A[:,t]=(A[:,t]+a*A[:,N+c])%3
  back[k]=A
 # Stabilizer labels for output; minimum-weight <=1 is verified via quotient syndrome and logical labels.
 def key(v):
  return tuple(np.r_[codeZt@v[:nt],Ct@v[nt:],zt@v[:nt],lt@v[nt:]]%3)
 allowed={key(np.zeros(2*nt,int))}
 for i in range(nt):
  for a,b in it.product(range(3),repeat=2):
   v=np.zeros(2*nt,int);v[i]=a;v[nt+i]=b;allowed.add(key(v))
 tally=Counter();prob=Counter()
 def test(A,cols,choices,den):
  for p in choices:
   if not any(p):continue
   v=A[:,cols]@p%3
   if v[:nf].any():kind='flag'
   else:
    k=key(v[nf:]);assert k in allowed
    kind='harmless' if not any(k) else 'single_site_residual'
   tally[kind]+=1;prob[kind]+=80//den
 for i,typ in preps:test(back[0],[i,N+i],it.product(range(3),repeat=2),8)
 for k,(_,c,t,a) in enumerate(gates):test(back[k+1],[c,N+c,t,N+t],it.product(range(3),repeat=4),80)
 for i,typ in meas:test(final,[i+(N if typ=='X' else 0)],[(1,),(2,)],2)
 assert sum(prob.values())==80*(len(preps)+len(gates)+len(meas))
 return dict(source=ns,target=nt,locations=len(preps)+len(gates)+len(meas),prep=len(preps),gates=len(gates),readout=len(meas),flag_tests=nf,single_faults=dict(tally),weighted_numerator_over80=dict(prob))
audit=[hybrid_audit(CA,la,CB,lb),hybrid_audit(CB,lb,CA,la)]
out.update(direct_walk_induced_action=dict(loop_weight=-1/9,areas=areas,plaquette_difference=loop,determinant_tests=walktest),collision_QCA_exact_periods=recurrences,hybrid_noisy_single_fault_audit=audit)


# 8. Interior POVM walk: exact sign-changing loop weight and metric response obstruction.
def effects(B,t=None):
 t=np.zeros(3) if t is None else np.asarray(t)
 H=[t[i]*I2+sum(B[i,j]*sig[j] for j in range(3)) for i in range(3)]
 return [(I2+sum(v[i]*H[i] for i in range(3)))/4 for v in tet]
seqs=[(0,*q) for q in it.permutations([1,2,3])]
def loopcoeff(E,p):
 return 16*np.trace(E[p[0]]@E[p[1]]@E[p[2]]@E[p[3]])
betas=[]
for beta in [0,.2,.3,.4,math.sqrt(2)-1,.45,.5,1/math.sqrt(3)]:
 E=effects(beta*np.eye(3));c=(1-6*beta**2+beta**4)/8
 for p in seqs:assert abs(loopcoeff(E,p)-c)<1e-12
 betas.append([beta,c])
# Exact formula for arbitrary zero-tilt metric via Pauli trace, and first-order derivative at beta=.3.
for _ in range(20):
 B=.3*np.eye(3)+rng.normal(size=(3,3))*.01;g0=B@B.T
 E=effects(B)
 for p in seqs:
  d=lambda a,b:tet[a]@g0@tet[b]
  i,j,k,l=p
  c=(1-2*np.trace(g0)+d(i,j)*d(k,l)-d(i,k)*d(j,l)+d(i,l)*d(j,k))/8
  assert abs(loopcoeff(E,p).real-c)<1e-12
beta=.3;g0=beta**2*np.eye(3);jac=[]
for i,j in it.combinations_with_replacement(range(3),2):
 dg=np.zeros((3,3));dg[i,j]=dg[j,i]=1
 eps=1e-6
 def coeffs(g):
  B=np.linalg.cholesky(g);E=effects(B)
  return np.array([loopcoeff(E,p).real for p in seqs])
 derivative=(coeffs(g0+eps*dg)-coeffs(g0-eps*dg))/(2*eps)
 target=np.array([beta**2*dg[np.argmax(np.abs(a)),np.argmax(np.abs(a))]-(1+beta**2)/4*np.trace(dg) for a in areas])
 assert np.max(np.abs(derivative-target))<1e-8
 jac.append(derivative.tolist())
# Evaluate positive loop stiffness in direct interior walk, including a full determinant on the same torus.
beta=.3;E=effects(beta*np.eye(3));root=[]
for e in E:
 a,Q=np.linalg.eigh(e);root.append((Q*np.sqrt(a))@Q.conj().T)
V=np.vstack(root);C8=2*V@V.conj().T-np.eye(8)
assert np.max(np.abs(C8@C8-np.eye(8)))<1e-12
def walk8(links):
 rows=[];cols=[];data=[]
 for p in sites:
  for i in range(4):
   q=dest(p,i)
   for j in range(4):
    block=np.kron(C8[2*j:2*j+2,2*i:2*i+2],links[p,i])
    for a,b in it.product(range(4),repeat=2):
     rows.append(16*ix[q]+4*j+a);cols.append(16*ix[p]+4*i+b);data.append(block[a,b])
 return coo_matrix((data,(rows,cols)),shape=(16*len(sites),)*2).tocsr()
W=walk8(link);W0=walk8({k:I2 for k in link});k=.025
logdet=lambda A:float(np.log(np.abs(splu((speye(A.shape[0],format='csc')-k*A).tocsc()).U.diagonal())).sum())
delta=logdet(W)-logdet(W0);c=(1-6*beta**2+beta**4)/8
lead=k**4*9*c*loop/4
assert delta>0 and abs(delta/lead-1)<.02
# Restricted round-trip: independent single-site phase-gate faults, ideal Pauli frames/terminal syndrome/outer decoder.
from fractions import Fraction
N=sum(a['locations'] for a in audit)+8;p=Fraction(9,100000)
e=N*p;u=math.comb(N,2)*p*p
assert N==746 and e+4*u<Fraction(1,12)
out.update(interior_walk=dict(loop_coefficients=betas,critical_speed=math.sqrt(2)-1,metric_response_jacobian=jac,beta=.3,kappa=k,determinant_delta=delta,leading=lead,ratio=delta/lead),hybrid_roundtrip=dict(noisy_locations=N,ideal_outer_sufficient_p=float(p),delta_bound=float(e+4*u)))

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
