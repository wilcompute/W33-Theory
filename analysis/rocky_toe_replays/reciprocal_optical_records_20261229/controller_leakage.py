"""Which-record leakage versus actual register loss, Q8 temporal controller.
Replay python controller_leakage.py (numpy/scipy).
"""
import numpy as np, json, math,itertools
from collections import Counter
omega=np.exp(2j*np.pi/3);I=np.eye(3,dtype=complex)
X=np.roll(I,1,axis=0);Z=np.diag(omega**np.arange(3));F=omega**np.outer(np.arange(3),np.arange(3))/np.sqrt(3);P=np.diag(omega**((2*np.arange(3)**2)%3))
def W(t):
 p,q=t;return omega**((2*p*q)%3)*np.linalg.matrix_power(X,p)@np.linalg.matrix_power(Z,q)
def mul(A,B):return tuple((np.array(A).reshape(2,2)@np.array(B).reshape(2,2)%3).reshape(-1))
def mv(A,t):return tuple(np.array(A).reshape(2,2)@np.array(t)%3)
Id=(1,0,0,1);Fs=(0,2,1,0);Ps=(1,0,1,1);M={Id:I};qq=[Id]
for A in qq:
 for C,U in [(Fs,F),(Ps,P)]:
  B=mul(A,C)
  if B not in M:qq.append(B);M[B]=M[A]@U
ts=list(itertools.product(range(3),repeat=2));G=[(A,t) for A in M for t in ts];idx={e:i for i,e in enumerate(G)};n=len(G)
T=np.array([[idx[(mul(A,B),tuple((x+y)%3 for x,y in zip(t,mv(A,v))))] for B,v in G] for A,t in G],int)
id=idx[(Id,(0,0))];inv=np.argmax(T==id,axis=1);C=T[T[T,inv[:,None]],inv[None,:]];counts=np.bincount(C.ravel(),minlength=n);support=np.flatnonzero(counts);assert len(support)==72
As=sorted({G[i][0] for i in support});parity=np.array([[1.,0,0],[0,0,1],[0,1,0]])
B=np.array([[0,1,0],[1/np.sqrt(2),0,1/np.sqrt(2)],[-1/np.sqrt(2),0,1/np.sqrt(2)]],complex)
sigma=np.array([np.eye(2),1j*np.array([[0,1],[1,0]]),1j*np.array([[0,-1j],[1j,0]]),1j*np.diag([1,-1])])
def blockU(q):
 A=np.eye(3,dtype=complex);A[1:,1:]=np.einsum('i,ijk->jk',q,sigma);return B@A@B.conj().T
# Normalize projective representatives so the parity-odd scalar block equals 1.
quats=[];U=[]
for A in As:
 u=B.conj().T@M[A]@B;u=u/u[0,0]
 assert np.max(abs(u[0,1:]))<1e-12 and np.max(abs(u[1:,0]))<1e-12
 q=np.array([np.trace(s.conj().T@u[1:,1:]).real/2 for s in sigma])
 assert abs(np.dot(q,q)-1)<1e-12
 assert np.max(abs(B@u@B.conj().T-blockU(q)))<1e-12
 quats.append(q);U.append(blockU(q))
quats=np.array(quats);U=np.array(U);Iidx=As.index(Id)
# Obtain exact genus probabilities for the whole commutator subgroup, shape (t,A).
local={i:j for j,i in enumerate(support)};mt=np.array([[local[T[i,j]] for j in support] for i in support]);c=[int(counts[i]) for i in support];w=[0]*72;w[local[id]]=1;den=1;probs=[]
for g in range(1,9):
 w2=[0]*72
 for i in range(72):
  for j in range(72):w2[mt[i,j]]+=w[i]*c[j]
 w=w2;den*=n*n
 p=np.array([[w[local[idx[A,t]]]/den for A in As] for t in ts])
 assert abs(p.sum()-1)<1e-13;probs.append((g,p))
