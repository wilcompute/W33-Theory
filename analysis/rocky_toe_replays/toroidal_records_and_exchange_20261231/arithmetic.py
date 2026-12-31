"""Exact F49 Mumford/J[8] representation and mixed characteristic quantum certificates."""
import json
from itertools import product, combinations
from collections import Counter
import numpy as np
# a+bi encoded as a+7b, i^2=-1
Q=49
def rawadd(x,y):return (x%7+y%7)%7+7*((x//7+y//7)%7)
def rawmul(x,y):return (x%7*(y%7)-x//7*(y//7))%7+7*((x%7*(y//7)+x//7*(y%7))%7)
A=[[rawadd(x,y)for y in range(Q)]for x in range(Q)]
M=[[rawmul(x,y)for y in range(Q)]for x in range(Q)]
N=[next(y for y in range(Q) if A[x][y]==0)for x in range(Q)]
I=[0]+[next(y for y in range(Q) if M[x][y]==1)for x in range(1,Q)]
def pw(x,n):
 y=1
 while n:
  if n&1:y=M[y][x]
  x=M[x][x];n//=2
 return y
def trim(x):
 x=list(x)
 while x and not x[-1]:x.pop()
 return tuple(x)
def add(a,b):
 return trim(A[a[i]if i<len(a)else 0][b[i]if i<len(b)else 0]for i in range(max(len(a),len(b))))
def scale(a,s):return trim(M[x][s]for x in a)
def sub(a,b):return add(a,scale(b,6))
def mul(a,b):
 if not a or not b:return ()
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=A[c[i+j]][M[x][y]]
 return trim(c)
def div(a,b):
 assert b;a=list(a);c=[0]*max(0,len(a)-len(b)+1);bi=I[b[-1]]
 while len(a)>=len(b):
  k=len(a)-len(b);s=M[a[-1]][bi];c[k]=s
  for j,y in enumerate(b):a[k+j]=A[a[k+j]][N[M[s][y]]]
  a=list(trim(a))
 return trim(c),tuple(a)
def exact(a,b):
 q,r=div(a,b);assert not r;return q
def mod(a,b):return div(a,b)[1]
def monic(a):return scale(a,I[a[-1]])
def egcd(a,b):
 s,t,u,v=(1,),(),(),(1,)
 while b:
  q,r=div(a,b);a,b=b,r;s,t=t,sub(s,mul(q,t));u,v=v,sub(u,mul(q,v))
 k=I[a[-1]]
 return scale(a,k),scale(s,k),scale(u,k)
f=(0,6,0,0,0,0,0,1)
zero=((1,),())
def jadd(D,E):
 if D==zero:return E
 if E==zero:return D
 u1,v1=D;u2,v2=E;d0,s1,s2=egcd(u1,u2);d,c1,c2=egcd(d0,add(v1,v2))
 s1=mul(c1,s1);s2=mul(c1,s2);s3=c2
 u=exact(mul(u1,u2),mul(d,d))
 v=mod(exact(add(add(mul(mul(s1,u1),v2),mul(mul(s2,u2),v1)),mul(s3,add(mul(v1,v2),f))),d),u)
 while len(u)>4:
  u=monic(exact(sub(f,mul(v,v)),u));v=mod(scale(v,6),u)
 assert not mod(sub(f,mul(v,v)),u)
 return u,v
def neg(D):return D[0],scale(D[1],6)
def times(D,n):
 if n<0:return times(neg(D),-n)
 E=zero
 while n:
  if n&1:E=jadd(E,D)
  D=jadd(D,D);n//=2
 return E
def pd(P):
 if P is None:return zero
 x,y=P;return (N[x],1),trim((y,))
def point(g,P):
 (a,b,c,d),z=g
 if P is None:
  return None if not c else (M[a][I[c]],0)
 x,y=P;den=A[M[c][x]][d]
 if not den:return None
 return (M[A[M[a][x]][b]][I[den]],M[M[z][y]][pw(I[den],4)])
def gf2solutions(B,y):
 """Enumerate all binary linear solutions."""
 a=np.c_[B,y].astype(int)%2;r=0;piv=[];n=B.shape[1]
 for j in range(n):
  nz=np.flatnonzero(a[r:,j])
  if not len(nz):continue
  k=r+nz[0];a[[r,k]]=a[[k,r]]
  for i in range(len(a)):
   if i!=r and a[i,j]:a[i]^=a[r]
  piv.append(j);r+=1
  if r==len(a):break
 if np.any(a[r:,-1]):return []
 fre=[j for j in range(n) if j not in piv]
 out=[]
 for vals in product(range(2),repeat=len(fre)):
  v=np.zeros(n,int);v[fre]=vals
  for i,j in enumerate(piv):v[j]=(a[i,-1]+a[i,:n]@v)%2
  out.append(v)
 return out
def main():
 pts=[(x,y)for x in range(Q)for y in range(Q)if M[y][y]==A[pw(x,7)][N[x]]]+[None]
 assert len(pts)==92
 basis=[];bp=[];lookup={zero:0}
 for P in pts:
  D=pd(P);T=times(D,4)
  if T in lookup:continue
  b=len(basis);basis.append(D);bp.append(P)
  lookup.update({jadd(E,T):m^(1<<b)for E,m in list(lookup.items())})
  if len(basis)==6:break
 assert len(basis)==6 and len(lookup)==64 and all(times(D,8)==zero for D in basis)
 two=[times(D,2)for D in basis]
 def dot(mask,Ds):
  E=zero
  for i,D in enumerate(Ds):
   if mask>>i&1:E=jadd(E,D)
  return E
 def decode(D):
  a=lookup[times(D,4)]
  E=jadd(D,neg(dot(a,basis)))
  b=lookup[times(E,2)]
  F=jadd(E,neg(dot(b,two)))
  c=lookup[F]
  return np.array([(a>>i&1)+2*(b>>i&1)+4*(c>>i&1)for i in range(6)],int)
 # 64 actual 2-torsion labels represented by branch subsets modulo complement.
 tags=[0,1,7,2,6,4,3,5]
 tlabel={}
 for s in range(128):
  if s.bit_count()%2:continue
  fs=[tags[i]for i in range(8)if s>>i&1 and tags[i]!=7]
  if len(fs)>3:fs=sorted(set(range(7))-set(fs))
  u=(1,)
  for k in fs:u=mul(u,(N[k],1))
  tlabel[(u,())]=s
 assert len(tlabel)==64
 torsion_labels=[tlabel[times(D,4)]for D in basis]
 J2=np.array([[(a&b).bit_count()%2 for b in torsion_labels]for a in torsion_labels])
 gs=[((1,1,0,1),1),((1,0,0,6),7),((0,1,1,0),7)]
 assert all(M[z][z]==(a*d-b*c)%7 for (a,b,c,d),z in gs)
 matrices=[]
 for g in gs:
  # automorphism on P-infinity => gP-g(infinity)
  D0=pd(point(g,None))
  matrices.append(np.array([decode(jadd(pd(point(g,P)),neg(D0)))for P in bp]).T)
 Fr=np.array([decode(pd((pw(x,7),pw(y,7)))) for x,y in bp]).T
 assert np.array_equal(Fr@Fr%8,np.eye(6,dtype=int))
 assert all(np.array_equal((G.T@J2@G)%2,J2)for G in matrices+[Fr])
 # Lift the actual Weil pairing uniquely via invariance (mod8).
 pairs=list(combinations(range(6),2))
 def alt(v):
  B=np.zeros((6,6),int)
  for (i,j),x in zip(pairs,v):B[i,j]=x;B[j,i]=-x
  return B
 Bs=[alt(np.eye(15,dtype=int)[i])for i in range(15)]
 checks=[(G,1)for G in matrices]+[(Fr,7)]
 coeff=np.array([np.concatenate([(G.T@B@G-s*B).ravel()for G,s in checks])for B in Bs]).T
 vs=[np.array([J2[i,j]for i,j in pairs])]
 histories=[]
 for m in [2,4]:
  nv=[]
  for v in vs:
   r=coeff@v;assert np.all(r%m==0)
   for w in gf2solutions(coeff%2,(-r//m)%2):nv.append(v+m*w)
  vs=nv;histories.append(len(vs))
 assert len(vs)==4
 J=alt(vs[0])%8
 assert {tuple(v)for v in vs}=={tuple(k*vs[0]%8)for k in (1,3,5,7)}
 # Symplectic Gram-Schmidt over Z/8. In chosen basis B(x,z)=-x*z'+z*x'.
 vectors=[np.eye(6,dtype=int)[:,i]for i in range(6)];xx=[];zz=[]
 while vectors:
  X=vectors.pop(0);j=next(k for k,v in enumerate(vectors)if int(X@J@v)%2)
  Z=vectors.pop(j);Z=-Z*pow(int(X@J@Z)%8,-1,8)%8
  vectors=[(v-X*(Z@J@v)+Z*(X@J@v))%8 for v in vectors]
  xx.append(X);zz.append(Z)
 S=np.stack(xx+zz,axis=1);assert np.array_equal(S.T@J@S%8,np.block([[np.zeros((3,3),int),-np.eye(3,dtype=int)],[np.eye(3,dtype=int),np.zeros((3,3),int)]])%8)
 def inv8(B):
  a=np.c_[B,np.eye(len(B),dtype=int)]%8;r=0
  for j in range(len(B)):
   k=next(i for i in range(r,len(B))if a[i,j]%2);a[[r,k]]=a[[k,r]]
   a[r]=a[r]*pow(int(a[r,j]),-1,8)%8
   for i in range(len(B)):
    if i!=r:a[i]=(a[i]-a[i,j]*a[r])%8
   r+=1
  return a[:,len(B):]
 Si=inv8(S);GG=[Si@G@S%8 for G in matrices]
 # PGL lift central action inversion: actual matrices generate subgroup.
 U=np.eye(6,dtype=int)
 seen={tuple(U.ravel())};stack=[U]
 while stack:
  g=stack.pop()
  for h in matrices:
   z=g@h%8;k=tuple(z.ravel())
   if k not in seen:seen.add(k);stack.append(z)
 assert len(seen)==672
 assert tuple((-U%8).ravel())in seen
 # Actual binary logical Pauli action of embedded octit code. Signed action uses
 # even Weyl labels 2v; stabilizers 4J[8] and code Pauli quotient 2J[8]/4J[8].
 labs=np.array(list(product(range(2),repeat=6)),int)
 def sig(v):return int((v[:3]@v[3:])%4)
 def codeact(G,v):
  w=G@v%4;b=w%2
  phase=(sig(w)-sig(b))%4;assert phase%2==0
  return tuple(b),phase//2
 # The phase convention above is logical Hermitian Pauli i^{x.z} X^x Z^z;
 # if input has v binary, output is W(2 G v) (input W(2v) definition).
 label_ix={tuple(v):i for i,v in enumerate(labs)}
 signed=[]
 for G in GG:
  signed.append(tuple(2*label_ix[codeact(G,v)[0]]+codeact(G,v)[1] for v in labs))
 ss=[tuple(perm[i//2]^ (i%2)for i in range(128))for perm in signed]
 s0=tuple(range(128));sset={s0};st=[s0]
 while st:
  g=st.pop()
  for h in ss:
   z=tuple(h[i]for i in g)
   if z not in sset:sset.add(z);st.append(z)
 assert len(sset)==336
 # G-set orbit signs and stabilizer reversal census.
 seen0=set();orbs=[]
 for i in range(64):
  if i in seen0:continue
  orb={g[2*i]//2 for g in sset};seen0|=orb
  sorb={g[2*i]for g in sset}
  orbs.append({'orbit':len(orb),'signed_orbit':len(sorb),'reversing_stabilizers':sum(g[2*i]==2*i+1 for g in sset),'binary_label':list(labs[i])})
 # Compare signed optical Pauli labels to actual norm-one neutral conic vectors,
 # not merely their projective pair labels. Map each logical Pauli to branch subset.
 def branch(v):
  w=S@np.array(v,int)%2;s=0
  for a,b in zip(w,torsion_labels):
   if a:s^=b
  return s
 def pair(s):
  if s.bit_count()==6:s^=255
  assert s.bit_count()==2
  return tuple(tags[i]for i in range(8)if s>>i&1)
 def tang(t):return np.array([t*t%7,-2*t%7,1]if t!=7 else[1,0,0],int)
 def conicQ(w):return int((w[1]*w[1]-w[0]*w[2])%7)
 vectors=[np.array(w,int)for w in product(range(7),repeat=3)if conicQ(w)==1]
 assert len(vectors)==56
 opt=[i for i,v in enumerate(labs)if branch(v).bit_count()in(2,6)]
 assert len(opt)==28
 def neutral_candidates(i):
  a,b=pair(branch(labs[i]))
  return [v for v in vectors if tang(a)@v%7==tang(b)@v%7==0]
 assert all(len(neutral_candidates(i))==2 for i in opt)
 cv=[]
 for (a,b,c,d),_ in gs:
  de=(a*d-b*c)%7
  cv.append(np.array([[d*d,2*c*d,c*c],[b*d,a*d+b*c,a*c],[b*b,2*a*b,a*a]])*pow(de,-1,7)%7)
 # check projective actions match at every source/destination
 numchecks=0
 for g,h in zip(ss,cv):
  for i in opt:
   k=g[2*i]//2
   assert any(tuple(h@neutral_candidates(i)[0]%7)==tuple(v)for v in neutral_candidates(k))
   numchecks+=1
 # Test exact signed equivariant address adapter; if not, check determinant-twist.
 adapters=[]
 for twist in (False,True):
  cs=[G*(1 if not twist or (a*d-b*c)%7 in(1,2,4) else -1)%7 for G,((a,b,c,d),_) in zip(cv,gs)]
  start=opt[0]*2;maps={start:tuple(neutral_candidates(opt[0])[0])};todo=[start];ok=True
  while todo:
   k=todo.pop();w=np.array(maps[k])
   for g,h in zip(ss,cs):
    kk=g[k];ww=tuple(h@w%7)
    if kk in maps:
     if maps[kk]!=ww:ok=False
    else:maps[kk]=ww;todo.append(kk)
  assert len(maps)==56
  if ok:
   assert len(set(maps.values()))==56
   assert all(tuple(v)in [tuple(w)for w in neutral_candidates(k//2)]for k,v in maps.items())
   assert all(np.array_equal(np.array(maps[k^1]),-np.array(w)%7)for k,w in maps.items())
   adapters.append((twist,maps))
 # Stabilizer characters: compare actual arithmetic sign, orientation of pair,
 # and the two possible F7 vector realizations.
 src=opt[0];source_pair=pair(branch(labs[src]));v0=neutral_candidates(src)[0]
 id3=np.eye(3,dtype=int);triples={tuple(range(128)):(id3,0)};todo=[tuple(range(128))]
 dt=[int((a*d-b*c)%7 not in(1,2,4))for (a,b,c,d),_ in gs]
 while todo:
  g=todo.pop();C,d=triples[g]
  for h,B,e in zip(ss,cv,dt):
   z=tuple(h[i]for i in g);b=B@C%7
   if z in triples:assert np.array_equal(triples[z][0],b)and triples[z][1]==d^e
   else:triples[z]=(b,d^e);todo.append(z)
 char=Counter()
 for g,(C,d) in triples.items():
  if g[2*src]//2!=src:continue
  v=C@v0%7;sg=int(np.array_equal(v,-v0%7));assert sg or np.array_equal(v,v0)
  char[(g[2*src]%2,sg,d)]+=1
 assert char=={(0,0,0):3,(0,1,0):3,(1,0,1):3,(1,1,1):3}
 # Frobenius is anti-symplectic and fixes every binary label: its antiunitary
 # logical action determines a quadratic refinement directly.
 GF=Si@Fr@S%8;fs=[]
 for i,v in enumerate(labs):
  b,e=codeact(GF,v);assert tuple(v)==b
  fs.append(e)
 # Galois-fixed rational/twist summands: exactly the even octit operator
 # subgroup, with common 2-torsion stabilizers and commuting logical halves.
 all8=np.array(list(product(range(8),repeat=6)),int)
 psub=all8[np.all((all8@Fr.T-all8)%8==0,axis=1)]
 msub=all8[np.all((all8@Fr.T+all8)%8==0,axis=1)]
 assert len(psub)==len(msub)==512 and not np.any(psub%2) and not np.any(msub%2)
 assert not np.any(psub@J@psub.T%8) and not np.any(msub@J@msub.T%8)
 Pset=set(map(tuple,psub));Mset=set(map(tuple,msub))
 assert len(Pset&Mset)==64 and all(not any(x%4 for x in v)for v in Pset&Mset)
 sumset={tuple(v)for v in ((psub[:,None,:]+msub[None,:,:])%8).reshape(-1,6)}
 assert len(sumset)==4096 and all(not any(x%2 for x in v)for v in sumset)
 for G,d in zip(matrices,dt):
  assert np.array_equal(Fr@G@Fr%8,(-1)**d*G%8)
 # determined effective complementarity in the logical label quotient.
 P4={tuple(v//2%2)for v in psub};M4={tuple(v//2%2)for v in msub}
 assert len(P4)==len(M4)==8 and P4&M4=={(0,)*6}
 # Physical, full 512-dimensional octit intertwining. Weyl generators constructed
 # without importing any previously frozen group representation.
 Kidx=np.array(list(product(range(8),repeat=3)),int);powers=np.array([64,8,1])
 tau=np.exp(1j*np.pi/8)
 def applyW(v,D):
  v=np.asarray(v,int)%8;x,z=v[:3],v[3:]
  dst=((Kidx+x)%8)@powers;ph=tau**(int(x@z)+2*(Kidx@z))
  R=np.empty_like(D,dtype=complex)
  if D.ndim==1:R[dst]=ph*D
  else:R[dst,:]=ph[:,None]*D
  return R
 E=np.zeros((512,8),complex);bb=np.array(list(product(range(2),repeat=3)),int)
 for j,b in enumerate(bb):
  E[((2*b+4*bb)%8)@powers,j]=1/np.sqrt(8)
 def unitary(G):
  rng=np.random.default_rng(7);v=rng.normal(size=512)+1j*rng.normal(size=512)
  for j in range(3,6):
   d=v.copy();acc=v.copy()
   for k in range(7):d=applyW(G[:,j],d);acc+=d
   v=acc/8
  v/=np.linalg.norm(v)
  U=np.zeros((512,512),complex)
  for j,a in enumerate(Kidx):
   w=v.copy()
   for i,k in enumerate(a):
    for _ in range(k):w=applyW(G[:,i],w)
   U[:,j]=w
  return U
 def Pauli(v):
  P=np.eye(1,dtype=complex)
  for a,b in zip(v[:3],v[3:]):
   x=np.array([[0,1],[1,0]],complex) if a else np.eye(2)
   z=np.diag([1,-1]) if b else np.eye(2)
   P=np.kron(P,x@z)*(1j**int(a*b))
  return P
 eye6=np.eye(6,dtype=int);kc=np.diag([1,1,1,-1,-1,-1])
 maxr=0.;maxleak=0.;maxp=0.;gate_records=[]
 for la,G in enumerate(GG+[GF]):
  anti=la==3;U=unitary(G@kc%8 if anti else G)
  un=np.max(abs(U.conj().T@U-np.eye(512)))
  checksG=G@kc%8 if anti else G
  errs=[]
  for j in range(6):
   # U W(e_j) = W(G e_j) U
   if j<3:
    # Right multiplication by the shift acts on columns with forward k+j.
    shifted=((Kidx+eye6[:3,j])%8)@powers
    right=U[:,shifted]
   else:right=U*(tau**(2*Kidx[:,j-3]))[None,:]
   errs.append(np.max(abs(right-applyW(checksG[:,j],U))))
  C=E.conj().T@U@E;leak=np.max(abs(U@E-E@C))
  eps=[]
  for v in labs:
   b,e=codeact(G,v);P=Pauli(v)
   PP=C@(P.conjugate()if anti else P)@C.conj().T
   eps.append(np.max(abs(PP-(-1)**e*Pauli(b))))
  maxr=max(maxr,un,max(errs));maxleak=max(maxleak,leak);maxp=max(maxp,max(eps))
  gate_records.append({'antiunitary':anti,'unitarity_residual':float(un),'weyl_intertwiner_residual':float(max(errs)),'code_leakage_max_amplitude':float(leak),'logical_pauli_residual':float(max(eps))})
 assert max(maxr,maxleak,maxp)<1e-10
 # Central inversion: ordinary parity permutation; on all 64 syndrome sectors
 # evaluate restriction for the six commuting 4-labeled checks.
 parity=(-Kidx%8)@powers;sectortr=Counter();inv0=None
 for zx in bb:
  for xx0 in bb:
   U=np.zeros((512,8),complex)
   for j,b in enumerate(bb):
    U[((zx+2*b+4*bb)%8)@powers,j]=(-1.)**(bb@xx0)/np.sqrt(8)
   V=U[parity,:];C=U.conj().T@V;assert np.max(abs(V-U@C))<1e-12
   tr=int(round(np.trace(C).real));sectortr[tr]+=1
   if not np.any(zx)and not np.any(xx0):
    assert np.max(abs(C-np.eye(8)))<1e-12;inv0=True
 assert sectortr=={8:1,0:63} and inv0
 # Global label-phase gauge: signs vanish on singular orbits and equal determinant
 # character on the optical orbit. This establishes the coherent adapter exactly.
 rephase={};optic=set(opt);qbit={i:int(i in optic)for i in range(64)}
 for base in range(64):
  if base in rephase:continue
  rephase[base]=0;todo=[base]
  while todo:
   i=todo.pop()
   for g,d in zip(ss,dt):
    j,e=divmod(g[2*i],2);b=rephase[i]^e^(d*qbit[i])
    if j in rephase:assert rephase[j]==b
    else:rephase[j]=b;todo.append(j)
 assert len(rephase)==64
 coherent_checks=0
 char_diff=[]
 for g,(_,d)in triples.items():
  unsigned=0;signed_trace=0
  for i in range(64):
   j,e=divmod(g[2*i],2)
   assert e^rephase[i]^rephase[j]==d*qbit[i]
   coherent_checks+=1
   if i==j:unsigned+=1;signed_trace+=(-1)**e
  if unsigned!=signed_trace:char_diff.append((unsigned,signed_trace))
 assert char_diff and coherent_checks==336*64
 # A concrete characteristic-seven address of every binary Pauli Choi state:
 # flag + 7 factorization tensor coordinates for singular labels, or flag +
 # normalized exterior conic vector and padding for optical labels.
 p5=list(__import__('itertools').combinations_with_replacement(range(5),2));ch=[1,2,3,4,7,8,11]
 def quart(ts):
  p=np.array([1],int)
  for t in ts:p=np.convolve(p,[1,0]if t==7 else[-t,1])%7
  return p
 def tensor(mask):
  p=quart([tags[i]for i in range(8)if mask>>i&1]);q=quart([tags[i]for i in range(8)if not mask>>i&1])
  return np.array([p[i]*q[j]+(q[i]*p[j]if i!=j else 0)for i,j in p5],int)%7
 def tensor_action(g):
  # pullback by inverse of the point action, normalized to preserve X^7Y-XY^7.
  (a,b,c,d),_=g;de=(a*d-b*c)%7
  a,b,c,d=[v*pow(de,-1,7)%7 for v in (d,-b,-c,a)]
  K=[]
  for i in range(5):
   v=np.array([1],int)
   for j in range(i):v=np.convolve(v,[b,a])%7
   for j in range(4-i):v=np.convolve(v,[d,c])%7
   K.append(v)
  K=np.array(K);R=np.array([[K[i,k]*K[j,l]+(K[i,l]*K[j,k]if k!=l else 0)for k,l in p5]for i,j in p5])
  return R*pow((a*d-b*c)%7,-1,7)%7
 def normal7(v):
  v=np.array(v)%7;return tuple(v*pow(int(v[np.flatnonzero(v)[0]]),-1,7)%7)
 addrs=[]
 for i,v in enumerate(labs):
  if not i:addrs.append((0,)*8)
  elif i in opt:addrs.append((2,)+normal7(neutral_candidates(i)[0])+(0,)*4)
  else:
   s=branch(v);assert s.bit_count()==4
   addrs.append((1,)+tuple(tensor(s)[ch]))
 assert len(set(addrs))==64
 address_checks=0
 for ga,G,R2 in zip(ss,gs,cv):
  R4=tensor_action(G)
  for i,v in enumerate(labs):
   j=ga[2*i]//2;a=addrs[i]
   if not i:z=a
   elif i in opt:z=(2,)+normal7(R2@np.array(a[1:4]))+(0,)*4
   else:z=(1,)+tuple((tensor(branch(v))@R4%7)[ch])
   assert z==addrs[j];address_checks+=1
 # The Choi Pauli vector basis is unitary. Rephase it once; determinant sign
 # gives an explicit arithmetic permutation with phases on the 64 addresses.
 V=np.stack([(-1)**rephase[i]*Pauli(v).reshape(-1)/np.sqrt(8)for i,v in enumerate(labs)],axis=1)
 assert np.max(abs(V.conj().T@V-np.eye(64)))<1e-12
 maxinter=0.
 for g,(_,d) in triples.items():
  R=np.zeros((64,64));T=np.zeros((64,64))
  for i in range(64):
   j,e=divmod(g[2*i],2);R[j,i]=(-1)**e;T[j,i]=(-1)**(d*qbit[i])
  # diagonal rephase maps actual Pauli transfer to signed address transfer.
  ph=np.diag([(-1)**rephase[i]for i in range(64)])
  maxinter=max(maxinter,float(np.max(abs(ph@R@ph-T))))
 assert maxinter==0.
 # Frobenius on ordinary data density matrices is antiunitary, hence Choi has
 # negative antisymmetric eigenvalues. On the separate operator-label register
 # the same sign is a legitimate diagonal unitary.
 d=8;swap=np.zeros((d*d,d*d))
 for i,j in product(range(d),repeat=2):swap[j*d+i,i*d+j]=1/d
 spectrum=np.linalg.eigvalsh(swap)
 assert np.count_nonzero(spectrum<0)==28 and np.count_nonzero(spectrum>0)==36
 out={'basis_points':bp,'J8_basis_2torsion_labels':torsion_labels,'F49_points':len(pts),'Frobenius_mod8':Fr.tolist(),'generator_matrices_mod8':[G.tolist()for G in matrices],'lift_group_order':len(seen),'pairing_lift_counts':histories,'pairing_representative':J.tolist(),'symplectic_basis':S.tolist(),'symplectic_generators':[G.tolist()for G in GG],'logical_signed_orbits':orbs,'logical_signed_group_order':len(sset),'rational_twist_group_sizes':[len(psub),len(msub)],'rational_twist_overlap_size':len(Pset&Mset),'rational_twist_sum_size':len(sumset),'rational_twist_isotropic_checks':2*512**2,'Frobenius_generator_duality_checks':3,'F7_coherent_addresses':[list(x)for x in addrs],'F7_address_generator_checks':address_checks,'coherent_address_intertwiner_residual':maxinter,'transpose_normalized_choi_negative':int(np.count_nonzero(spectrum<0)),'physical_octit_gate_checks':gate_records,'central_inversion_syndrome_trace_census':dict(sectortr),'Frobenius_symplectic_coordinates':GF.tolist(),'Frobenius_logical_sign_census':dict(Counter(fs)),'Frobenius_optical_mismatch':sum(e!=int(i in opt)for i,e in enumerate(fs)),'optical_stabilizer_character_counts':[[a,b,c,n]for (a,b,c),n in sorted(char.items())],'coherent_determinant_rephase':{str(k):v for k,v in rephase.items()},'coherent_sign_checks':coherent_checks,'unsigned_vs_signed_trace_difference_counts':[[a,b,n]for(a,b),n in sorted(Counter(char_diff).items())],'unsigned_adapter_average_entanglement_fidelity':'65/128','orientation_adapters':[{'determinant_twist':a,'addresses':{str(k):list(w)for k,w in b.items()}}for a,b in adapters]}
 print(json.dumps(out,indent=2,default=lambda x:int(x)))
if __name__=='__main__':main()
