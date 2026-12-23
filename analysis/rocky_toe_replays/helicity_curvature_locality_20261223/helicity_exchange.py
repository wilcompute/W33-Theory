"""All-rank local helicity filter and staggered curl bracket (symmetric tensor carrier)."""
import numpy as np, json, math,itertools
from fractions import Fraction as F
def basis(s):
 return [(a,b,s-a-b) for a in range(s+1) for b in range(s+1-a)]
def eps(i,j,k):
 if len({i,j,k})<3:return 0
 return 1 if (i,j,k) in [(0,1,2),(1,2,0),(2,0,1)] else -1
def mats(s):
 B=basis(s);ix={b:i for i,b in enumerate(B)};n=len(B)
 J=np.zeros((3,n,n),complex)
 for i,j,k in itertools.product(range(3),repeat=3):
  e=eps(i,j,k)
  if not e:continue
  for col,b in enumerate(B):
   if b[k]==0:continue
   v=list(b);v[k]-=1;v[j]+=1
   J[i,ix[tuple(v)],col]+=-1j*e*math.sqrt(b[k]*(b[j]+1))
 assert np.max(np.abs(J-J.conj().swapaxes(1,2)))<1e-13
 assert np.max(np.abs(J[0]@J[1]-J[1]@J[0]-1j*J[2]))<1e-11
 return B,J
def filter_matrix(C,s,p2):
 n=C.shape[0];I=np.eye(n);X=C.copy();D=C@C
 norm=F(1)
 for m in range(1,s):X=X@(D-(m*m/(s*s))*p2*I);norm*=F(s*s-m*m,s*s)
 return X/float(norm)
def transverse_tensor(B,s,p):
 p=p/np.linalg.norm(p);a=np.eye(3)[np.argmin(np.abs(p))];u=np.cross(p,a);u/=np.linalg.norm(u);v=np.cross(p,u)
 V=[]
 for h in [1,-1]:
  e=(u+1j*h*v)/np.sqrt(2)
  V.append(np.array([math.sqrt(math.factorial(s)/math.prod(math.factorial(k) for k in b))*math.prod(e[i]**b[i] for i in range(3)) for b in B]))
 P=sum(np.outer(v,v.conj()) for v in V);return P
def uncentered(B,p,k,X):
 # E components parity n_i; B complementary parity because curl is pseudo.
 e=np.exp(.5j*np.array(B)@k);b=e*np.exp(.5j*sum(k))
 return e[:,None]*X*b.conj()[None,:]
rng=np.random.default_rng(63);rows=[]
for s in range(1,8):
 B,J=mats(s);n=len(B);err=0;parity=0;projector=0;checks=0
 for _ in range(180):
  k=rng.uniform(-np.pi,np.pi,3);p=2*np.sin(k/2);p2=p@p;C=np.einsum('a,aij->ij',p,J)/s
  # normalize polynomial to avoid high-degree conditioning
  X=filter_matrix(C/np.sqrt(p2),s,1.)
  P=transverse_tensor(B,s,p)
  projector=max(projector,float(np.max(np.abs(X@X-P))))
  err=max(err,float(np.max(np.abs(X-C@P/np.sqrt(p2)))))
  assert np.trace(P).real>1.999999
  K=uncentered(B,p,k,X)
  for axis in range(3):
   kk=k.copy();kk[axis]+=2*np.pi;pp=2*np.sin(kk/2)
   Y=filter_matrix(np.einsum('a,aij->ij',pp,J)/s/np.sqrt(pp@pp),s,1.)
   parity=max(parity,float(np.max(np.abs(K-uncentered(B,pp,kk,Y)))))
  checks+=1
 assert max(err,projector,parity)<1e-8
 # polynomial on axis, exact normalization at m/s and degree.
 norm=F(1)
 for m in range(1,s):norm*=F(s*s-m*m,s*s)
 values=[]
 for m in range(-s,s+1):
  q=F(m,s);v=q
  for j in range(1,s):v*=q*q-F(j*j,s*s)
  v/=norm;assert v==(1 if m==s else -1 if m==-s else 0);values.append(str(v))
 rows.append({'spin':s,'symmetric_tensor_components':n,'local_bracket_degree':2*s-1,'axis_normalization':str(norm),'axis_filtered_eigenvalues':values,'projector_residual':projector,'helicity_residual':err,'staggered_periodicity_residual':parity,'momentum_checks':checks,'local_energy_gap_scaling_exponent':2*s-1})
print(json.dumps({'rows':rows,'scope':'free constrained helicity exchange; no interacting higher-spin field or nonlinear gravity claim'},indent=2))
