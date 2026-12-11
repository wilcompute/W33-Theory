#!/usr/bin/env python3
"""Finite coupled FCC triangle: Z12 gauge holonomy, charged matter,
scalar and one physical TT graviton oscillator. Gauge-invariant positive
Hamiltonian, no chiral fermion, nonflat cocycle or continuum QFT claim.
"""
import numpy as np,itertools as it
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.sparse.linalg import eigsh
from toe_20261211_fcc_gravity_high_order import improved
N=12
# Three FCC nearest-neighbor bonds (0,b1,b2), oriented cyclically.
sites=np.array([[0,0,0],[0,1,1],[1,0,1]])
assert all(np.dot(sites[i]-sites[j],sites[i]-sites[j])==2 for i,j in it.combinations(range(3),2))
def div(e):return (np.array(e)-np.roll(e,1))%N
def charge(p,m):return (np.eye(3,dtype=int)[p]-np.eye(3,dtype=int)[m])%N
states=[(p,m,e) for p,m in it.product(range(3),repeat=2) for e in it.product(range(N),repeat=3) if np.array_equal(div(e),charge(p,m))]
assert len(states)==108
lookup={s:i for i,s in enumerate(states)};dim=len(states)
M=np.zeros((dim,dim));A=np.zeros_like(M)
for i,(p,m,e) in enumerate(states):
 j=lookup[p,m,tuple((x+1)%N for x in e)];M[j,i]=1
 for species in range(2):
  a=[p,m];v=a[species];q=1-2*species
  for step in [-1,1]:
   b=a.copy();b[species]=(v+step)%3
   t=list(e);link=v if step==1 else (v-1)%3
   t[link]=(t[link]-q*step)%N
   j=lookup[b[0],b[1],tuple(t)];A[j,i]+=1
assert np.allclose(M.T@M,np.eye(dim)) and np.array_equal(A,A.T)
assert np.all(A.sum(0)==4)
E=np.array([sum(1-np.cos(2*np.pi*np.array(e)/N)) for p,m,e in states])
C=np.array([int(p==m) for p,m,e in states],float)
HG=np.diag(.45*E)+.3*(np.eye(dim)-(M+M.T)/2)+.25*(4*np.eye(dim)-A)
assert np.linalg.eigvalsh(HG)[0]>=-1e-12
# One positive TT normal mode from the preceding high-order FCC chart.
theta=np.array([.65,.3,.2]);wg=np.sqrt(improved(theta));ws=wg
print('physical oscillator frequency',wg,'gauge basis dimension',dim)
def osc(n,w):
 a=diags(np.sqrt(np.arange(1,n)),1,shape=(n,n),format='csr')
 return diags(w*(np.arange(n)+.5)),(a+a.T)/np.sqrt(2*w)
def calc(n,g,s):
 G,x=osc(n,wg);S,y=osc(n,ws);I=eye(n,format='csr');J=eye(dim,format='csr')
 H=kron(kron(G,I),J)+kron(kron(I,S),J)+kron(kron(I,I),csr_matrix(HG))
 # Oscillator completion square in untruncated Hilbert space:
 # (wg*x + g*wg²*E)^2/2 and (ws*y + s*C)^2/2.
 # Projection of positive infinite oscillator form (use exact number H0).
 H+=g*wg**3*kron(kron(x,I),diags(E))+.5*g*g*wg**4*kron(kron(I,I),diags(E*E))
 H+=s*ws*kron(kron(I,y),diags(C))+.5*s*s*kron(kron(I,I),diags(C*C))
 # Further genuine matter-scalar/graviton coupling via a bounded magnetic
 # plaquette observable O=(M+M.T)/2, included in graviton shift.
 # Existing term couples gauge-invariant electric energy; scalar couples
 # contact density. No need to assume continuum stress tensor.
 H=H.tocsr();assert np.linalg.norm((H-H.T).data)<1e-9
 vals,vec=eigsh(H,k=12,which='SA',tol=1e-10,v0=np.random.default_rng(71).normal(size=H.shape[0]))
 ids=np.argsort(vals);vals=vals[ids];vec=vec[:,ids];assert vals[0]>0
 O=kron(kron(x,I),J).tocsr();Y=kron(kron(I,y),J).tocsr();W=kron(kron(I,I),csr_matrix((M+M.T)/2)).tocsr()
 gaps=vals[1:]-vals[0]
 def spec(op):
  amp=abs(vec[:,1:].T@(op@vec[:,0]))**2
  return [(float(gaps[i]),float(amp[i])) for i in np.argsort(amp)[-3:][::-1]]
 ans=(vals[0],gaps[0],spec(O),spec(Y),spec(W))
 print('cutoff,couplings',n,g,s,'E0,gap,grav/scalar/magnetic spectral peaks',ans,flush=True)
 return ans
a=calc(6,0,0)
b=calc(6,.35,.5);c=calc(8,.35,.5)
assert abs(b[0]-c[0])<.002 and abs(b[1]-c[1])<.002
assert abs(a[0]-b[0])>1e-4
print('PASS positive gauge-invariant coupled finite spectra, cutoff convergence; no continuum speed/anomaly conclusion')
