"""Two adjacent E8 plaquettes on theta graph (paths lengths 3,1,3):
exact Haar character-overlap variational matrices, and certified
Casimir-cut isolated-loop Schur enclosure. No continuum extrapolation."""
import numpy as np,itertools as it
from scipy.linalg import eigh
from functools import lru_cache
from toe_20261211_e8_haar_truncation_tensor_shells import A,R,rho,zero,adj,tensor,dim,cas
# All E8 fundamental highest weights in doubled coordinates.
F=np.rint(4*np.linalg.inv(A)).astype(int).T
assert np.array_equal(A@F.T,4*np.eye(8,dtype=int))
assert np.min(F@F.T)>0 and np.min(F@rho)>0
def cutoff(C):
 out=[]
 def rec(v,i):
  if i==8:out.append(tuple(v));return
  while cas(tuple(v))<=C:
   rec(v,i+1);v=v+F[i]
 rec(np.zeros(8,dtype=int),0)
 return sorted(set(out),key=lambda v:(cas(v),dim(v),v))
def isolated(C,g):
 vs=cutoff(C);ix={v:i for i,v in enumerate(vs)}
 out=sorted({w for v in vs for w in tensor(v) if w not in ix})
 jx={v:i for i,v in enumerate(out)}
 N=np.zeros((len(vs),len(vs)));B=np.zeros((len(vs),len(out)))
 for i,v in enumerate(vs):
  for w,m in tensor(v).items():
   if w in ix:N[i,ix[w]]=m
   else:B[i,jx[w]]=m
 assert np.array_equal(N,N.T)
 H=np.diag([4*cas(v)/60 for v in vs])-g*N
 e,U=np.linalg.eigh(H);upper=e[0]
 # All excluded Casimirs >C, multiplication norm<=248.
 q=4*C/60-248*g
 if q>upper:
  lower=np.linalg.eigvalsh(H-g*g*(B@B.T)/(q-upper))[0]
  # Schur complement: for true E<=upper, denominator q-E>=q-upper.
  assert lower<=upper+1e-11
  print('isolated certified',C,'g',g,'reps',len(vs),'lower',lower,'upper',upper,'width',upper-lower,'residual',g*np.linalg.norm(B.T@U[:,0]),flush=True)
  return lower,upper
 print('isolated cutoff too low for enclosure',C,g,flush=True)
for C,g in [(200,.02),(240,.05),(420,.1),(820,.2)]:
 isolated(C,g)
# Two-loop variational states P_ab=chi_a(U)chi_b(V), R_c=chi_c(UV).
# Opposite orientation on shared link chosen so UV cancels it.
# Haar integrals <P_ab,R_c>=delta_ac delta_bc/d_c (real reps).
# Electric 4(Ca+Cb)/60 on P block (cross derivative has vanishing
# class-function matrix elements); R_c exact energy6 Cc/60.
# Magnetic M=chi_adj(U)+chi_adj(V), R-R block zero, P-P fusion,
# P-R matrix by character products and orthogonality.
shell={zero}
for n in range(1,5):
 shell|={w for v in shell for w in tensor(v)}
 vs=sorted(shell,key=lambda v:(cas(v),dim(v),v));P=list(it.product(vs,repeat=2));Rr=[v for v in vs if v!=zero]
 N=len(P);m=len(Rr);idx={p:i for i,p in enumerate(P)}
 G=np.eye(N+m);E=np.zeros_like(G);M=np.zeros_like(G)
 for i,(a,b) in enumerate(P):
  E[i,i]=4*(cas(a)+cas(b))/60
  for w,k in tensor(a).items():
   j=idx.get((w,b))
   if j is not None:M[i,j]+=k
  for w,k in tensor(b).items():
   j=idx.get((a,w))
   if j is not None:M[i,j]+=k
  for j,c in enumerate(Rr,N):
   ov=int(a==b==c)/dim(c);G[i,j]=G[j,i]=ov
   E[i,j]=E[j,i]=6*cas(c)/60*ov
   M[i,j]=M[j,i]=(tensor(a).get(c,0)*int(b==c)+tensor(b).get(c,0)*int(a==c))/dim(c)
 for j,c in enumerate(Rr,N):E[j,j]=6*cas(c)/60
 assert np.min(np.linalg.eigvalsh(G))>0 and np.min(eigh(E,G,eigvals_only=True))>-1e-9
 for g in [.005,.1,1,3]:
  v=eigh(E-g*M,G,eigvals_only=True,subset_by_index=[0,1])
  e0=eigh((E-g*M)[:N,:N],eigvals_only=True,subset_by_index=[0,0])[0]
  assert v[0]<=e0+1e-9
  # Rigorous full ground lower from vacuum and QHQ>=4-2g*d.
  # Vacuum has zero diagonal, offdiag norm sqrt2*g. No claim
  # this is tight outside weak coupling.
  q=4-496*g;low=(q-np.sqrt(q*q+8*g*g))/2
  assert v[0]>=low-1e-8
  print('two adjacent loops shell',n,'states',N+m,'g',g,'product upper',e0,'rectangle upper',v[0],'improvement',e0-v[0],'rigorous coarse lower',low,'Ritz gap',v[1]-v[0],flush=True)
print('PASS Casimir-cut enclosure and coupled two-plaquette variational upper bounds; omitted spin networks not assumed closed')
