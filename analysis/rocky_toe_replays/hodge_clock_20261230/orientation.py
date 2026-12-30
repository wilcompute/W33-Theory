
import itertools, numpy as np
from functools import reduce
from scipy.linalg import null_space
I=np.eye(2); X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
G=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)]
K=reduce(np.matmul,G)
kron=lambda a:reduce(np.kron,a)
op=lambda inds: kron([inds.get(i,np.eye(4)) for i in range(4)])
A=np.zeros((256,256),complex)
for p in itertools.permutations(range(4)):
 s=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
 A+=s*op(dict(enumerate(G[j] for j in p)))
J=kron([G[0]]*4)
L=[sum(op({i:1j*G[a]@G[b]}) for i in range(4)) for a,b in itertools.combinations(range(4),2)]
cas=sum(l@l for l in L)
eig,U=np.linalg.eigh(cas)
S=U[:,eig<1e-8]
print('singlet dim',len(S.T), 'A inside', np.linalg.eigvalsh(S.conj().T@A@S))
Aj=S.conj().T@A@S; Jj=S.conj().T@J@S
v,Q=np.linalg.eigh(Jj)
Pe=S@Q[:,v>0]; Po=S@Q[:,v<0]
print('parity dims',Pe.shape,Po.shape,'A²',np.linalg.eigvalsh(Pe.conj().T@A@A@Pe))

from scipy.optimize import minimize
# scalar pair Hamiltonians and exact singlet projector
C=[sum(op({i:g,j:g}) for g in G) for i,j in itertools.combinations(range(4),2)]
P0=np.eye(256,dtype=np.int64); ca=np.rint(cas.real).astype(np.int64)
ss=1
for l in [12,16,32,36,48]:
 P0=P0@(l*np.eye(256,dtype=np.int64)-ca);ss*=l
assert np.count_nonzero(ca@P0)==0 and np.count_nonzero(P0@P0-ss*P0)==0
assert np.trace(P0)==10*ss
JJ=np.rint(J.real).astype(np.int64)
assert np.trace(P0@JJ)==0
AA=np.rint(A.real).astype(np.int64); A2=AA@AA
assert np.count_nonzero(A2@(A2-192*np.eye(256,dtype=np.int64))@P0)==0
assert np.trace(A2@P0)==4*192*ss
assert np.count_nonzero(JJ@AA+AA@JJ)==0
for c in C:
 cc=np.rint(c.real).astype(np.int64)
 assert np.count_nonzero(cc@P0-P0@cc)==0
 assert np.count_nonzero(cc@JJ-JJ@cc)==0
 assert np.trace(P0@cc)==0 and np.trace(P0@JJ@cc)==0
def pivots(M,p):
 M=M.copy()%p; out=[]; row=0
 for col in range(M.shape[1]):
  hits=np.flatnonzero(M[row:,col])
  if not len(hits):continue
  k=row+hits[0];M[[row,k]]=M[[k,row]]; M[row]=M[row]*pow(int(M[row,col]),-1,p)%p
  M[:,col] # stable
  inds=np.arange(len(M))!=row
  M[inds]=(M[inds]-M[inds,col,None]*M[row])%p
  out.append(col);row+=1
  if row==len(M):break
 return out,M
def restrict(P,ms,p):
 cols,_=pivots(P,p); V=P[:,cols]%p; rows,_=pivots(V.T,p)
 W=V[rows];_,R=pivots(np.hstack([W,np.eye(len(cols),dtype=np.int64)]),p); Winv=R[:,len(cols):]
 return [Winv@(m@V)[rows]%p for m in ms]
def modrank(ms,p):
 bs=[]; basis={};queue=[]
 def add(A):
  a=A.ravel().copy()%p
  for j,b in basis.items():a=(a-a[j]*b)%p
  idx=np.flatnonzero(a)
  if len(idx):
   j=int(idx[0]);a=a*pow(int(a[j]),-1,p)%p
   basis[j]=a;queue.append(a.reshape(A.shape))
 for m in ms:add(m)
 while queue:
  a=queue.pop()
  for m in ms:add(a@m-m@a)
 return len(basis)
cr=[np.rint(c.real).astype(np.int64) for c in C]
ranks={}
for p in [257,509]:
 ranks[p]=modrank(restrict(P0,cr,p),p)
 assert ranks[p]==48

mr=restrict(P0,cr,257)
graph_ranks={}
for n in range(1,7):
 vals={}
 for inds in itertools.combinations(range(6),n):
  rr=modrank([mr[i] for i in inds],257);vals[rr]=vals.get(rr,0)+1
 graph_ranks[n]=vals
print('graph ranks',graph_ranks)
print('ranks',ranks)

