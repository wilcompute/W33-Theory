"""Odd-cylinder projective LSM with genuine local spin-singlet pair transfer."""
import numpy as np,itertools as it,json
from scipy.sparse import csr_matrix,eye,diags,kron
from scipy.linalg import eigh
N=10;n=1<<N;q0=(-9,-5,-1,7,8);q=np.repeat(q0,2)
def make(j,N):
 n=1<<N;cols=[x for x in range(n) if x>>j&1];rows=[x^(1<<j) for x in cols]
 return csr_matrix(([(-1)**((x&((1<<j)-1)).bit_count()) for x in cols],(rows,cols)),shape=(n,n),dtype=float)
c=[make(j,N) for j in range(N)];d=[x.T for x in c];I=eye(n,format='csr')
p=[d[2*i]@d[2*i+1] for i in range(5)]
B=lambda i,j:d[2*i]@d[2*j+1]-d[2*i+1]@d[2*j]
F=lambda i,j:d[2*i]@c[2*j]+d[2*i+1]@c[2*j+1]
T=[B(0,1)@p[3],p[4]@F(0,3),B(0,3)@p[2].T,B(0,2)@p[1].T,B(1,3)@p[2]]
E=[x+x.T for x in T];H4=-sum(E[1:],E[0]);n4=d[8]@c[8]+d[9]@c[9]-I;H6=n4@E[0]
charge=np.array([sum(q[j] for j in range(N) if x>>j&1) for x in range(n)]);Q=diags(charge.astype(float))
Splus=sum((d[2*i]@c[2*i+1] for i in range(5)),csr_matrix((n,n)))
Sz=np.array([sum((1 if j%2==0 else -1)/2 for j in range(N) if x>>j&1) for x in range(n)])
S2=Splus.T@Splus+diags(Sz*(Sz+1));par=diags([float((-1)**i.bit_count()) for i in range(n)])
H=H4+H6/2+40*(Q@Q+S2)
neutral=np.where(charge==0)[0];w,u=eigh(H[neutral,:][:,neutral].toarray());E0=float(w[0]);gap=float(w[1]-w[0]);psi=np.zeros(n);psi[neutral]=u[:,0]
gaplo=1010/1081;assert gap>gaplo and abs(E0+2.521459251)<1e-8
import sympy as sy
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lobpcg,cg
# pure onsite quartic doublet
Hq=H4+40*(Q@Q+S2)
w,u=eigh(Hq[neutral,:][:,neutral].toarray());assert abs(w[0]+2)<1e-12 and abs(w[1]+2)<1e-12
assert w[2]-w[0]>1.267
U0=np.zeros((n,2));U0[neutral,:]=u[:,:2]
G0=sy.diag(1,2,2,2,2,1);A0=sy.Matrix([[0,-2,-2,0,0,0],[-1,0,1,-1,0,0],[-1,1,0,0,1,0],[0,-1,0,0,1,1],[0,0,1,1,0,1],[0,0,0,2,2,0]])
P0=sy.Matrix.hstack(*(A0+2*sy.eye(6)).nullspace())
occ=[(0,0,0,0,0),(0,1,2,1,0),(1,1,0,2,0),(1,1,2,0,2),(2,1,0,1,2),(2,2,2,2,2)]
def proj(j):
 D=sy.diag(*[x[j]-1 for x in occ]);return (P0.T*G0*P0).inv()*P0.T*G0*D*P0
X=proj(0);Y=proj(1)-X/2
assert X*Y+Y*X==sy.zeros(2) and X*X==sy.Rational(2,9)*sy.eye(2) and Y*Y==sy.Rational(1,18)*sy.eye(2)
eff=sy.kronecker_product(X,X)+4*sy.kronecker_product(Y,Y)
assert eff.eigenvals()=={-sy.Rational(4,9):1,0:2,sy.Rational(4,9):1}
d0=3-np.sqrt(3)
assert 4/9-100*.002/(d0-20*.002)>.25
# Resolve each added or removed local charged state into exact local spectral data.
# On an Lx,Ly>=4 square torus a nearest bond touches 6 plaquettes.
from scipy.linalg import svd
from itertools import product
from scipy.sparse.linalg import eigsh
spectra={}
def spectral(qtarget,sz2):
 key=(qtarget,sz2)
 if key not in spectra:
  ids=np.where((charge==qtarget)&(np.rint(2*Sz).astype(int)==sz2))[0]
  ev,vec=eigh(Hq[ids,:][:,ids].toarray())
  spectra[key]=(ids,ev,vec)
 return spectra[key]
