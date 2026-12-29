"""Qutrit temporal-genus error ensemble and retained controller recovery.
Primary entry: python temporal_controller.py (numpy/scipy).
"""
import numpy as np,itertools,json,math
from collections import Counter
omega=np.exp(2j*np.pi/3)
I=np.eye(3,dtype=complex);X=np.roll(I,1,axis=0);Z=np.diag(omega**np.arange(3))
F=omega**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
P=np.diag(omega**((2*np.arange(3)**2)%3))
def W(t):
 p,q=t;return omega**((2*p*q)%3)*np.linalg.matrix_power(X,p)@np.linalg.matrix_power(Z,q)
def matkey(m):return tuple(m.reshape(-1))
def mul(A,B):return tuple((np.array(A).reshape(2,2)@np.array(B).reshape(2,2)%3).reshape(-1))
def mv(A,t):return tuple(np.array(A).reshape(2,2)@np.array(t)%3)
Id=(1,0,0,1);Fs=(0,2,1,0);Ps=(1,0,1,1)
M={Id:I};queue=[Id]
for A in queue:
 for B,U in [(Fs,F),(Ps,P)]:
  C=mul(A,B)
  if C not in M:queue.append(C);M[C]=M[A]@U
assert len(M)==24
vec=list(itertools.product(range(3),repeat=2))
adj=0
for A,U in M.items():
 for t in vec:
  assert np.max(np.abs(U@W(t)@U.conj().T-W(mv(A,t))))<1e-12;adj+=1
G=[(A,t) for A in M for t in vec];idx={e:i for i,e in enumerate(G)};U=np.array([W(t)@M[A] for A,t in G]);n=len(G)
T=np.empty((n,n),int)
for i,(A,t) in enumerate(G):
 for j,(B,v) in enumerate(G):
  T[i,j]=idx[(mul(A,B),tuple((x+y)%3 for x,y in zip(t,mv(A,v))))]
id=idx[(Id,(0,0))];inv=np.argmax(T==id,axis=1)
comm=T[T[T,T.shape[0]*0+inv[:,None]],inv[None,:]] # a b a^-1 b^-1 using table
# check against direct loop (same label, up to phase)
for i,j in [(0,0),(7,61),(100,52),(215,99)]:
 v=U[i]@U[j]@U[i].conj().T@U[j].conj().T
 assert abs(abs(np.trace(U[comm[i,j]].conj().T@v))/3-1)<1e-12
counts=np.bincount(comm.ravel(),minlength=n);support=np.flatnonzero(counts)
assert len(support)==72
assert np.all(np.isin(T[np.ix_(support,support)],support))
# Recover full known Q8 semidirect support (every A fixed-point-free except I).
syms={G[i][0] for i in support};assert len(syms)==8
for A in syms-{Id}:
 assert not any(mv(A,t)==t for t in vec[1:])
# Choi Gram directly from actual unitary traces.
Vs=U[support].reshape(72,9)/np.sqrt(3)
gram=Vs.conj()@Vs.T
pairs=0
for i,a in enumerate(support):
 for j,b in enumerate(support):
  target=1 if a==b else (0 if G[a][0]==G[b][0] else 1/9)
  assert abs(abs(gram[i,j])**2-target)<1e-12;pairs+=1
