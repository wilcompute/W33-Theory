"""Autonomous Gauss parent and finite quaternion link dynamics, including raw anisotropy."""
import math,json,numpy as np
from itertools import product
from scipy.sparse import csr_matrix,eye,kron,diags
from scipy.sparse.linalg import eigsh,expm_multiply
def qm(a,b):
 if a==0:return 1,b
 if b==0:return 1,a
 if a==b:return -1,0
 c=6-a-b
 return (1 if (a,b,c) in [(1,2,3),(2,3,1),(3,1,2)] else -1),c
def mulword(p):
 sg=1;x=0
 for i in p:s,x=qm(x,i);sg*=s
 return sg if x==0 else 0
def qmat(a,left):
 M=np.zeros((4,4))
 for b in range(4):
  s,c=qm(a,b) if left else qm(b,a);M[c,b]=s
 R=np.zeros((5,5),complex);R[1:,1:]=(1j if left else -1j)*M/2
 return R
L=[qmat(a,True) for a in range(1,4)];R=[qmat(a,False) for a in range(1,4)]
assert max(np.linalg.norm(a@b-b@a) for a in L for b in R)<1e-12
n=diags([0,1,1,1,1],format='csr');I=eye(5,format='csr')
def embed(A,l):
 X=csr_matrix([[1.]])
 for j in range(4):X=kron(X,csr_matrix(A) if j==l else I).tocsr()
 return X
NS=[embed(n,j) for j in range(4)];NG=sum(NS);Id=eye(625,format='csr')
G=[]
for v in range(4):
 a=(v-1)%4;b=v
 both=NS[a]@NS[b];one=NS[a]+NS[b]-2*both
 S=sum((embed(R[k],a)+embed(L[k],b))@(embed(R[k],a)+embed(L[k],b)) for k in range(3))
 G.append(one+(4/9)*both@S)
HG=sum(G).tocsr()
assert all(np.linalg.norm((a@b-b@a).data)<1e-12 for a in G for b in G)
# Exact two-dimensional Gauss space: all vacuum or all occupied closed fundamental loop.
vac=np.zeros(625);vac[0]=1;loop=np.zeros(625)
terms=[]
for x in product(range(4),repeat=4):
 s=mulword(x)
 if not s:continue
 terms.append((x,s));idx=0
 for a in x:idx=5*idx+a+1
 loop[idx]=s/8
assert len(terms)==64 and abs(np.linalg.norm(loop)-1)<1e-12
V=np.column_stack((vac,loop));assert np.linalg.norm(HG@V)<1e-12
ge=np.linalg.eigvalsh(HG.toarray());assert sum(abs(ge)<1e-10)==2
assert ge[2]>=8/9-1e-12
def wilson(v):
 Q=[]
 for a in range(4):
  z=np.zeros((5,5));z[a+1,0]=z[0,a+1]=v[a];Q.append(csr_matrix(z))
 X=csr_matrix((625,625))
 for p,s in terms:
  k=csr_matrix([[1.]])
  for a in p:k=kron(k,Q[a]).tocsr()
  X+=s*k
 return X
def one(m):
 vs=np.full(4,.5) if m is None else np.sqrt(np.array([1+3*(-1/3)**m]+[1-(-1/3)**m]*3)/4)
 W=wilson(vs);C=V.T@(W@V);leak=np.linalg.norm(W@V-V@C,2)
 a,b=vs[:2];alpha=((a+3*b)**4+3*(a-b)**4)/32
 assert abs(C[0,1]-alpha)<1e-12
 # gauge leakage from vacuum analytically.
 rr=0 if m is None else (-1/3)**m
 leakv=math.sqrt(max(0,(1+3*rr**4)/4-alpha*alpha))
 assert abs(np.linalg.norm(W@vac-alpha*loop)-leakv)<1e-10
 eps=.2;K=1.;mu=4.
 H=(3*eps*NG+K*(Id-W)+mu*HG).tocsr()
 # exact W_ideal gauge invariant, raw finite-m generally not.
 comm=np.linalg.norm((W@HG-HG@W).data)
 if m is None:assert comm<1e-12
 ev,vec=eigsh(H,k=3,which='SA',v0=np.linspace(1,2,625));j=np.argsort(ev);ev=ev[j];vec=vec[:,j]
 pred=np.linalg.eigvalsh(V.T@(H@V))
 y=expm_multiply(-2j*H,vac);viol=float(np.linalg.norm(y-V@(V.T@y))**2)
 return dict(m=m,raw_coordinate_strengths=vs.tolist(),analytic_projected_loop_amplitude=alpha,raw_Gauss_leakage_norm=float(leak),raw_vacuum_leakage_norm=leakv,raw_Gauss_commutator_norm=float(comm),exact_Gauss_projected_spectrum=pred.tolist(),finite_penalty_low_eigenvalues=ev.tolist(),ground_Gauss_violation=float(1-np.linalg.norm(V.T@vec[:,0])**2),t2_Gauss_violation=viol)
out=dict(physical_Gauss_dimension=2,Gauss_parent_gap=float(ge[2]),ambient_link_register_dimension=625,plaquette= [one(m) for m in [2,4,6,8,None]])
print(json.dumps(out,indent=2));open('plaquette.json','w').write(json.dumps(out,indent=2)+'\n')
