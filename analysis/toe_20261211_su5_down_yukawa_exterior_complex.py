"""Compute down-type SU5 cup products for both explicit stable rank5
monads via multiplicative exterior/symmetric resolution. All arithmetic
mod101; characteristic-zero nonvanishing follows when cohomology ranks
are preserved (prior stability + Serre duality). No physical Higgs vacuum."""
import itertools as it,numpy as np
from functools import lru_cache
from toe_20261211_braun_c25_monad_character_yukawa_audit import F,direction,deg,mon,add,shift,shB,shC,p,rank,null
def candidate(k):
 R={k:list(v) for k,v in F.items()}
 for key,sg in [(k,1),((5,2,(0,0,0,1,0)),-1)]:
  for q,terms in direction(*key).items():R.setdefault(q,[]).extend((a,sg*c) for a,c in terms)
 return R
def sortsg(t):return tuple(sorted(t)),(-1)**sum(a>b for a,b in it.combinations(t,2))
@lru_cache(None)
def basis(l,r,ideal=False):
 seen=set();out=[]
 for b in it.combinations(range(10),l):
  for c in it.combinations_with_replacement(range(5),r):
   n=sum(deg[i] for i in b)+3*r-5*ideal
   if n<0:continue
   for a in mon(n):
    v=(a,b,c)
    if v in seen or (sum(i*v for i,v in enumerate(a))+sum(i%5 for i in b)+sum(c))%5:continue
    orb=[];u=v;sg=1
    while not orb or u!=v:
     orb.append((u,sg));seen.add(u);aa,bb,cc=u
     b1,s=sortsg(tuple(map(shB,bb)));sg*=s
     u=(shift(aa),b1,tuple(sorted(map(shC,cc))))
    if sg==1:out.append(orb)
 return out
def index(B):return {v[0][0]:i for i,v in enumerate(B)}
def mat(l,r,R):
 A=basis(l,r);B=basis(l-1,r+1);ix=index(B);M=np.zeros((len(B),len(A)),np.int64)
 for k,orb in enumerate(A):
  for (a,b,c),sg in orb:
   for j,i in enumerate(b):
    for h in range(5):
     for m,v in R.get((h,i),[]):
      q=ix.get((add(a,m),b[:j]+b[j+1:],tuple(sorted(c+(h,)))))
      if q is not None:M[q,k]+=sg*(-1)**j*v
 assert np.max(abs(M),initial=0)<p//2, 'centered rational lift would alias'
 return M%p
def ideal(l,r):
 B=basis(l,r);A=basis(l,r,True);ix=index(B);M=np.zeros((len(B),len(A)),np.int64)
 for j,orb in enumerate(A):
  for (a,b,c),sg in orb:
   for i in range(5):
    u=list(a);u[i]+=5;q=ix.get((tuple(u),b,c))
    if q is not None:M[q,j]+=sg
 assert np.max(abs(M),initial=0)<p//2, 'centered rational lift would alias'
 return M%p
class Elim:
 def __init__(self,n):self.n=n;self.D={}
 def reduce(self,v):
  v=np.array(v,dtype=np.int64).copy()%p
  for i,w in sorted(self.D.items()):
   if v[i]:v=(v-v[i]*w)%p
  return v
 def add(self,v):
  v=self.reduce(v);nz=np.flatnonzero(v)
  if not len(nz):return False
  i=int(nz[0]);self.D[i]=v*pow(int(v[i]),-1,p)%p;return True
 def extend(self,M):
  for v in M.T:self.add(v)
def multiply(v,B,w,C,D):
 ix=index(D);out=np.zeros(len(D),np.int64)
 for i in np.flatnonzero(v):
  for j in np.flatnonzero(w):
   for (a,b,c),sg in B[i]:
    for (aa,bb,cc),ss in C[j]:
     if set(b)&set(bb):continue
     bt,sgn=sortsg(b+bb)
     q=ix.get((add(a,aa),bt,tuple(sorted(c+cc))))
     if q is not None:out[q]+=int(v[i])*int(w[j])*sg*ss*sgn
 return out%p
