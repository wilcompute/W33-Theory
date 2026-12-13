"""Native graph many-clock obstruction and an exact flat, nonlocal repair."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_covariant_simplex_spectrum.py').read_text(encoding='utf-8').split('\nI9=')[0])
from scipy.sparse import csr_matrix
from scipy.linalg import expm,expm_frechet
from collections import Counter
import sympy as sp,json
n=len(X);r,v=np.where(~fixed);w=perms[r,v]
A=csr_matrix((np.ones(len(v),dtype=np.int64),(v,w)),shape=(n,n))
A2=A@A
co=A2.tocoo();off=(co.row!=co.col)&(np.asarray(A[co.row,co.col]).ravel()==0)
distance2=int(np.sum(off)//2);assert distance2>0
adj=[set(A.indices[A.indptr[i]:A.indptr[i+1]]) for i in range(n)]
path=[0]
for j in range(5):
 opts=adj[path[-1]]-set(path)-set().union(*(adj[x] for x in path[:-1]))
 if not opts:break
 path.append(min(opts))
assert len(path)>=3
# Lapse Hamiltonians: H_N = (1/2)sum N p^2 +(1/4)sum w(Nv+Nw)(qv-qw)^2
# Edge commutator D_e=(p_v+p_w)(q_v-q_w).
def B(n,i,j):
 E=np.eye(n,dtype=np.int64);return np.outer(E[i]+E[j],E[i]-E[j])
# Symbolic three-vertex exact Poisson bracket witness.
q=sp.Matrix(sp.symbols('q:3'));p=sp.Matrix(sp.symbols('p:3'));N=sp.symbols('N:3');M=sp.symbols('M:3')
def H(N):return sum(N[i]*p[i]**2/2 for i in range(3))+sum((N[i]+N[j])*(q[i]-q[j])**2/4 for i,j in [(0,1),(1,2)])
def pb(x,y):return sp.expand(sum(sp.diff(x,a)*sp.diff(y,b)-sp.diff(x,b)*sp.diff(y,a) for a,b in zip(q,p)))
ans=sum((M[i]*N[j]-N[i]*M[j])*(p[i]+p[j])*(q[i]-q[j])/2 for i,j in [(0,1),(1,2)])
assert sp.expand(pb(H(N),H(M))-ans)==0
D01=(p[0]+p[1])*(q[0]-q[1]);D12=(p[1]+p[2])*(q[1]-q[2])
br=pb(D01,D12);b=B(3,0,1)@B(3,1,2)-B(3,1,2)@B(3,0,1)
assert sp.expand(br-(p.T*sp.Matrix(b)*q)[0])==0 and b[0,2]!=0
# Lie closure over F_1009, exact rank lower bound, compare known row-sum and trace upper bound.
def closure(n,edges):
 prime=1009;basis=[];piv={}
 def add(M):
  x=M.ravel().copy()%prime
  for k,v in piv.items():x=(x-x[k]*v)%prime
  nz=np.flatnonzero(x)
  if not len(nz):return
  k=int(nz[0]);x=x*pow(int(x[k]),-1,prime)%prime;piv[k]=x
  basis.append(x.reshape(n,n))
 for i,j in edges:add(B(n,i,j))
 u=0
 while u<len(basis):
  for j in range(u):add(basis[u]@basis[j]-basis[j]@basis[u])
  u+=1
 return len(basis)
ranks=[]
for m in range(2,9):
 r=closure(m,[(i,i+1) for i in range(m-1)])
 ranks.append(dict(vertices=m,generated_dimension_mod1009=r,upper_bound=m*(m-1)-1))
# Exact many-time repair via canonical transport U(T)=exp(sum T_i X_i).
# A_i=(partial_i U)U^-1; flat Maurer-Cartan connection, nonlocal.
m=len(path);I=np.eye(m);J=np.block([[np.zeros((m,m)),I],[-I,np.zeros((m,m))]])
Xs=[]
for i in range(m):
 V=np.zeros((m,m))
 for j in [i-1,i+1]:
  if 0<=j<m:
   x=I[i]-I[j];V+=np.outer(x,x)/2
 S=np.block([[V,np.zeros((m,m))],[np.zeros((m,m)),np.outer(I[i],I[i])]])
 Xs.append(J@S)
Xs=np.array(Xs)
def conn(t):
 Z=np.einsum('i,ijk->jk',t,Xs);U=expm(Z);Ui=expm(-Z)
 return np.array([expm_frechet(Z,X,compute_expm=False)@Ui for X in Xs])
T0=np.linspace(.5,1.,m);AA=conn(T0);eps=1e-5
der=np.array([(conn(T0+eps*I[i])-conn(T0-eps*I[i]))/(2*eps) for i in range(m)])
res=max(np.max(abs(der[i,j]-der[j,i]-(AA[i]@AA[j]-AA[j]@AA[i]))) for i in range(m) for j in range(m))
sym=max(np.max(abs(J@a+(a.T@J))) for a in AA);assert res<1e-9 and sym<1e-12
# Nonlocal blocks in A0 for distant sites on path, compare bare X0.
strength=[]
for j in range(m):
 ix=[j,j+m];strength.append(float(np.linalg.norm(AA[0][ix,:])+np.linalg.norm(AA[0][:,ix])))
assert strength[-1]>1e-10
out=dict(native_graph_vertices=n,nearest_edges=int(A.nnz//2),nonadjacent_distance2_pairs=distance2,induced_path=list(map(int,path)),
 lapse_bracket=str(ans),shift_commutator=str(br),shift_commutator_matrix=b.tolist(),path_lie_closure=ranks,
 flat_repair_Maurer_Cartan_residual=float(res),flat_repair_symplectic_residual=float(sym),clock0_coupling_by_path_site=strength,
 scope='Exact Poisson bracket for fixed-graph scalar lapse ansatz, not full ADM; naive nearest-edge shifts fail to close. Flat many-clock parametrization restores first-class constraints by conjugated generally nonlocal Hamiltonians, but is pure parametrization, not emergent gravity. Modular path closure is lower bound unless matches stated upper bound.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_many_clock_closure.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
