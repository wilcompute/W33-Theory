"""Clock-fiber exchange controls write Ferrers records while performing Cayley polar gates."""
import json,math
import numpy as np
import scipy.linalg as la
from scipy.sparse import diags
import h27base as h
from clock import actual
from processor import mode

def native():
 sqrtN=np.sqrt(np.array(h.N,dtype=float));M1=diags(sqrtN);M2=diags(1/sqrtN)
 rng=np.random.default_rng(2527);Y=rng.normal(size=(len(h.A),35))
 for D,Q in h.DQs:
  H=M1@Q@M2
  for k in range(5,0,-1):Y-=H@Y/(k*(k+2))
 V,s,_=la.svd(Y,full_matrices=False);V=V[:,:27]
 Cs=[V.T@(M1@M@M2@V) for M in h.Ms]
 T,U,R,P,X=actual()
 ev,F=la.eigh((P[0]+P[0].conj().T)/2);F=F[:,-9:]
 A=Cs[0]
 Be=F.conj().T@(A+T.conj().T@A@T+T@A@T.conj().T)@F
 Bo=1j*F.conj().T@(A@Cs[1]-Cs[1]@A)@F
 Bs=[]
 for G in [Be,Bo]:
  G=(G+G.conj().T)/2;G-=np.trace(G)/9*np.eye(9);G/=np.linalg.norm(G,2)
  Bs.append(G)
 return T,X,F,Bs

def lr(G):
 d=len(G[0]);n=d*d;V=[];O=[]
 def add(A):
  v=A.ravel().astype(complex)
  for _ in range(2):
   if V:
    Q=np.array(V);v-=Q.T@(Q.conj()@v)
  t=np.linalg.norm(v)
  if t>1e-9: q=v/t;V.append(q);O.append(q.reshape(d,d))
 G=[1j*(A-np.trace(A)/d*np.eye(d)) for A in G]
 for A in G:add(A)
 i=0
 while i<len(O) and len(O)<n-1:
  A=O[i]
  for B in G:add(A@B-B@A)
  i+=1
 return len(O)

def main():
 T,X,F,Bs=native();I=np.eye(9);out=[]
 for k,G in enumerate(Bs):
  # raw linear Cayley map; no precomputed exponential or polar operator in H.
  for eta in [.1,.5,1.]:
   K=I-1j*eta*G;U,P=la.polar(K);e,V=la.eigh(G)
   target=(V*np.exp(-1j*np.arctan(eta*e)))@V.conj().T
   er=float(np.linalg.norm(U-target));assert er<1e-12
   # Coupling A->B is K, parent linear in K; all actual 9 eigenspaces covered.
   vv=[mode(float(s),8,8,mu=4,mid=False)[0] for s in la.svdvals(K)]
   row=dict(generator='even' if k==0 else 'orientation_odd',eta=eta,polar_arctan_residual=er,
    tangent_error=float(np.linalg.norm((V*np.arctan(eta*e)/eta)@V.conj().T-G,2)),
    full_record_fidelity=min(r['fidelity'] for r in vv),max_coherent_error=max(r['error'] for r in vv))
   print(row,flush=True);out.append(row)
 # Numerical finite-angle Lie ranks: arbitrary real eta near zero rigorously
 # generate tangent control Lie algebra because d arctan(eta G)/deta|0=G.
 ranks=[]
 for eta in [.01,.1,.5,1.]:
  GG=[]
  for G in Bs:
   e,V=la.eigh(G);GG.append((V*np.arctan(eta*e)/eta)@V.conj().T)
  ranks.append([eta,lr(GG)])
 # Show raw oriented fiber Hamiltonian cannot be inserted as a spectator
 # without dressing the polar transport: commutator with T†T nonzero when
 # extended by X across the three sectors.
 Bframe=np.concatenate([F,X@F,X@X@F],axis=1)
 Q=Bframe.conj().T@T.conj().T@T@Bframe
 nonpass=[]
 for G in Bs:
  K=np.kron(np.eye(3),G)
  nonpass.append(float(np.linalg.norm(Q@K-K@Q,2)/np.linalg.norm(Q,2)))
 assert min(nonpass)>1e-3
 out=dict(linear_map_record_gates=out,numerical_finite_angle_Lie_ranks=ranks,native_fiber_vs_raw_Fourier_metric_commutator_ratios=nonpass)
 print(json.dumps(out,indent=2));open('fiber_record.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