# Exact convolution powers of the commutator class law.
# Balanced genus words have the same distribution as products of independent commutators
# by the standard surface-word theorem. The endpoint always belongs to derived subgroup.
local_idx={x:i for i,x in enumerate(support)}
Mt=np.array([[local_idx[T[i,j]] for j in support] for i in support],dtype=int)
c=[int(counts[i]) for i in support];w=[0]*72;w[local_idx[id]]=1;den=1
rows=[];coherent=[];paulis=np.array([W(t) for t in vec])
coeff=np.einsum("vij,wij->wv",paulis.conj(),U[support])/3
assert np.max(np.abs(np.einsum("wv,vij->wij",coeff,paulis)-U[support]))<1e-12
for g in range(1,9):
 nextw=[0]*72
 for i in range(72):
  for j in range(72):nextw[Mt[i,j]]+=w[i]*c[j]
 w=nextw;den*=n*n;assert sum(w)==den
 p=np.array([x/den for x in w]); entropy=float(-np.sum(p[p>0]*np.log2(p[p>0])))
 f=(1+8*64.**(-g))/9
 # Weighted traces of actual representative verify known depolarizing fidelity.
 assert abs(np.dot(p,np.abs(np.trace(U[support],axis1=1,axis2=2))**2/9)-f)<1e-12
 rows.append(dict(g=g,entropy_bits=entropy,tv_from_uniform=float(.5*np.abs(p-1/72).sum()),pmax=float(p.max()),identity_probability=float(p[local_idx[id]]),distribution_count_classes=sorted(Counter(w).items()),fixed_7bit_perfect=True))
 # Coherent environment compression of random-unitary isometry, not available after dephasing.
 Evec=np.sqrt(p[:,None])*coeff; r=np.array([f]+[(1-f)/8]*8)
 normed=Evec/np.sqrt(r)[None,:]
 assert np.max(abs(normed.conj().T@normed-np.eye(9)))<1e-12
 # Project onto |e_v>; induced Kraus sqrt(r_v)W_v. Complement is unoccupied.
 rec=np.einsum("wv,w,wij->vij",normed.conj(),np.sqrt(p),U[support])
 assert np.max(abs(rec-np.sqrt(r)[:,None,None]*paulis))<1e-12
 corrected=np.array([A.conj().T@B for A,B in zip(paulis,rec)])
 assert np.max(abs(corrected-np.sqrt(r)[:,None,None]*I))<1e-12
 # Same environment measurement after complete label dephasing: no interference.
 mprob=p[:,None]*abs(normed)**2
 accept=float(mprob.sum());fd=float(np.sum(mprob*abs(coeff)**2)/accept)
 coherent.append(dict(g=g,coherent_outcomes=9,coherent_success=float(r.sum()),coherent_entropy_bits=float(-np.sum(r*np.log2(r))),dephased_accept_same_measurement=accept,dephased_conditional_entanglement_fidelity=fd))

# Exact Q(zeta12) numerator verification and annihilating polynomial certificates.
# z^4=z^2-1. All F numerator entries are powers of z; denominator sqrt(3)=z+z^-1.
zp=np.zeros((12,4),dtype=np.int64);zp[0,0]=1
for j in range(1,12):
 a=zp[j-1];zp[j]=[-a[3],a[0],a[1]+a[3],a[2]]
def zmatmul(A,B):
 c=np.zeros((A.shape[0],B.shape[1],7),dtype=np.int64)
 for i in range(4):
  for j in range(4):c[:,:,i+j]+=A[:,:,i]@B[:,:,j]
 for i in range(6,3,-1):
  c[:,:,i-2]+=c[:,:,i];c[:,:,i-4]-=c[:,:,i]
 return c[:,:,:4]
def zconj(A):
 return np.einsum('...i,ij->...j',A,zp[(-np.arange(4))%12],dtype=np.int64)
def zscalar(a,b):return zmatmul(a.reshape(1,1,4),b.reshape(1,1,4))[0,0]
def zidentity(n):
 M0=np.zeros((n,n,4),np.int64);M0[:,:,0]=np.eye(n,dtype=np.int64);return M0
sqrt3=zp[1]+zp[11]
E={Id:(zidentity(3),0)};qq=[Id]
Fnum=zp[4*np.outer(np.arange(3),np.arange(3))%12]
Pnum=np.zeros((3,3,4),np.int64)
for j in range(3):Pnum[j,j]=zp[8*j*j%12]
for A in qq:
 for B,mat,k in [(Fs,Fnum,1),(Ps,Pnum,0)]:
  C=mul(A,B)
  if C not in E:
   qq.append(C);E[C]=(zmatmul(E[A][0],mat),E[A][1]+k)
def Wnum(t):
 p,q=t;v=np.zeros((3,3,4),np.int64)
 for j in range(3):v[(j+p)%3,j]=zp[(4*(2*p*q+q*j))%12]
 return v
Gnum=[(zmatmul(Wnum(G[i][1]),E[G[i][0]][0]),E[G[i][0]][1]) for i in support]
phase=np.full((72,72),-1,int);exact_traces=0
for i,(Ai,di) in enumerate(Gnum):
 for j,(Aj,dj) in enumerate(Gnum):
  ztrace=np.trace(zmatmul(zconj(Ai).transpose(1,0,2),Aj),axis1=0,axis2=1)
  # denominator sqrt3^(di+dj)
  denom=zp[0]
  for _ in range(di+dj):denom=zscalar(denom,sqrt3)
  if i==j:assert np.array_equal(ztrace,3*denom);phase[i,j]=0
  elif G[support[i]][0]==G[support[j]][0]:assert np.all(ztrace==0)
  else:
   matches=[k for k in range(12) if np.array_equal(ztrace,zscalar(denom,zp[k]))]
   assert len(matches)==1;phase[i,j]=matches[0]
   assert abs(gram[i,j]-np.exp(2j*np.pi*phase[i,j]/12)/3)<1e-12
  exact_traces+=1
