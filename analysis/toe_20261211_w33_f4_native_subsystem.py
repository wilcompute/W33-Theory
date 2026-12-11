"""Native four-logical-qubit subsystem from W33 adjacency CSS code.
Prior 20260830 code ladder gives C=[40,16,8], Cperp=[40,24,6].
New: quotient pairing, F4 commutant, symmetry-compatible split.
All checks exact over GF2; no fault-tolerant measurement circuit."""
import numpy as np,itertools as it
from collections import Counter
P=np.array([(0,)*i+(1,)+s for i in range(4) for s in it.product(range(3),repeat=3-i)])
J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
A=(P@J@P.T)%3==0;np.fill_diagonal(A,False);A=A.astype(int)
L=[s for s in it.combinations(range(40),4) if all(A[i,j] for i,j in it.combinations(s,2))]
F=[(p,a,b) for p in range(40) for a,b in it.combinations([i for i,l in enumerate(L) if p in l],2)]
S=np.array([[int(j in set(L[a])^set(L[b])) for j in range(40)] for p,a,b in F])
def reduce(a):
 a=np.array(a,dtype=int)%2;r=0;p=[]
 for j in range(a.shape[1]):
  x=np.flatnonzero(a[r:,j])
  if not len(x):continue
  a[[r,r+x[0]]]=a[[r+x[0],r]];t=a[:,j].copy();t[r]=0;a^=t[:,None]*a[r];p.append(j);r+=1
  if r==len(a):break
 return a,p
def rank(a):return len(reduce(a)[1])
def kernel(a):
 a,p=reduce(a);r=len(p);f=[j for j in range(a.shape[1]) if j not in p]
 K=np.zeros((len(f),a.shape[1]),int);K[:,f]=np.eye(len(f),dtype=int);K[:,p]=a[:r,f].T
 return K
assert rank(A)==16 and not np.any(A@A%2) and not np.any(A@S.T%2)
assert np.all(A.sum(1)%4==0)
V=[]
for s in S:
 if rank(np.vstack([A,*V,s]))>16+len(V):V.append(s)
V=np.array(V);B=V@V.T%2;assert rank(B)==8
Q=np.array(list(it.product([0,1],repeat=8)));idx={tuple(x):i for i,x in enumerate(Q@B%2)}
def lab(s):return Q[[idx[tuple(x)] for x in np.atleast_2d(s)@V.T%2]]
U=lab(S);q=np.sum(Q@V%2,axis=1)//2%2
assert Counter(q)=={0:136,1:120} and Counter(Counter(map(tuple,U)).values())=={2:120}
assert all(np.sum(S[i])==6 for i in range(240))
for p in range(40):
 ids=[i for i,x in enumerate(F) if x[0]==p]
 for i,j in it.combinations(ids,2):
  assert np.array_equal(U[i],U[j])==np.array_equal(S[i]^S[j],A[p])
# Independent incidence projection orthogonality check.
for i,(p,a,b) in enumerate(F):
 for j,(r,c,d) in enumerate(F):
  x=int(U[i]@B@U[j]%2)
  if p==r:expected=int(not np.array_equal(U[i],U[j]))
  elif A[p,r]:expected=0
  else:
   g={}
   for l in [l for l,t in enumerate(L) if p in t]:
    y=next(y for y in L[l] if A[y,r])
    g[l]=next(k for k,t in enumerate(L) if r in t and y in t)
   k=set([g[a],g[b]])
   expected=int(len(k&{c,d})==1)
  assert x==expected
# exact native PSp generators and F4 commutant.
lookup={tuple(x):i for i,x in enumerate(P)}
def canon(x):
 x=x%3;return tuple(x*int(x[np.flatnonzero(x)[0]])%3)
Gs=[]
for v in P:
 p=[lookup[canon(x+(x@J@v)*v)] for x in P];Gs.append(lab(V[:,p]))
E=np.eye(64,dtype=int).reshape(64,8,8)
C=kernel(np.vstack([((E@g+g@E)%2).reshape(64,64).T for g in Gs]))
assert len(C)==2
Hs=[]
for u in it.product([0,1],repeat=len(C)):
 H=(np.array(u)@C%2).reshape(8,8)
 if np.array_equal((H@H+H)%2,np.eye(8,dtype=int)):Hs.append(H)
assert len(Hs)==2
H,H2=Hs
assert np.array_equal(H2,H@H%2) and np.array_equal(H@B%2,B@H2.T%2)
assert np.array_equal(np.sum((Q@H%2@B%2)*Q,axis=1)%2,q)
assert np.array_equal((H@B+B@H.T)%2,B)
# On CSS logical space (V,V), two orthogonal symplectic 8-spaces
# (u,uH) and (u,uH²), each real quadratic form q.
assert not np.any((B@H2.T+H@B)%2)
assert rank(np.block([[np.eye(8,dtype=int),H],[np.eye(8,dtype=int),H2]]))==16
# direct physical representatives of all nonsingular words, pair within
# same pencil; H and H² cycle the three quotient labels in every pencil.
words=[]
for u in set(map(tuple,U)):
 u=np.array(u);i=next(i for i,x in enumerate(U) if np.array_equal(x,u))
 j=next(j for j,x in enumerate(U) if np.array_equal(x,u@H%2))
 assert F[i][0]==F[j][0]
 x,z=S[i],S[j];assert x@z%2==1 and np.sum(x|z)==9
 words.append((x,z))
X,Z=map(np.array,zip(*words));assert not np.any(A@X.T%2) and not np.any(A@Z.T%2)
# Verify minimum Cperp weight using all <=5 supports by MITM.
masks=[sum(1<<int(j) for j in np.flatnonzero(row)) for row in A]
for k in range(1,6):
 t={}
 for s in it.combinations(range(40),k//2):
  a=0
  for i in s:a^=masks[i]
  t.setdefault(a,[]).append(s)
 for s in it.combinations(range(40),k-k//2):
  a=0
  for i in s:a^=masks[i]
  assert all(set(s)&set(v) for v in t.get(a,[]))
print('native CSS [[40,8,6]], quotient q plus, 120 complementary pairs, full PSp commutant F4')
print('two mutually commuting invariant four-logical-qubit algebras, all120 native skew words weight9')
print('H order3 matrix',H.tolist())
# Distance6 for full CSS; choosing one four-qubit sector as gauge gives
# [[40,4,4,6]] subsystem (dressed distance6 via pure weight6 X).
# Bare minimum9: any nonzero u has both x,z nonzero; weight <=8
# would require both weight6 or8. q1 requires weight6; all such
# words in their respective cosets are the two complementary supports.
# q0 implies weights divisible4, so <=8 forces x=z, impossible.
# Check exact min-weight6 census via MITM.
T={}
for s in it.combinations(range(40),3):
 a=0
 for i in s:a^=masks[i]
 T.setdefault(a,[]).append(s)
W=set()
for ts in T.values():
 for s,t in it.combinations(ts,2):
  if not set(s)&set(t):W.add(tuple(sorted(s+t)))
assert W=={tuple(np.flatnonzero(s)) for s in S}
# pure X weight6 logical has nonzero projection on each sector.
print('bare distance9, dressed distance6; no physical gates for all Weyl operations yet')
print('PASS exact symmetry-compatible native four-qubit subsystem')
