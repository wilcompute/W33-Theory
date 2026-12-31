"""Exact shared-memory commutation tradeoff and operational signal checks."""
import itertools,json,numpy as np
from scipy.linalg import polar
def swap(d):
 s=np.zeros((d*d,d*d))
 for i,j in itertools.product(range(d),repeat=2):s[j*d+i,i*d+j]=1
 return s
def emb_AM(u,d,b):
 return np.kron(u,np.eye(b)).reshape(d,d,b,d,d,b).transpose(0,2,1,3,5,4).reshape(d*b*d,d*b*d)
def emb_BM(v,d):return np.kron(np.eye(d),v)
def ptrace_m(x,d,b):return np.trace(x.reshape(b,d,b,d),axis1=1,axis2=3)/d
def hs(x):return float(np.vdot(x,x).real/x.shape[0])
def unitary(r,n):
 z=r.normal(size=(n,n))+1j*r.normal(size=(n,n));q,R=np.linalg.qr(z)
 return q*(np.diag(R)/abs(np.diag(R)))
def last_B(r,d):
 return np.einsum('abcadc->bd',r.reshape(d,d,d,d,d,d))
def state(a,d):
 x=np.zeros(d);x[a]=1;return np.outer(x,x)
def check():
 rng=np.random.default_rng(171231); rows=[];m=0;normerr=0;deltaerr=0;sigerr=0;maxn=0
 for d,b in [(2,2),(3,2),(3,3),(3,4),(4,3),(5,2)]:
  s=swap(d);si=emb_AM(s,d,b)
  for _ in range(20):
   t=float(rng.uniform(.05,.95));v=unitary(rng,b*d);vi=emb_BM(v,d)
   w=ptrace_m(v,d,b);q,_=polar(w);u=np.sqrt(1-t)*np.eye(d*d)-1j*np.sqrt(t)*s
   ui=emb_AM(u,d,b);c=ui@vi-vi@ui
   truth=2*t*(1-hs(w));err=abs(hs(c)-truth);m=max(m,err)
   distance=hs(v-np.kron(q,np.eye(d)));pred=2-2*np.linalg.svd(w,compute_uv=False).sum()/b
   normerr=max(normerr,abs(distance-pred));assert distance<=truth/t+1e-12
   maxn=max(maxn,distance*t/hs(c))
  rows.append(dict(d=d,b=b,tests=20))
 for d in (2,3,4,5):
  s=swap(d)
  for t,u in itertools.product((0.,.125,.5,.75,1.),repeat=2):
   A=emb_AM(np.sqrt(1-t)*np.eye(d*d)-1j*np.sqrt(t)*s,d,d)
   B=emb_BM(np.sqrt(1-u)*np.eye(d*d)-1j*np.sqrt(u)*s,d)
   c=A@B-B@A
   deltaerr=max(deltaerr,abs(np.linalg.norm(c,2)-np.sqrt(3*t*u)))
   out=[]
   for a in (0,1):
    r=np.kron(np.kron(state(a,d),np.eye(d)/d),np.eye(d)/d)
    out.append(last_B(B@A@r@A.conj().T@B.conj().T,d))
    want=(1-t*u)*np.eye(d)/d+t*u*state(a,d)
    sigerr=max(sigerr,float(np.max(abs(out[-1]-want))))
    back=last_B(A@B@r@B.conj().T@A.conj().T,d)
    sigerr=max(sigerr,float(np.max(abs(back-np.eye(d)/d))))
   td=float(np.linalg.svd(out[0]-out[1],compute_uv=False).sum()/2)
   sigerr=max(sigerr,abs(td-t*u))
 assert max(m,normerr,deltaerr,sigerr)<1e-11
 # Projectors onto the keep and send operator subspaces have all
 # principal cosines 1/d. Check full Choi channels against contractions.
 clone=[];clone_err=0.;maxsum={};kyfan_error=0.;frontier_error=0.;end_to_end_error=0.
 for d in (2,3,4,5):
  S=swap(d); vs=[unitary(rng,d*d) for _ in range(30)]
  vs += [np.sqrt(1-t)*np.eye(d*d)-1j*np.sqrt(t)*S for t in (.0,.25,.5,.75,1.)]
  ss=[]; eye=np.eye(d)
  for v in vs:
   K=hs(ptrace_m(v,d,d));F=hs(ptrace_m(S@v,d,d))
   # Explicit Kraus with environment output B, input B blank I/d.
   def fe(w):
    x=w.reshape(d,d,d,d); return sum(abs(np.trace(x[i,:,j,:]))**2 for i,j in itertools.product(range(d),repeat=2))/d**3
   clone_err=max(clone_err,abs(K-fe(v)),abs(F-fe(S@v)))
   t=.75
   # Compose A->M depolarizing write with M->B read.
   # Explicit Kraus for read, reshaped with output M as environment.
   x=(S@v).reshape(d,d,d,d)
   kraus=[x[i,:,j,:]/np.sqrt(d) for i,j in itertools.product(range(d),repeat=2)]
   write=[np.sqrt(t)*eye]+[np.sqrt((1-t)/d)*np.outer(eye[:,i],eye[:,j]) for i,j in itertools.product(range(d),repeat=2)]
   end=sum(abs(np.trace(q@w))**2 for q in kraus for w in write)/d**2
   end_to_end_error=max(end_to_end_error,abs(end-(1/d**2+t*(F-1/d**2))))
   eps2=2*t*(1-K)
   assert end<=1/d**2+eps2/2+1e-12
   bound=(np.sqrt(K)/d+np.sqrt(max(0,1-K))*np.sqrt(1-1/d**2))**2
   assert F<=bound+1e-11 and K+F<=1+1/d**2+1e-11
   # Check the sharper mixed-blank Ky Fan inequality pointwise on pure inputs.
   psi=rng.normal(size=d)+1j*rng.normal(size=d);psi/=np.linalg.norm(psi)
   p=np.outer(psi,psi.conj());rho=v@np.kron(eye/d,p)@v.conj().T
   val=float(np.trace(rho@(np.kron(p,eye)+np.kron(eye,p))).real)
   kyfan_error=max(kyfan_error,max(0,val-(1+1/d)))
   assert val<=1+1/d+1e-12
   if len(ss)>=30:
    frontier_error=max(frontier_error,abs(K+F-(1+1/d**2)))
   ss.append(K+F)
  maxsum[str(d)]=max(ss)
  clone.append(dict(d=d,samples=len(vs),max_K_plus_F=max(ss),universal_subspace_bound=1+1/d,sharp_mixed_blank_bound=1+1/d**2))
 assert clone_err<1e-12
 # finite direct-sum memory layouts: all pairs of factor dimensions in every block
 # classify possibility of nonabelian on both in SAME block, or qutrit on both
 layouts={}
 for D in range(1,13):
  # block dimension l*r, with no redundant multiplicity needed (extra copies are blocks).
  def rec(left,prev):
   if not left:yield ();return
   for l in range(1,left+1):
    for r in range(1,left//l+1):
     if (l,r)<prev:continue
     for rest in rec(left-l*r,(l,r)):yield ((l,r),)+rest
  L=list(rec(D,(1,1)))
  layouts[str(D)]=dict(layouts=len(L),same_block_two_qubits=sum(any(l>=2 and r>=2 for l,r in z)for z in L),same_block_two_qutrits=sum(any(l>=3 and r>=3 for l,r in z)for z in L))
 # explicit 3-state disjoint direct-sum model: one qubit and a classical flag, no same-block pair.
 return dict(random_matrix_tests=rows,max_HS_identity_error=m,max_polar_error=normerr,max_distance_to_bound=maxn,partial_swap_grid_cases=100,max_operator_norm_error=deltaerr,max_signalling_error=sigerr,qutrit_order_three=dict(t=.75,normalized_commutator_squared=1.,operator_norm=3**.5*.75,forward_trace_distance=.5625,optimal_binary_success=.78125),layouts=layouts,transfer_checks=clone,max_explicit_kraus_error=clone_err,max_pointwise_Ky_Fan_violation=kyfan_error,partial_swap_frontier_error=frontier_error,max_end_to_end_error=end_to_end_error)
if __name__=='__main__':print(json.dumps(check(),indent=2))