for key in [(0,2,(0,0,0,0,2)),(0,3,(0,2,0,0,0))]:
 R=candidate(key)
 # family reps in H1(V).
 C=basis(0,1);E=Elim(len(C));E.extend(mat(1,0,R));Q=[]
 for v in np.eye(len(C),dtype=int):
  if E.add(v):Q.append(v)
 assert len(Q)==3
 # H1(Lambda²V) = cycles in B C modulo boundaries and Fermat ideal.
 BC=basis(1,1);d1=mat(1,1,R);I=ideal(0,2)
 N=null(np.c_[d1,I])[:len(BC)]
 E=Elim(len(BC));E.extend(np.c_[mat(2,0,R),ideal(1,1)])
 H=[]
 for v in N.T:
  if E.add(v):H.append(v)
 assert len(H)==4
 # H2(Lambda³ V) product classes in B Sym²C, modulo d1 and ideal.
 B2=basis(1,2);D=mat(2,1,R);J=ideal(1,2)
 E=Elim(len(B2));E.extend(np.c_[D,J])
 print('candidate',key,'B Sym²C dimension',len(B2),'boundary rank',len(E.D),flush=True)
 # Verify each product is cycle modulo Fermat ideal.
 Dnext=mat(1,2,R);E0=Elim(Dnext.shape[0]);E0.extend(ideal(0,3))
 products=[]
 for q,h in it.product(Q,H):
  v=multiply(q,C,h,BC,B2)
  assert not np.any(E0.reduce(Dnext@v))
  products.append(E.reduce(v))
 P=np.array(products).T
 # Extract 4 independent product coordinates. H2 dual to H1 Lambda²V.
 _,ind=__import__('toe_20261211_braun_c25_monad_character_yukawa_audit',fromlist=['rref']).rref(P)
 print('span of down-type products',len(ind),flush=True)
 # Rank for fixed Higgs direction h: map from three 10 family states
 # to H2(Lambda³V), whose Serre pairing with h vanishes.
 witness=None
 for h in it.product(range(3),repeat=4):
  if not any(h):continue
  V=np.einsum('kij,j->ki',P.reshape(len(B2),3,4),h)%p
  if rank(V)==3:witness=h;break
 print('full-rank down-type Higgs direction',witness,flush=True)
 if len(ind)==4:
  C4=P[:,ind];_,rows=__import__('toe_20261211_braun_c25_monad_character_yukawa_audit',fromlist=['rref']).rref(C4.T)
  a=C4[rows,:];B=P[rows,:];X=null(np.c_[a,-B])[:4]
  # null basis free last12 columns, solve coefficients.
  assert np.array_equal(C4@X%p,P)
  X=X.reshape(4,3,4).transpose(1,0,2)
  # Pairing M:H2 coords -> H1 dual, require M X_i skew by graded product.
  eq=[]
  for x in X:
   for i,j in it.combinations_with_replacement(range(4),2):
    v=np.zeros((4,4),int);v[i,:]+=x[:,j];v[j,:]+=x[:,i];eq.append(v.ravel())
  S=null(np.array(eq));print('Serre pairing compatible dimension',S.shape[1],flush=True)
  if S.shape[1]==1:
   M=S[:,0].reshape(4,4);assert rank(M)==4
   Y=np.array([M@x%p for x in X]);assert not np.any((Y+Y.transpose(0,2,1))%p)
   print('down skew matrices mod101',Y.tolist(),'ranks',[rank(y) for y in Y],flush=True)
   # Any 3D common isotropic matter hyperplane requires every linear
   # combination rank <=2. Find explicit full-rank combination.
   for a in it.product(range(3),repeat=3):
    if rank(np.einsum('i,ijk->jk',a,Y)%p)==4:
     print('rank4 antisymmetric coupling combination: no common RPV-free matter hyperplane',a,flush=True);break
 print('PASS down cup-product control',flush=True)
