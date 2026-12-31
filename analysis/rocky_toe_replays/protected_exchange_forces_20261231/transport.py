"""Local fermionic transition-rank certificate for continuously protected whole-payload transport."""
import itertools as it,json
import numpy as np
from scipy.linalg import svd
def act(state,kill,make):
 s=list(state);sign=1
 for i in kill:
  if i not in s:return None
  k=s.index(i);sign*=(-1)**k;s.pop(k)
 for i in make:
  if i in s:return None
  k=sum(j<i for j in s);sign*=(-1)**k;s.insert(k,i)
 return tuple(s),sign
st={n:list(it.combinations(range(9),n)) for n in (2,3,4)}
idx={n:{s:i for i,s in enumerate(st[n])} for n in st}
C=np.zeros((84,4),int)
pts=list(it.product(range(3),repeat=2))
for d,v in enumerate([(1,k)for k in range(3)]+[(0,1)]):
 u=set(pts)
 while u:
  a=min(u);line=[((a[0]+t*v[0])%3,(a[1]+t*v[1])%3)for t in range(3)]
  z=[pts.index(p)for p in line];C[idx[3][tuple(sorted(z))],d]=(-1)**sum(x>y for x,y in it.combinations(z,2));u.difference_update(line)
def matrix(n,m,kill,make):
 a=np.zeros((len(st[m]),len(st[n])),int)
 for j,s in enumerate(st[n]):
  o=act(s,kill,make)
  if o:a[idx[m][o[0]],j]=o[1]
 return a
D={2:np.hstack([matrix(3,2,[i],[])@C for i in range(9)]),4:np.hstack([matrix(3,4,[],[i])@C for i in range(9)])}
assert np.array_equal(D[2].T@D[2],np.eye(36,dtype=int))
assert np.array_equal(D[4].T@D[4],2*np.eye(36,dtype=int))
def rankmod(a,p):
 a=a.copy()%p;r=0
 for c in range(a.shape[1]):
  k=np.flatnonzero(a[r:,c])
  if len(k)==0:continue
  k=k[0]+r;a[[r,k]]=a[[k,r]];a[r]=a[r]*pow(int(a[r,c]),-1,p)%p
  a[r+1:]=(a[r+1:]-a[r+1:,c,None]*a[r])%p;r+=1
  if r==a.shape[0]:break
 return r
results=[]
for n in (2,4):
 # transition from neutral into charged; row index 4*tag+direction.
 ops=[]
 for degree in (1,3):
  a=(degree+3-n)//2;b=degree-a
  for kill in it.combinations(range(9),a):
   for make in it.combinations(range(9),b):
    M=matrix(3,n,kill,make)
    ops.append((D[n].T@M@C).ravel())
  V=np.array(ops).T
  r=rankmod(V,257);r2=rankmod(V,509)
  assert r==r2
  # exact target map subspace of logical label changes; any matrix unit?
  _,s,_=svd(V.astype(float),full_matrices=False)
  nr=int(sum(s>1e-8));assert nr==r
  if degree==1:
   check=V.reshape(36,4,-1);assert all(not np.any(check[i,j,:]) for i in range(36) for j in range(4) if i%4!=j)
  results.append(dict(charged_count=n,max_odd_degree=degree,monomials=len(ops),rank_mod257=r,rank_mod509=r2,numerical_rank=nr,full_transition_dimension=144))
  if degree==3:
   # solve desired exchange matrix product: arbitrary map? rank deficient perhaps identify residual.
   print_debug=False
   U,s,_=svd(V.astype(float),full_matrices=False)
   resid=np.linalg.norm(np.eye(144)-U[:,:r]@U[:,:r].T,axis=0)
   results[-1]['reachable_individual_matrix_units']=int(sum(resid<1e-9))
   results[-1]['maximum_matrix_unit_residual']=float(max(resid))
joint=[];joint_f=[];terms=[]
for deg in (1,3,5):
 a=(deg+1)//2;b=(deg-1)//2
 for kill in it.combinations(range(9),a):
  for make in it.combinations(range(9),b):
   h=matrix(3,2,kill,make);p=matrix(4,3,kill,make)
   joint.append(np.concatenate([(D[2].T@h@C).ravel(),(C.T@p@D[4]).ravel()]));terms.append((kill,make))
 V=np.array(joint).T
 r=rankmod(V,257);r2=rankmod(V,509)
 print_debug=False
 U,s,_=svd(V.astype(float),full_matrices=False)
 nr=int(sum(s>1e-8));assert nr==r==r2
 resid=np.linalg.norm(np.eye(288)-U[:,:r]@U[:,:r].T,axis=0)
 joint_f.append(dict(max_degree=deg,monomials=len(joint),joint_rank=r,independent_matrix_units=int(sum(resid<1e-9)),max_residual=float(max(resid))))
 if deg==3:
  # Exact anticommutator relation: H_i+P_i is scalar for each tag.
  H=V[:144].reshape(9,4,4,-1);P=V[144:].reshape(4,9,4,-1).transpose(1,0,2,3)
  Z=H+P
  assert all(np.all(Z[:,i,j,:]==(Z[:,0,0,:] if i==j else 0)) for i in range(4) for j in range(4))
  joint_f[-1]['exact_scalar_anticommutator_identities']=int(9*16*V.shape[1])
 if r==288:break
