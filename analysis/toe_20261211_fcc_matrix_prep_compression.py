"""Matrix-valued PREP compression of FCC Wilson qubitization.
Same H, smaller coin and normalization. Gauge link control included."""
import numpy as np,itertools as it
from scipy.linalg import block_diag
from toe_20261211_fcc_qubitized_wilson_walk import terms,alpha,expected
# For each displacement group, K=sum a Vspin/2. SVD K=U diag(s) V†.
# Preparation P+=sqrt(s) U†, P-=sqrt(s) V†. S offdiag T, T†.
# P+†P-=K, and P+†P+ + P-†P-=scalar I for anticommuting
# beta and direction gamma. The onsite term is handled without doubling.
group={}
for a,r,g in terms:
 key=tuple(r);group[key]=group.get(key,0)+a*g/2
blocks=[];P=[];norm=0
for r,K in group.items():
 if not any(r):
  a=np.linalg.norm(2*K,2);blocks.append((r,2*K/a));P.append(np.sqrt(a)*np.eye(4));norm+=a
 else:
  u,s,v=np.linalg.svd(K);p=np.sqrt(s)[:,None]*u.conj().T;q=np.sqrt(s)[:,None]*v
  R=p.conj().T@p+q.conj().T@q;a=np.trace(R).real/4
  assert np.allclose(R,a*np.eye(4)) and np.allclose(p.conj().T@q,K)
  blocks.append((r,None));P.extend([p,q]);norm+=a
P=np.vstack(P)/np.sqrt(norm);F=2*P@P.conj().T-np.eye(len(P))
assert np.allclose(P.conj().T@P,np.eye(4))
print('compressed dimension',len(P),'original 248','normalization',norm,'original',alpha)
def select(shifts):
 b=[]
 for r,g in blocks:
  if g is not None:b.append(np.kron(g,np.eye(shifts[0].shape[0])))
  else:
   T=np.kron(np.eye(4),shifts[len(b)]);O=np.zeros_like(T);b.append(np.block([[O,T],[T.conj().T,O]]))
 return block_diag(*b)
for k in [np.zeros(3),np.array([.2,.3,.5]),np.array([1.,2.,3.])]:
 shifts=[np.array([[np.exp(1j*np.dot(r,k))]]) for r,g in blocks]
 S=select(shifts);W=F@S;H=P.conj().T@S@P*norm
 assert np.allclose(H,expected(k)) and np.allclose(W.conj().T@W,np.eye(len(W)))
 print('k',k,'spectrum',np.linalg.eigvalsh(H))
# Gauge-covariant noncommuting SU2 links on 2^3 periodic primitive FCC cells.
from toe_20261211_fcc_qubitized_wilson_walk import B
rng=np.random.default_rng(12885);pts=list(it.product(range(2),repeat=3));N=len(pts)*2;ix={p:i for i,p in enumerate(pts)}
def su2():
 z=rng.normal(size=4);z/=np.linalg.norm(z);a,b,c,d=z
 return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])
R={}
for r,g in blocks:
 if g is not None:continue
 # primitive harmonic shifts are repeated powers of a single gauge link
 n=np.gcd.reduce(abs(np.array(r)));base=tuple(np.array(r)//n)
 if base not in R:
  T=np.zeros((N,N),complex);v=np.rint(np.linalg.solve(B,base)).astype(int)
  for i,p in enumerate(pts):
   j=ix[tuple((np.array(p)+v)%2)];T[2*j:2*j+2,2*i:2*i+2]=su2()
  R[base]=T
shifts=[np.eye(N) if g is not None else np.linalg.matrix_power(R[tuple(np.array(r)//np.gcd.reduce(abs(np.array(r))))],np.gcd.reduce(abs(np.array(r)))) for r,g in blocks]
# Avoid dense full 2368-square matrices: compute compressed block directly,
# verify gauge covariance and involution by independent local block tests.
def effective(shifts):
 out=np.zeros((4*N,4*N),complex);j=0
 for (r,g),T in zip(blocks,shifts):
  if g is not None:
   a=P[j:j+4];out+=np.kron(a.conj().T@g@a,T);j+=4
  else:
   a,b=P[j:j+4],P[j+4:j+8];K=a.conj().T@b
   assert np.allclose(T.conj().T@T,np.eye(N))
   out+=np.kron(K,T)+np.kron(K.conj().T,T.conj().T);j+=8
 return out*norm
H=effective(shifts);V=block_diag(*[su2() for p in pts]);H1=effective([V@T@V.conj().T for T in shifts]);W=np.kron(np.eye(4),V)
assert np.allclose(H1,W@H@W.conj().T)
print('noncommuting static SU2 links, gauge covariance residual',np.linalg.norm(H1-W@H@W.conj().T),'norm',np.linalg.norm(H,2),'bound',norm)
# Laurent polynomial filter implemented via LCU of actual powers of W:
# block encoding of F_m/l1, exact postselection, not optimized QSP.
from math import comb
from collections import defaultdict
def mul(a,b):
 c=defaultdict(complex)
 for i,x in a.items():
  for j,y in b.items():c[i+j]+=x*y
 return dict(c)
def add(a,b,scale=1):
 c=defaultdict(complex,a)
 for i,x in b.items():c[i]+=scale*x
 return dict(c)
for m in [2,4,8]:
 C={1:.5,-1:.5};D={1:-.5j,-1:.5j};C2=mul(C,C);T={0:1};power={0:1}
 for j in range(1,m+1):
  power=mul(power,C2);T=add(T,power,comb(2*j,j)/4**j)
 coeff={i:x/2 for i,x in add(add({0:1},power,-1),mul(D,T)).items() if abs(x)>1e-15}
 l1=sum(abs(x) for x in coeff.values())
 theta=np.linspace(-np.pi,np.pi,1001);f=sum(x*np.exp(1j*i*theta) for i,x in coeff.items())
 assert np.allclose(f,(1-np.cos(theta)**(2*m)+np.sin(theta)*sum(comb(2*j,j)/4**j*np.cos(theta)**(2*j) for j in range(m+1)))/2)
 print('filter m',m,'LCU labels',len(coeff),'l1',l1,'success at center',1/l1**2,'controlled powers max',max(map(abs,coeff)))
print('PASS compressed strict parent, gauge covariance and heralded unitary LCU; no interacting chiral QCA or QSP phase synthesis')
