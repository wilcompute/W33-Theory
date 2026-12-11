"""Independent finite-field character cohomology and up-type Yukawa
audit of Braun's published Fermat C5² rank5 monad (arXiv:0909.5682,
eq.46). Published stability and char0 spectrum used explicitly.
New computation: invariant up-type family rank, Higgs mass deformation.
Not a new compactification or normalized physical Yukawa."""
import itertools as it,numpy as np
from collections import Counter
from functools import lru_cache
p=101;w=next(i for i in range(2,p) if pow(i,5,p)==1)
def z(k):return pow(w,k%5,p)
@lru_cache(None)
def mon(n):return tuple(a for a in it.product(range(n+1),repeat=5) if sum(a)==n)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(i,k=1):return tuple(k*int(j==i) for j in range(5))
def shift(a):return (a[-1],*a[:-1])
# Published map encoded by its nonzero (target,source,variable,power)
# entries; data transcribed from eq.46.
blocks=[[None,3,None,None,2,None,1,None,3,4],
 [None,0,None,1,None,4,None,1,2,None],
 [4,None,None,3,None,None,4,0,None,2],
 [1,None,2,None,None,2,3,None,0,None],
 [None,None,4,None,0,1,None,3,None,0]]
deg=[1]*5+[2]*5
F={(j,i):[(unit(k,3-deg[i]),1)] for j,row in enumerate(blocks) for i,k in enumerate(row) if k is not None}
def shB(i):return 5*(i//5)+(i%5-deg[i])%5
def shC(i):return (i-3)%5
def transform(kind,s):
 a,t=s
 if kind=='B':u=(shB(t[0]),)
 elif kind=='C':u=(shC(t[0]),)
 elif kind=='BC':u=(shB(t[0]),shC(t[1]))
 elif kind in ['CC','ideal']:u=tuple(sorted(map(shC,t)))
 else:raise ValueError(kind)
 return shift(a),u
def weight(s):return (sum(i*v for i,v in enumerate(s[0]))+sum(i%5 for i in s[1]))%5
for (j,i),m in F.items():
 for a,v in m:
  assert (j-i%5+sum(k*x for k,x in enumerate(a)))%5==0
  assert (shift(a),v) in F[shC(j),shB(i)]
@lru_cache(None)
def space(kind):
 if kind=='B':return [(a,(i,)) for i in range(10) for a in mon(deg[i])]
 if kind=='C':return [(a,(i,)) for i in range(5) for a in mon(3)]
 if kind=='BC':return [(a,(i,j)) for i,j in it.product(range(10),range(5)) for a in mon(deg[i]+3)]
 n=6 if kind=='CC' else 1
 return [(a,t) for t in it.combinations_with_replacement(range(5),2) for a in mon(n)]
@lru_cache(None)
def orbitbasis(kind,r,s):
 seen=set();out=[]
 for v in space(kind):
  if v in seen or weight(v)!=s:continue
  orb=[v];u=transform(kind,v)
  while u!=v:orb.append(u);u=transform(kind,u)
  seen.update(orb)
  if r*len(orb)%5:continue
  out.append([(q,z(-r*k)) for k,q in enumerate(orb)])
 return out
def columns(kind,target,r,s,F,ideal=False):
 A=orbitbasis(kind,r,s);B=orbitbasis(target,r,s);ix={v[0][0]:j for j,v in enumerate(B)}
 M=np.zeros((len(B),len(A)),dtype=np.int64)
 for k,orb in enumerate(A):
  for (a,t),v in orb:
   if ideal:
    terms=[(add(a,unit(j,5)),t,v) for j in range(5)]
   else:
    i=t[0];terms=[]
    for j in range(5):
     for b,c in F.get((j,i),[]):
      u=(j,) if kind=='B' else tuple(sorted((j,t[1])))
      terms.append((add(a,b),u,c*v))
   for a,u,v in terms:
    j=ix.get((a,u))
    if j is not None:M[j,k]+=v
 return M%p
def rref(M):
 A=M.copy()%p;r=0;piv=[]
 for j in range(A.shape[1]):
  k=next((k for k in range(r,len(A)) if A[k,j]),None)
  if k is None:continue
  A[[r,k]]=A[[k,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  ix=np.flatnonzero(A[:,j]);ix=ix[ix!=r]
  A[ix]=(A[ix]-A[ix,j,None]*A[r])%p
  piv.append(j);r+=1
  if r==len(A):break
 return A,piv
def rank(A):return len(rref(A)[1])
def null(A):
 R,P=rref(A);q=[j for j in range(A.shape[1]) if j not in P];N=np.eye(A.shape[1],dtype=int)[:,q]
 for i,j in enumerate(P):N[j]=-R[i,q]%p
 assert not np.any(A@N%p)
 return N
def fc(r,s,F):
 return np.c_[columns('BC','CC',r,s,F),columns('ideal','CC',r,s,F,True)]
census={}
for a,b in it.product(range(5),repeat=2):
 M=columns('B','C',a,b,F);assert M.shape==(7,4) and rank(M)==4
 A=fc(a,b,F);q=len(A)-rank(A)
 if q:census[a,b]=q
assert sum(census.values())==6 and census[(0,0)]==1
print('H2(Lambda2 V) character census mod101',census,'H1(V)=3 each; published char0 spectrum matches dimensions')
# Actual invariant up-type coupling H1(V)² -> H2(Lambda²V).
M=columns('B','C',0,0,F);C=orbitbasis('C',0,0);Q=[];R=M.copy()
for j in range(7):
 v=np.eye(7,dtype=int)[:,j]
 if rank(np.c_[R,v])>rank(R):R=np.c_[R,v];Q.append(j)
assert len(Q)==3
A=fc(0,0,F);L=null(A.T);assert L.shape==(len(A),1)
B=orbitbasis('CC',0,0);ix={v[0][0]:j for j,v in enumerate(B)}
Y=np.zeros((3,3),int)
for i,j in it.product(range(3),repeat=2):
 v=np.zeros(len(B),int)
 for (a,t),c in C[Q[i]]:
  for (b,u),d in C[Q[j]]:
   k=ix.get((add(a,b),tuple(sorted(t+u))))
   if k is not None:v[k]+=c*d
 Y[i,j]=int((L.T@v%p)[0])
print('invariant up-type cubic family matrix mod101',Y.tolist(),'rank',rank(Y))
# Rank lower bound in char0 because published quotient dimension1
# and known cohomology ranks equal mod101. Zero mod101 not a char0 no-go.
# Higgs mass deformation: equivariant map direction orbit from seed.
def direction(i,j,a):
 D={};t=(i,j,a)
 for _ in range(5):
  i,j,a=t;D.setdefault((j,i),[]).append((a,1))
  t=(shB(i),shC(j),shift(a))
 return D
witness=None
for i in [0,5]:
 for j in range(5):
  for a in mon(3-deg[i]):
   if (j-i%5+sum(k*x for k,x in enumerate(a)))%5:continue
   D=direction(i,j,a);B=np.c_[columns('BC','CC',0,0,D),np.zeros((len(A),len(A.T)-len(orbitbasis('BC',0,0))),int)]
   assert B.shape==A.shape
   v=L.T@B%p
   if rank(np.vstack([A,v]))>rank(A):
    witness=(i,j,a);break
  if witness:break
 if witness:break
assert witness
print('first-order Higgs lifting direction seed(source,target,exponent)',witness)
print('PASS known SU5 GUT spectrum crosscheck and invariant up-type cubic + first-order vectorlike lifting audit; no SM breaking or full vacuum')