# Synthesize two independently selected, normalized local transition maps.
# Hole direction0 from neutral direction1, and hole direction2 from neutral direction3.
targets=np.zeros((288,2));targets[0*4+1,0]=np.sqrt(3);targets[2*4+3,1]=np.sqrt(3)
coef=np.linalg.lstsq(V.astype(float),targets,rcond=None)[0]
assert np.max(abs(V@coef-targets))<1e-10
# Compression of A_L⊗A_R† with known fermion parity and unit electric shift:
# incoming neutral d=1 at left and hole d=2 at right -> hole d=0 left, neutral d=3 right.
# Also independently select pure interstitial transitions; pair creation is a mixed product.
targetP=np.zeros(288);targetP[144+3*36+2]=np.sqrt(6)
cP=np.linalg.lstsq(V.astype(float),targetP,rcond=None)[0]
assert np.max(abs(V@cP-targetP))<1e-10
synth=dict(max_residual=float(max(np.max(abs(V@coef-targets)),np.max(abs(V@cP-targetP)))),coefficient_l1=[float(sum(abs(coef[:,i]))) for i in range(2)]+[float(sum(abs(cP)))])
# Exact projected pair / swap on neutral, hole and particle 76-dimensional direct sum.
# Use compressed independent local transitions to simulate always-on two-cell comparator.
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
Cdim=4;dim=76
def op(v):
 # ordered hole (36),neutral (4),particle (36)
 M=np.zeros((dim,dim));M[:36,36:40]=v[:144].reshape(36,4)/np.sqrt(3)
 M[36:40,40:]=v[144:].reshape(4,36)/np.sqrt(6)
 return sp.csr_matrix(M)
A=op(targets[:,0]);B=op(targets[:,1]);P=op(targetP)
parity=sp.diags([1]*36+[-1]*4+[1]*36,dtype=float)
# A on left, B† on right: multiplication of graded tensor factors has
# parity at left; total electric field determined by charge.
hop=sp.kron(A@parity,B.T);pair=sp.kron(A@parity,P.T)
H=hop+hop.T+pair+pair.T
q=np.array([-1]*36+[0]*4+[1]*36)
n=q[:,None]+q[None,:]
rr,cc=(H!=0).nonzero();assert np.all(n.ravel()[rr]==n.ravel()[cc])
# Every matrix element changes oriented link E by -delta n_right.
E=-np.broadcast_to(q[None,:],(dim,dim)).ravel()
assert np.all(abs(E[rr]-E[cc])==1)
# Distinct input/output computational columns: exact two-state dynamics.
hs=37*dim+2;he=0*dim+39
ps=37*dim+39;pe=0*dim+42
w=[]
for source,target in [(hs,he),(ps,pe)]:
 x=np.zeros(dim*dim,complex);x[source]=1
 y=expm_multiply(-1j*np.pi/2*H,x)
 # pair and hop share A but act on different charge sectors.
 assert abs(y[target])>1-1e-12
 w.append(float(abs(y[target])**2))
synth.update(gauge_hop_matrix_entries=len(rr),unit_transfer_probabilities=w)
# Real physical CAR model without exact projection of interactions:
# retain all occupation partitions of total N and penalize every non-native
# local subspace. Evaluate two-particle-number sectors on finite cells.
for n in (0,1,5,6):
 st[n]=list(it.combinations(range(9),n));idx[n]={s:i for i,s in enumerate(st[n])}
def local_action(co,n):
 a=np.zeros((len(st[n-1]),len(st[n])))
 for (kill,make),c in zip(terms,co):
  if abs(c)>1e-13:a+=c*matrix(n,n-1,kill,make)
 return sp.csr_matrix(a)
cs=[coef[:,0],coef[:,1],cP];L={n:[local_action(co,n) for co in cs] for n in range(1,7)}
basis={2:D[2].astype(float),3:C/np.sqrt(3),4:D[4]/np.sqrt(2)}
phys=[]
for N in (5,6):
 dims=[len(st[n])*len(st[N-n]) for n in range(N+1)]
 starts=np.cumsum([0]+dims);Hblocks=[[None]*(N+1) for _ in range(N+1)]
 for n in range(1,N+1):
  Hblocks[n-1][n]=(-1)**n*sp.kron(L[n][0],(L[N-n+1][1]+L[N-n+1][2]).T)
 for n in range(N+1):Hblocks[n][n]=sp.csr_matrix((dims[n],dims[n]))
 T=sp.bmat(Hblocks,format='csr');H=T+T.T
 # parent penalty one local projector violation at each endpoint
 pg=[];gp=[]
 for n in range(N+1):
  I=sp.eye(len(st[n]));J=sp.eye(len(st[N-n]))
  X=sp.csr_matrix(basis[n]) if n in basis else sp.csr_matrix((len(st[n]),0))
  Y=sp.csr_matrix(basis[N-n]) if N-n in basis else sp.csr_matrix((len(st[N-n]),0))
  pg.append(sp.kron(I-X@X.T,J)+sp.kron(I,J-Y@Y.T));gp.append(sp.kron(X@X.T,Y@Y.T))
 Pbad=sp.block_diag(pg,format='csr');Good=sp.block_diag(gp,format='csr')
 x=np.zeros(starts[-1],complex);y=x.copy()
 x[starts[3]:starts[4]]=np.kron(basis[3][:,1],basis[N-3][:,2 if N==5 else 3])
 y[starts[2]:starts[3]]=np.kron(basis[2][:,0],basis[N-2][:,3 if N==5 else 2])
 assert np.max(abs(Good@H@x+y))<1e-10
 for gap in (10,40,160):
  v=expm_multiply(-1j*np.pi/2*(gap*Pbad+H),x)
  phys.append(dict(N=N,dimension=int(starts[-1]),parent_gap=gap,target_probability=float(abs(np.vdot(y,v))**2),off_native_probability=float(1-np.vdot(v,Good@v).real)))
print(json.dumps({'transition_rank':results,'joint':joint_f,'synthesis':synth,'finite_parent':phys},indent=2))
