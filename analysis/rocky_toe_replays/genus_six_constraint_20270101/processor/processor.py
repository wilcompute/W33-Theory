"""Reciprocal protected Fourier transport driven by actual Ferrers rank marks.
No separate cursor or externally switched dark parent. Rank-only first-degree
chiral parent is a sum of the same local terms per fuel cell.
"""
import math,json,itertools
import numpy as np
import scipy.linalg as la
from scipy.sparse import diags,bmat,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom
from clock import actual

def maxnorm(A):
 return math.sqrt(float(np.max(np.asarray(abs(A).sum(axis=0))))*float(np.max(np.asarray(abs(A).sum(axis=1)))))

def mode(sigma,N,L,mu=4.,mid=True):
 M=N*L;J=1/(N+L-1);t=math.pi/(2*J);s=np.arange(M+1)/M
 rho=sigma/7
 lam=8*np.hypot(1-s,rho*s)
 theta=np.arctan2(rho*s,1-s);delta=np.diff(theta)
 assert min(lam)>1
 k=J*np.sqrt(np.arange(1,M+1)*np.arange(M,0,-1))
 V=diags([k,k],[-1,1],format='csr')
 A=diags([k*np.cos(delta),k*np.cos(delta)],[-1,1],format='csr')
 B=diags([k*np.sin(delta),-k*np.sin(delta)],[-1,1],format='csr')
 E=diags(mu*lam,format='csr')
 # Rotated rail order: dark, bright, bus. This is unitarily equivalent to
 # unrotated local rank-addivite D(s)=8[(s/7)T,-(1-s)I].
 H=bmat([[A,B.T,None],[B,A,E],[None,E,V]],format='csr')
 C=diags(1/(mu*lam))@B
 residual=V@C-C@A
 # W=(I,0,-C) => H W-W A = (0,0,-(V C-C A)); bright cancellation exact.
 W=bmat([[diags(np.ones(M+1))],[None],[-C]],format='csr') if False else None
 bnd=2*maxnorm(C)+t*maxnorm(residual)+t*maxnorm(A-V)
 # Initial dark rail r=0. End dark rail r=M, identical global phase in every mode.
 x=np.zeros(3*(M+1),complex);x[0]=1
 y=expm_multiply((-1j*t)*H,x,traceA=0.0)
 wanted=np.zeros_like(x);wanted[M]=(-1j)**M
 err=float(np.linalg.norm(y-wanted));fid=float(abs(y[M])**2)
 assert err<=bnd+1e-8
 bus=float(np.sum(abs(y[2*(M+1):])**2))
 if mid:
  q=expm_multiply((-1j*t/2)*H,x,traceA=0.0)
  dist=np.sum(abs(q.reshape(3,M+1))**2,axis=0)
  baseline=binom.pmf(np.arange(M+1),M,.5)
  tv=float(np.sum(abs(dist-baseline))/2)
 else:dist=None;tv=None
 return dict(fidelity=fid,error=err,final_bus=bus,rigorous_bound=bnd,mid_TV_from_binomial=tv,
  interband_norm_bound=maxnorm(B),graph_dress_norm_bound=maxnorm(C),
  graph_defect_norm_bound=maxnorm(residual),clock_link_error_norm_bound=maxnorm(A-V)),dist

def hist_test(N=3,L=3):
 # Actual Ferrers eligibility graph (not only rank quotient).
 states=[a for a in itertools.product(range(N+1),repeat=L) if all(a[j]>=a[j+1] for j in range(L-1))]
 states.sort(key=lambda a:(sum(a),a));ix={a:i for i,a in enumerate(states)}
 M=N*L;J=1/(N+L-1);H=np.zeros((len(states),)*2)
 for q,a in enumerate(states):
  for i in range(L):
   if a[i]==N:continue
   b=list(a);j=b[i];b[i]+=1
   if tuple(b) not in ix:continue
   v=ix[tuple(b)];h=J*math.sqrt((j+L-i)*(N+i-j))
   H[q,v]=H[v,q]=h
 # Apply raising recursively; each rank slice is orthogonal.
 W=np.zeros((len(states),M+1));W[0,0]=1
 for r in range(M):
  W[:,r+1]=H@W[:,r]
  W[np.array([sum(a)!=r+1 for a in states]),r+1]=0
  W[:,r+1]/=np.linalg.norm(W[:,r+1])
 k=J*np.sqrt(np.arange(1,M+1)*np.arange(M,0,-1));K=np.diag(k,1)+np.diag(k,-1)
 assert np.linalg.norm(H@W-W@K)<1e-12
 # Verify that sum of local cell mark projectors acts as rank, and thus every
 # rank-linear dark-parent coupling preserves the actual collective subspace.
 marks=np.array([[int(a[i]>j) for i in range(L) for j in range(N)] for a in states])
 R=marks.sum(axis=1);assert np.linalg.norm(R[:,None]*W-W*np.arange(M+1))<1e-12
 # Explicit full rail history dynamics at a nontrivial singular value.
 rho=2.3/7;mm=4.;a=8*rho*R/M;b=-8*(1-R/M)
 Z=np.zeros_like(H);D1=np.diag(mm*a);D2=np.diag(mm*b)
 Full=np.block([[H,Z,D1],[Z,H,D2],[D1,D2,H]])
 lift=la.block_diag(W,W,W);small=lift.T@Full@lift
 res=np.linalg.norm(Full@lift-lift@small)
 assert res<1e-10
 t=math.pi/(2*J);p=np.zeros(len(Full));p[0]=1
 y=la.expm(-1j*t*Full)@p;v=la.expm(-1j*t*small)@lift.T@p
 return dict(N=N,L=L,history_dimension=len(states),rank_ladder_dimension=M+1,history_all_rails_intertwining_residual=float(res),full_vs_compressed_dynamics_residual=float(np.linalg.norm(y-lift@v)),mark_additivity_checks=len(states)*M)

def main():
 T,U,R,P,X=actual()
 sv=[]
 for s in sorted(la.svdvals(T)):
  if not sv or abs(s-sv[-1])>1e-8:sv.append(float(s))
 assert len(sv)==18
 rows=[]
 for N,L in [(4,4),(8,8),(16,16),(24,24),(64,1)]:
  aa=[];dists=[]
  for q in sv:
   a,d=mode(q,N,L);aa.append(a);dists.append(d)
  z=dict(N=N,L=L,M=N*L,primitive_J=1/(N+L-1),fixed_mu=4,time=math.pi*(N+L-1)/2,
   singular_modes=len(sv),worst_fidelity=min(a['fidelity'] for a in aa),worst_coherent_error=max(a['error'] for a in aa),
   max_final_bus=max(a['final_bus'] for a in aa),rigorous_finite_norm_bound=max(a['rigorous_bound'] for a in aa),
   max_mid_TV_from_binomial=max(a['mid_TV_from_binomial'] for a in aa),
   max_internal_pair_mid_TV=max(float(np.sum(abs(a-b))/2) for a,b in itertools.combinations(dists,2)),
   max_graph_defect=max(a['graph_defect_norm_bound'] for a in aa),max_graph_dress=max(a['graph_dress_norm_bound'] for a in aa))
  print(z,flush=True);rows.append(z)
 out=dict(actual_history_tests=[hist_test(3,3),hist_test(4,3)],polar_record_dynamics=rows)
 print(json.dumps(out,indent=2));open('processor.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