probs.append(('uniform',np.ones((9,8))/72))
# Null-cone moment decomposition for any positive rank-5 block moment matrix.
# Construct orthonormal zero-diagonal basis of traceless symmetric S recursively.
def zero_diagonal(S):
 d=len(S)
 if d==1:
  assert abs(S[0,0])<1e-10
  return np.eye(1)
 ev,V=np.linalg.eigh(S)
 if np.max(abs(ev))<1e-13:return V
 ip,im=np.argmax(ev),np.argmin(ev)
 assert ev[ip]>0 and ev[im]<0
 a=np.sqrt(-ev[im]/(ev[ip]-ev[im]));b=np.sqrt(ev[ip]/(ev[ip]-ev[im]))
 z=a*V[:,ip]+b*V[:,im]
 y=-b*V[:,ip]+a*V[:,im]
 rem=np.column_stack([y]+[V[:,j] for j in range(d) if j not in [ip,im]])
 return np.column_stack([z,rem@zero_diagonal(rem.T@S@rem)])
J=np.diag([-1,1,1,1,1])
# Distinct parity images enforce disjoint unitary supports under translation-label leakage.
images=np.array([W(t)@parity@W(t).conj().T for t in ts]);min_sep=min(np.linalg.norm(x-y) for i,x in enumerate(images) for y in images[:i])
assert min_sep>1
results=[];max_res=0
flat=np.array([u.reshape(-1)/np.sqrt(3) for u in U]).T
for g,p in probs:
 outA=[];outT=[];max_hjw=0;max_error=0
 for a,A in enumerate(As):
  pa=p[:,a]/p[:,a].sum()
  # conditioned on nonidentity symplectic label: translations exactly uniform.
  if A!=Id:assert np.ptp(pa)<1e-14
  us=np.array([W(t)@U[a] for t in ts]);K=us.reshape(9,9).T/np.sqrt(3)
  rho=(K*pa)@K.conj().T
  Wbasis=np.array([W(t).reshape(-1)/np.sqrt(3) for t in ts]).T
  decomp=Wbasis.conj().T@rho@Wbasis
  assert np.max(abs(decomp-np.diag(np.diag(decomp))))<1e-12
  outA.append(dict(rank=int(np.linalg.matrix_rank(rho,tol=1e-10)),min_weyl_weight=float(np.min(decomp.diagonal().real))))
 for j,t in enumerate(ts):
  pa=p[j]/p[j].sum()
  # moment matrix of (1,q) determines the full block-unitary twirl (quadratic channel).
  vecs=np.column_stack([np.ones(8),quats]);moment=(vecs.T*pa)@vecs
  assert np.linalg.eigvalsh(moment).min()>0
  L=np.linalg.cholesky(moment);S=L.T@J@L
  O=zero_diagonal(S);assert np.max(abs(O.T@O-np.eye(5)))<1e-12
  xs=L@O;assert np.max(abs(np.sum(xs[1:]**2,axis=0)-xs[0]**2))<1e-12
  weights=xs[0]**2;qs=(xs[1:]/xs[0]).T
  assert np.max(abs(np.sum(qs**2,axis=1)-1))<1e-12
  newU=np.array([W(t)@blockU(q) for q in qs]);oldU=np.array([W(t)@u for u in U])
  assert np.max(abs(newU@newU.conj().transpose(0,2,1)-I))<1e-12
  assert np.max(abs(newU@parity@newU.conj().transpose(0,2,1)-images[j]))<1e-12
  K=oldU.reshape(8,9).T*np.sqrt(pa)[None,:]
  Kp=newU.reshape(5,9).T*np.sqrt(weights)[None,:]
  cres=np.max(abs(K@K.conj().T-Kp@Kp.conj().T));assert cres<1e-11
  # measurement in 5 coefficient directions on controller restricted to t block
  R=np.linalg.pinv(K)@Kp
  assert np.max(abs(K@R-Kp))<1e-11
  orth=np.max(abs(R.conj().T@R-np.eye(5)));assert orth<1e-10
  max_hjw=max(max_hjw,orth);max_error=max(max_error,cres)
  outT.append(dict(rank=int(np.linalg.matrix_rank(K,tol=1e-10)),weights=weights.tolist(),min_weight=float(weights.min())))
 assert all(x['rank']==9 for x in outA) and all(x['rank']==5 for x in outT)
 # Loss of t register entirely, only A retained. Nonzero t have identical probabilities.
 assert np.max(abs(p[1:]-p[1]))<1e-13
 diff=p[0]-p[1];assert np.max(abs(np.delete(diff,Iidx)))<1e-13
 Ln=flat*np.sqrt(p[1])[None,:]
 # norm of identity label projected into nullspace of Ln
 _,sv,Vh=np.linalg.svd(Ln,full_matrices=True);rank=np.count_nonzero(sv>1e-10)
 Pker=Vh[rank:].conj().T@Vh[rank:]
 eps=np.sqrt(p[0,Iidx])-np.sqrt(p[1,Iidx])
 succ=float(abs(eps)**2*Pker[Iidx,Iidx].real)
 # test attaining corrector bra from null projection
 if succ>1e-20:
  ket=Pker[:,Iidx]/np.sqrt(Pker[Iidx,Iidx].real)
  assert np.linalg.norm(Ln@ket)<1e-12
  L0=flat*np.sqrt(p[0])[None,:]
  assert np.max(abs((L0@ket).reshape(3,3)-eps*ket[Iidx]*I/np.sqrt(3)))<1e-12
 results.append(dict(genus=g,weyl_conditioned_A=outA,mixed_five_conditioned_t=outT,HJW_max_residual=float(max_hjw),channel_residual=float(max_error),translation_register_lost_A_only_optimal_herald=succ,null_projection=float(Pker[Iidx,Iidx].real),identity_weight_difference=float(eps),correction_outcomes={'A_leaked_but_retained':9,'t_leaked_but_retained':45,'fully_dephased':72,'no_leak':9}))
