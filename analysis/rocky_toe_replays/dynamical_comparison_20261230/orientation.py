
import numpy as np,itertools as it,json
from functools import reduce
I=np.eye(2); X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
kron=lambda a:reduce(np.kron,a)
G=[kron([X,I]),kron([Y,I]),kron([Z,X]),kron([Z,Y])]
K=reduce(np.matmul,G)
op=lambda inds: kron([inds.get(i,np.eye(4)) for i in range(4)])
A=np.zeros((256,256),complex)
for p in it.permutations(range(4)):
 s=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
 A+=s*op(dict(enumerate(G[j] for j in p)))
L=[sum(op({i:1j*G[a]@G[b]}) for i in range(4)) for a,b in it.combinations(range(4),2)]
C=sum(l@l for l in L);Ks=sum(op({i:K}) for i in range(4))
D=16*np.eye(256)-Ks@Ks;H=C+D
bits=np.array(list(it.product(range(4),repeat=4)));k=np.diag(K).real
mask=(k[bits]>0)@(2**np.arange(4));idx=[np.where(mask==m)[0] for m in range(16)]
es=[];us=[]
for a in range(16):
 e,u=np.linalg.eigh(H[np.ix_(idx[a],idx[a])]);es.append(e.round(9));us.append(u)
 P=us[a][:,es[a]<1e-8];assert P.shape[1]==(2 if a in [0,15] else 0)
B={m:us[m][:,es[m]<1e-8] for m in (0,15)}
Ag=B[15].conj().T@A[np.ix_(idx[15],idx[0])]@B[0]/(8*np.sqrt(3))
assert np.allclose(Ag.conj().T@Ag,np.eye(2))
# Choose upper ground basis so A is swap between the two chirality sectors.
B[15]=B[15]@Ag
gs={m:np.kron(B[m],B[m]) for m in [0,15]}
def link(a,b,i):
 aa=a^(1<<i);bb=b^(1<<i)
 return sum(np.kron(op({i:g})[np.ix_(idx[aa],idx[a])],op({i:g})[np.ix_(idx[bb],idx[b])]) for g in G)
# exact fourth-order block from all 24 shortest sequences, no return to ground.
def flipblock(a,b):
 start=np.kron(B[a],B[b]);end=np.kron(B[a^15],B[b^15])
 V={}
 for m in range(16):
  for i in range(4):
   if not (m>>i)&1:V[m,i]=link(a^m,b^m,i)
 R={}
 for m in range(1,15):
  e=es[a^m][:,None]+es[b^m][None,:]
  u=np.kron(us[a^m],us[b^m]);R[m]=(u/e.ravel()[None,:])@u.conj().T
 S={0:start}
 for size in range(1,5):
  for m in range(1,16):
   if m.bit_count()!=size:continue
   T=sum(V[m^(1<<i),i]@S[m^(1<<i)] for i in range(4) if (m>>i)&1)
   S[m]=R[m]@T if m!=15 else T
 return -end.conj().T@S[15]
blocks=[flipblock(a,b) for a,b in [(0,0),(0,15)]]
for f in blocks: print(f, 'trace',np.trace(f),'eig',np.linalg.eigvals(f))
# Averaged product glove energy coefficient sign sign times (tr blocks real)/8.
# For each sign pair, rank4 state matrix offdiag between two sectors = signproduct I/16.
# trace Hrho sums each block and conjugate /16, so coefficient sum trace/8.
print("diag coefficient", sum(np.trace(f).real for f in blocks)/8)

from fractions import Fraction
import math
def clean(N,d):
 g=math.gcd(d,int(np.gcd.reduce(N.ravel())))
 return (N//g,d//g)
def mul(X,Y):
 A,d=X;B,e=Y
 bound=int(np.max(abs(A)))*int(np.max(abs(B)))*A.shape[1]
 assert bound<2**63, ("overflow",bound)
 return clean(A@B,d*e)
def add(vals):
 vals=list(vals); d=math.lcm(*[d for N,d in vals])
 assert sum(int(np.max(abs(N)))*(d//e) for N,e in vals)<2**63
 return clean(sum(N*(d//e) for N,e in vals),d)
def spectral_proj(H,e,ens):
 n=len(H);I=np.eye(n,dtype=np.int64);M=I.copy();d=1
 for f in ens:
  if f!=e:M=M@(H-f*I);d*=e-f
 if d<0:M=-M;d=-d
 return clean(M,d)
P={}
for m in range(16):
 hm=np.rint(H[np.ix_(idx[m],idx[m])].real).astype(np.int64)
 ens=sorted(set(map(int,es[m])))
 P[m]={e:spectral_proj(hm,e,ens) for e in ens}
 n,d=add(P[m].values())
 assert np.array_equal(n,d*np.eye(16,dtype=np.int64))
 for e,(n,d) in P[m].items():
  assert np.array_equal(hm@n,e*n) and np.array_equal(n@n,d*n)
  assert np.trace(n)>0
def ten(X,Y):
 A,d=X;B,e=Y;return clean(np.kron(A,B),d*e)
def resolv(a,b):
 terms=[]
 for e,Pa in P[a].items():
  for f,Pb in P[b].items():
   assert e+f>0
   N,d=ten(Pa,Pb);terms.append((N,d*(e+f)))
 return add(terms)
def exact(a,b):
 S={0:ten(P[a][0],P[b][0])}
 for size in range(1,5):
  for m in range(1,16):
   if m.bit_count()!=size:continue
   terms=[]
   for i in range(4):
    if (m>>i)&1:
     prev=m^(1<<i);V=link(a^prev,b^prev,i)
     assert np.max(abs(V.imag))<1e-10
     terms.append(mul((np.rint(V.real).astype(np.int64),1),S[prev]))
   T=add(terms)
   S[m]=mul(resolv(a^m,b^m),T) if m!=15 else T
 AA=A[np.ix_(idx[a],idx[a^15])];AB=A[np.ix_(idx[b],idx[b^15])]
 AA=np.kron(AA,AB);assert np.max(abs(AA.imag))<1e-10
 M,d=mul((np.rint(AA.real).astype(np.int64),1),S[15])
 return -Fraction(int(np.trace(M)),192*d)
traces=[exact(a,b) for a,b in [(0,0),(0,15),(15,0),(15,15)]]
assert traces==[Fraction(-1,192)]*4
coef=sum(traces)/16
assert coef==Fraction(-1,768)
print(json.dumps({"exact_traces":[str(t) for t in traces],"relative_orientation_energy_coefficient":str(coef),"product_glove_aligned_vs_anti_gap_coeff":str(-2*coef),"virtual_paths":96,"block_eigenvalues":[[str(Fraction(float(v.real)).limit_denominator()) for v in np.linalg.eigvals(f)] for f in blocks]},indent=2))