# For B_k=3^k(G_k−I), cert an integer-root annihilator and exact trace moments.
# Matrices are cyclotomic integer. Numeric clusters only propose roots; all identities exact.
def cert(k,clusters):
 B0=np.zeros((72,72,4),np.int64)
 for i in range(72):
  for j in range(72):
   if i!=j and phase[i,j]>=0:B0[i,j]=zp[(phase[i,j]*k)%12]
 roots=[int(round((v-1)*3**k)) for v,m in clusters]
 mult=[int(m) for v,m in clusters]
 assert len(set(roots))==len(roots)
 Z=zidentity(72)
 for v in roots:Z=zmatmul(Z,B0-v*zidentity(72))
 assert not np.any(Z)
 H=zidentity(72)
 for p in range(len(roots)):
  tr=np.trace(H,axis1=0,axis2=1)
  assert np.array_equal(tr,np.array([sum(m*v**p for v,m in zip(roots,mult)),0,0,0],np.int64))
  H=zmatmul(H,B0)
 # Hermitian annihilator with distinct roots plus Vandermonde trace identities certifies multiplicity.
 return dict(scaled_shift_roots=roots,multiplicities=mult)

# Uniform random member of G' held fixed and probed k times. Pure-state covariant square root
# measurement optimal, unambiguous reciprocal success lambda_min if full Gram rank.
probes=[]
for k in range(1,13):
 A=gram**k
 ev,vecs=np.linalg.eigh(A);assert ev.min()>-1e-10
 ev=np.where(ev<1e-10,0,ev)
 root=(vecs*np.sqrt(ev))@vecs.conj().T
 assert np.std(root.diagonal().real)<1e-12
 pops=np.diag(root).real**2
 pg=float(pops.mean())
 rank=int(np.count_nonzero(ev>1e-9))
 smallest=float(ev.min())
 # Square root measurement: matrix of amplitudes on ensemble span sqrt Gram.
 assert np.max(np.abs(np.sum(np.abs(root)**2,axis=0)-1))<1e-12
 # Universal group-covariant pretty good measurement success.  For unambiguous full-rank:
 # reciprocal Gram inverse condition, λ_min optimal common success.
 if rank==72:
  invA=np.linalg.inv(A)
  assert smallest*np.linalg.eigvalsh(invA).max()<1+1e-9
 probes.append(dict(k=k,rank=rank,p_guess=pg,p_unambiguous=smallest if rank==72 else 0.,eigenvalue_counts=[[float(v),int(len(a))] for v,a in []]))
 # Cluster eigenspectrum with stable eigenpositions.
 vals=[]
 for x in ev:
  if vals and abs(vals[-1][0]-x)<1e-9:vals[-1][1]+=1
  else:vals.append([float(x),1])
 probes[-1]['eigenvalue_counts']=vals
 probes[-1]['exact_cyclotomic_certificate']=cert(k,vals)
# Correction codebook for uniform G' if controller sends limited label and receiver applies one
# of M available Clifford inverses. Distinct correction cosets means cross fidelity exactly 1/9.
# Check concrete nested codebooks spread over at least two A, exact formula.
code=[]
order=sorted(range(72),key=lambda i:(G[support[i]][1],G[support[i]][0]))
for Mnum in [1,2,3,4,8,9,16,24,36,64,72]:
 k=order[:Mnum];scores=(abs(gram[:,k])**2).max(axis=1);f=float(scores.mean());exp=1/9 if Mnum==1 else 1/9+Mnum/81
 assert abs(f-exp)<1e-12
 code.append(dict(labels=Mnum,clifford_codebook_fidelity=f))
# Exact conditional single-missing commutator control:
# Fix a; averaging b gives on traceless Ad(a)*trace(Ad(a^-1))/8.
# Choi fidelities after inverse a determined by trace^2. Counts by char and EB status.
chars=np.rint(abs(np.trace(U,axis1=1,axis2=2))**2).astype(int)-1
char_counts=Counter(chars.tolist())
cond=[]
for a in range(n):
 probs=np.bincount(comm[a],minlength=n)/n
 # Apply inverse a; evaluate maximally entangled fidelity using Gram against U_a
 f=float(np.dot(probs,abs(np.einsum('ij,gij->g',U[a].conj(),U))**2/9))
 assert abs(f-(1+chars[a])/9)<1e-12
 cond.append(f)
out=dict(exact_cyclotomic_traces=exact_traces,adjoint_checks=adj,mub_overlap_checks=pairs,commutator_pairs=n*n,support_size=len(support),genus_laws=rows,coherent_controller=coherent,uniform_probe=probes,uniform_clifford_codebook=code,conditional_char_counts=dict(char_counts),conditional_eb_nonidentity=all(-1/8<=x/8<=1/4 for i,x in enumerate(chars) if i!=id))
print(json.dumps(out,indent=2))