# One ternary translation coordinate copied to inaccessible witness, uniform group.
# Spherical 4-simplex in quaternion space; 5-unitary channel per definite odd output row.
L=np.linalg.cholesky(np.diag([1.,.25,.25,.25,.25]))
O=zero_diagonal(L.T@J@L);xs=L@O;weights=xs[0]**2;qs=(xs[1:]/xs[0]).T
assert np.max(abs(weights-.2))<1e-12
bank=[]
for r in range(3):
 out=np.eye(3)[:,[r]+[i for i in range(3) if i!=r]]
 group=[]
 for q in qs:
  u=np.eye(3,dtype=complex);u[1:,1:]=np.einsum('i,ijk->jk',q,sigma)
  V=out@u@B.conj().T;group.append(V)
  assert np.max(abs(V@B[:,0]-np.eye(3)[:,r]))<1e-12
 bank.append(np.array(group))
allV=np.concatenate(bank);assert np.sum(np.abs(np.einsum('aij,bij->ab',allV.conj(),allV))/3>1-1e-10)==15
coarse=[]
for c0 in range(3):
 old=np.array([W(t)@u for t in ts if t[0]==c0 for u in U])
 new=np.concatenate([bank[r] for r in range(3) if r!=c0])
 K=old.reshape(24,9).T/np.sqrt(24);Kp=new.reshape(10,9).T/np.sqrt(10)
 rho=K@K.conj().T;rho2=Kp@Kp.conj().T
 residual=np.max(abs(rho-rho2));assert residual<1e-12
 rank=np.linalg.matrix_rank(K,tol=1e-10);assert rank==8
 # forbidden direction |c0><odd|, remaining full support
 test=np.outer(np.eye(3)[:,c0],B[:,0].conj()).reshape(9)
 assert np.linalg.norm(K.conj().T@test)<1e-12
 R=np.linalg.pinv(K)@Kp;assert np.max(abs(K@R-Kp))<1e-12
 # rank8, 10 Kraus: actual POVM from nonorthogonal coefficient rows (RR† projector on used subspace).
 assert np.max(abs(R@R.conj().T@R-R))<1e-12
 coarse.append(dict(leaked_translation_coordinate=c0,rank=int(rank),correction_outcomes_per_class=10,channel_residual=float(residual)))
# Counting lower bound, with k classes having >=2 unique labels and at least 10 incidences otherwise.
# If a class has <=1 unique, its odd image must be a single computational row by offdiag cancellation.
# For each row within that class 5 labels required by the block moment rank.
count_checks=0
for Mlabels in range(1,15):
 for ru in itertools.product(range(Mlabels+1),repeat=3):
  R=sum(ru)
  if R>Mlabels:continue
  k=sum(x>=2 for x in ru);necessary=30-2*k
  assert 2*Mlabels-R<necessary
  count_checks+=1
print(json.dumps(dict(parity_image_min_separation=float(min_sep),genus_tests=results,uniform_one_translation_coordinate_leak={'min_total_correcting_outcomes':15,'count_inequality_checks':count_checks,'conditional_channels':coarse}),indent=2))