def specop(op,qtarget,sz2):
 ids,ev,vec=spectral(qtarget,sz2)
 r=vec.T@(op@U0)[ids,:]
 assert np.linalg.norm(r.T@r-U0.T@(op.T@op@U0))<1e-10
 return ev+2,r
sigma=[np.eye(2),np.array([[0,1],[1,0.]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
# Local SW projected coupling into one actual exterior fermion spin orbital (zero bare energy).
# The mirror is a Kramers doublet; PH exchanges its two charged virtual channels.
# Complete fourth-order degenerate perturbation theory in an actual local Wen environment.
# The environment Schmidt partner is dimension 2; projectors act on full atom.
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.sparse import block_diag
from collections import defaultdict
Xw=3/np.sqrt(2)*(U0.T@(d[0]@c[0]+d[1]@c[1]-I)@U0)
Yw=6/np.sqrt(2)*U0.T@(d[2]@c[2]+d[3]@c[3]-I-(d[0]@c[0]+d[1]@c[1]-I)/2)@U0
P=U0@U0.T;A=U0@Xw@U0.T;B=U0@Yw@U0.T
# environment uses transpose of physical frame matrices (not an arbitrary axis choice).
Bell=(U0/np.sqrt(2)).reshape(-1)
spin2=np.rint(2*Sz).astype(int)
idsmap=defaultdict(list)
for i in range(n):idsmap[(int(charge[i]),int(spin2[i]))].append(i)
g=10.;K=1.
def build(qtot,sz,ke):
 blocks=[];rblocks=[];states=[];low=[];qa=[];exocc=[];hblocks=[]
 for x in range(n):
  ids=np.array(idsmap[(qtot-int(charge[x]),sz-int(spin2[x]))],dtype=int)
  if not len(ids):continue
  qhere=qtot-int(charge[x]);szhere=sz-int(spin2[x])
  H0=g*(Hq[ids,:][:,ids].toarray()+2*np.eye(len(ids)))
  H0=np.kron(H0,np.eye(2))+(4*K+ke*qhere*qhere)*np.eye(2*len(ids))
  H0-=2*K*(np.kron(A[np.ix_(ids,ids)],Xw.T)+np.kron(B[np.ix_(ids,ids)],Yw.T))
  ev,u=eigh(H0);zero=abs(ev)<1e-8
  assert sum(zero)==int(qhere==0 and szhere==0)
  if sum(zero):
   v=Bell.reshape(n,2)[ids,:].reshape(-1);assert np.linalg.norm(H0@v)<1e-10
   low.append((len(states),v,x))
  ri=np.zeros_like(ev);ri[~zero]=1/ev[~zero]
  rblocks.append(csr_matrix((u*ri)@u.T));hblocks.append(csr_matrix(H0))
  states.extend([(i,x,e) for i in ids for e in range(2)])
  qa.extend([qhere]*len(H0));exocc.extend([x.bit_count()]*len(H0))
 ix={z:i for i,z in enumerate(states)}
 vr=[];vc=[];vs=[]
 for col,(a,x,e) in enumerate(states):
  for j in range(N):
   if ((a>>j)&1)==((x>>j)&1):continue
   y=a^(1<<j);z=x^(1<<j)
   assert charge[y]-charge[a]==(1-2*((a>>j)&1))*q[j] and charge[y]+charge[z]==qtot
   occ=a|(x<<N);sgn=(-1)**((occ&(((1<<(N+j))-1)^((1<<(j+1))-1))).bit_count())
   vr.append(ix[(y,z,e)]);vc.append(col);vs.append(sgn)
 V=coo_matrix((vs,(vr,vc)),shape=(len(states),len(states))).tocsr()
 H0=block_diag(hblocks,format='csr');R=block_diag(rblocks,format='csr')
 W=np.zeros((len(states),len(low)))
 for j,(i,v,x) in enumerate(low):W[i:i+len(v),j]=v
 assert np.linalg.norm(H0@W)<1e-9 and np.linalg.norm(W.T@W-np.eye(len(low)))<1e-10
 assert np.linalg.norm(V@W)>0 and np.linalg.norm(W.T@(V@W))<1e-12
 Z=V@W;U=R@Z
 D2=Z.T@U;C2=U.T@U;Y=V@U
 H4= -Y.T@(R@Y)+(D2@C2+C2@D2)/2
 assert np.linalg.norm(Z.T@(R@Y))<1e-10
 assert np.linalg.norm(D2-np.trace(D2)/len(low)*np.eye(len(low)))<1e-10
 return H0,R,V,W,D2,H4,np.array(qa),np.array(exocc),[x for i,v,x in low]
controls=[];spectrum=[]
for ke in [0.,10.,100.]:
 for qtot,sz in [(0,0),(1,1),(5,1),(7,1),(8,1),(9,1),(2,0)]:
  H0,R,V,W,D2,H4,qa,exocc,ext=build(qtot,sz,ke)
  ev,U=eigh(H4);d2=float(np.trace(D2)/len(D2));gap=ev[2]-ev[0] if len(ev)>2 else None
  spectrum.append(dict(ke=ke,Q=qtot,Sz2=sz,dimension=H0.shape[0],projected_dim=len(D2),second_order_scalar=-d2,fourth_order_spectrum=ev.tolist(),fourth_order_ground=float(ev[0]),third_level_gap=gap))
  if qtot!=0:continue
  # Inspect all fourth-order terms, including diagonal, off-diagonal minimal conversions, and other processes.
  diag=np.diag(H4);vac=ext.index(0)
  cvec=H4[:,vac].copy();cvec[vac]=0
  maxcoef=max(abs(cvec));minlevel=float(ev[0])
  # Compute exact projected local dynamics under full fourth-order matrix.
  probs=[]
  for tau in np.linspace(0,30,301):
   psi=U@(np.exp(-1j*(ev-ev[0])*tau/maxcoef)*U[vac,:])
   p4=sum(abs(psi[i])**2 for i,x in enumerate(ext) if x.bit_count()==4)
   probs.append(float(p4))
  # Actual eigenvalues with full H0+hV using low-energy perturbative initial subspace and LOBPCG.
  from scipy.sparse.linalg import lobpcg
  for h in [.1,1.,3.]:
   HH=H0+h*V
   v0=U[:,:6];init=W@v0-h*R@(V@(W@v0))
   pre=diags(1/(HH.diagonal()+10*h+1))
   ee,uu=lobpcg(HH,init,M=pre,largest=False,tol=1e-8,maxiter=250)
   s=np.argsort(ee);ee=ee[s];uu=uu[:,s];res=float(np.max(np.linalg.norm(HH@uu-uu*ee,axis=0)))
   psi=uu[:,0];controls.append(dict(ke=ke,h=h,dimension=H0.shape[0],projected_dim=len(D2),ground_energies=ee.tolist(),residual=res,predicted_energies=(-d2*h*h+h**4*ev[:6]).tolist(),ground_projection=float(np.linalg.norm(W.T@psi)**2),local_electric_variance=float(np.sum(abs(psi)**2*qa**2)),exterior_mean_particles=float(np.sum(abs(psi)**2*exocc)),vacuum_to_four_max_probability_full_fourth=max(probs),quartic_diagonal_spread=float(np.ptp(diag)),vacuum_conversion_norm=float(np.linalg.norm(cvec)),vacuum_max_conversion=float(maxcoef),quartic_spectrum=ev.tolist()))
   print('control',ke,h,ee[:3],res,max(probs),flush=True,file=__import__('sys').stderr)
print(json.dumps(dict(g=g,K=K,sector_spectra=spectrum,controls=controls,scope='complete physical local Wen Schmidt orbit plus ten exterior modes and optional exact single electric link, full perturbative H4 and actual ED low controls; no full Wilson slab'),indent=2))