# Pair singlet and numerical finite pulse compilation
Cpair=sum(np.kron(g,g) for g in G)
cp,up=np.linalg.eigh(Cpair)
assert np.count_nonzero(np.isclose(cp,-4))==1
assert np.allclose(np.unique(cp.round(8)),[-4,-2,0,2,4])
start=kron([up[:,0],up[:,0]])
start=S.conj().T@start
A0=S.conj().T@A@S; J0=S.conj().T@J@S
Q=A0@A0/192
assert np.allclose(Q@Q,Q)
mats=[S.conj().T@c@S for c in C]
evs=[np.linalg.eigh(m) for m in mats]
rng=np.random.default_rng(33)
def optimize(seq,initial,target,iters,mode='projector'):
 # initial vector/matrix (columns); target projector, or target two-column isometry.
 def evaluate(t):
  v=initial.copy(); fs=[v]; us=[]
  for g,ang in zip(seq,t):
   e,b=evs[g]; u=(b*np.exp(-1j*ang*e))@b.conj().T
   us.append(u);v=u@v;fs.append(v)
  if mode=='projector':
   score=np.vdot(v,target@v).real
   z=target@v
  else:
   ov=np.vdot(target,v)/initial.shape[1];score=abs(ov)**2
   z=ov*target/initial.shape[1]
  grad=np.zeros(len(t))
  for l in reversed(range(len(t))):
   grad[l]=2*np.vdot(z,-1j*mats[seq[l]]@fs[l+1]).real
   z=us[l].conj().T@z
  return 1-score,-grad
 best=None
 for trial in range(5):
  t0=rng.normal(0,.5,len(seq))
  res=minimize(evaluate,t0,jac=True,method='L-BFGS-B',options={'maxiter':iters,'ftol':1e-15,'gtol':1e-11})
  if best is None or res.fun<best.fun: best=res
  if best.fun<1e-12:break
 v=initial.copy()
 for g,ang in zip(seq,best.x):
  e,b=evs[g]; v=(b*np.exp(-1j*ang*e))@b.conj().T@v
 return best,v
seq1=list(range(6))*4
res1,psi=optimize(seq1,start,Q,500)
print('prep loss',res1.fun,'parity',np.vdot(psi,J0@psi))
psi=Q@psi;psi/=np.linalg.norm(psi) # ideal target from nearby prepared state
odd=A0@psi/(8*np.sqrt(3))
k0=S.conj().T@op({0:K})@S
assert np.allclose(k0@k0,np.eye(10))
assert np.allclose(k0@J0,-J0@k0)
# match parity sectors to state and K image with a common phase
seq2=list(range(6))*10
ini=np.column_stack([psi,odd]); tar=np.column_stack([start,k0@start])
res2,ww=optimize(seq2,ini,tar,1000,'overlap')
print('write control loss',res2.fun, 'res',np.linalg.norm(ww-np.vdot(tar,ww)/2*tar))
# prepare and write clock and invert on actual compiled states.
def compiled(seq,angles):
 R=np.eye(10,dtype=complex)
 for g,ang in zip(seq,angles):
  e,b=evs[g]; R=(b*np.exp(-1j*ang*e))@b.conj().T@R
 return R
R=compiled(seq1,res1.x); W=compiled(seq2,res2.x)
clockX=np.roll(np.eye(3),1,axis=0)
Jc=np.eye(3)[[0,2,1]]
write=np.kron((np.eye(10)+k0)/2,clockX)+np.kron((np.eye(10)-k0)/2,clockX.T)
assert np.allclose(write@np.kron(J0,Jc),np.kron(J0,Jc)@write)
assert np.linalg.norm(np.linalg.matrix_power(write,3)-np.eye(30))<1e-12
write=np.kron(W.conj().T,np.eye(3))@write@np.kron(W,np.eye(3))
record=(write@np.kron(R@start,np.eye(3)[0])).reshape(10,3)
proj_plus=(Q+A0/(8*np.sqrt(3)))/2
proj_minus=(Q-A0/(8*np.sqrt(3)))/2
success=np.linalg.norm(proj_plus@record[:,1])**2+np.linalg.norm(proj_minus@record[:,2])**2
print('correct record',success,'branch weights',[float(np.linalg.norm(record[:,i])**2) for i in range(3)])
assert success>1-1e-8

# Cooling obstruction from native independent Clifford chord pointers
def product_overlap(x):
 rho=kron([(np.eye(4)+sum(a*g for a,g in zip(xx,G)))/4 for xx in x])
 e=np.linalg.eigvalsh(Pe.conj().T@rho@Pe);o=np.linalg.eigvalsh(Po.conj().T@rho@Po)
 p0=float(sum(e)+sum(o))
 raw=float(np.trace(A@A@S@S.conj().T@rho).real/192)
 assert abs(p0-5/128)<1e-12 and abs(raw-1/64)<1e-12
 return {'singlet':p0,'raw_extreme':raw,'ky_fan_optimum':float(sum(e[-2:])+sum(o[-2:])),
 'parity_positive_block_eigenvalues':e.tolist(),'parity_negative_block_eigenvalues':o.tolist()}
u=(1+np.sqrt(5))/4
xx=np.linalg.cholesky((1-u)*np.eye(4)+u*np.ones((4,4)))
chord_limits={'nearest_tetrahedron':product_overlap(xx),'orthonormal':product_overlap(np.eye(4))}
for _ in range(12):
 zz=rng.normal(size=(4,4));zz/=np.linalg.norm(zz,axis=1)[:,None];product_overlap(zz)
import json
print(json.dumps({'chord_limits':chord_limits,'mod_ranks':ranks,'graph_ranks':graph_ranks,'prep_loss':float(res1.fun),'write_control_loss':float(res2.fun),
'correct_joint_record':float(success),'preparation_sequence':seq1,'preparation_angles':res1.x.tolist(),'write_sequence':seq2,'write_angles':res2.x.tolist(),'singlet_projector_scale':ss,'preparation_pulses':len(seq1),'write_and_uncompute_pulses':2*len(seq2)+1},indent=2))

