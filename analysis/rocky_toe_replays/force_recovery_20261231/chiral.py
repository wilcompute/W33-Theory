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
 blocks=[];rblocks=[];states=[];low=[];qa=[];exocc=[];hblocks=[];cache={}
 for x in range(n):
  ids=np.array(idsmap[(qtot-int(charge[x]),sz-int(spin2[x]))],dtype=int)
  if not len(ids):continue
  qhere=qtot-int(charge[x]);szhere=sz-int(spin2[x])
  key=(qhere,szhere)
  if key not in cache:
   H0=g*(Hq[ids,:][:,ids].toarray()+2*np.eye(len(ids)))
   H0=np.kron(H0,np.eye(2))+(4*K+ke*qhere*qhere)*np.eye(2*len(ids))
   H0-=2*K*(np.kron(A[np.ix_(ids,ids)],Xw.T)+np.kron(B[np.ix_(ids,ids)],Yw.T))
   ev,u=eigh(H0);zero=abs(ev)<1e-7
   assert sum(zero)==int(qhere==0 and szhere==0)
   ri=np.zeros_like(ev);ri[~zero]=1/ev[~zero]
   cache[key]=(csr_matrix(H0),csr_matrix((u*ri)@u.T),sum(zero))
  H0,rr,zero=cache[key]
  if zero:
   v=Bell.reshape(n,2)[ids,:].reshape(-1);assert np.linalg.norm(H0@v)<1e-8*max(1,K)
   low.append((len(states),v,x))
  rblocks.append(rr);hblocks.append(H0)
  states.extend([(i,x,e) for i in ids for e in range(2)])
  qa.extend([qhere]*H0.shape[0]);exocc.extend([x.bit_count()]*H0.shape[0])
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
 assert np.linalg.norm(H0@W)<1e-7*max(1,K) and np.linalg.norm(W.T@W-np.eye(len(low)))<1e-10
 assert np.linalg.norm(V@W)>0 and np.linalg.norm(W.T@(V@W))<1e-12
 Z=V@W;U=R@Z
 D2=Z.T@U;C2=U.T@U;Y=V@U
 H4= -Y.T@(R@Y)+(D2@C2+C2@D2)/2
 assert np.linalg.norm(Z.T@(R@Y))<1e-10
 assert np.linalg.norm(D2-np.trace(D2)/len(low)*np.eye(len(low)))<1e-10
 return H0,R,V,W,D2,H4,np.array(qa),np.array(exocc),[x for i,v,x in low]
# PH partner selection rule in the complete neutral projected Hamiltonian.
Cext=I
for j in range(N):Cext=Cext@(c[j]-d[j])
par=diags([(-1.)**x.bit_count() for x in range(n)])
Cext=par@Cext
assert np.max(abs((Cext@Cext+I).data),initial=0)<1e-12
controls=[]
for g,K,ke in [(10.,a,b) for a,b in ([(a,b) for a in [.01,.03,.1,.3,1.,3.,10.,30.,100.,300.,1000.] for b in [0.,10.,100.,1000.]]+[(a,b) for a in [.24,.26,.28,.285,.29,.295,.300,.305,.31,.32,.34,.36] for b in [1.,10.]]+[(a,b) for a in [.297,.299,.301,.303,.306,.308] for b in [0.,1.,10.]])]+[(0.,1.,0.),(.01,1.,0.),(.1,1.,0.)]:
  H0,R,V,W,D2,H4,qa,exocc,ext=build(0,0,ke)
  D=np.diag(H4);vac=ext.index(0);full=ext.index(1023)
  E,U=eigh(H4);M=Cext[ext,:][:,ext].toarray()
  assert np.linalg.norm(M@M+np.eye(len(ext)))<1e-12
  assert np.linalg.norm(M@H4@M.T-H4)<1e-12*max(1,np.linalg.norm(H4))
  assert abs(H4[full,vac])<1e-12*max(1,np.linalg.norm(H4))
  off=H4[:,vac].copy();off[vac]=0
  norm=max(abs(off));assert norm>0
  # Exact time-uniform transition bound using spectral overlaps, no fitted time.
  weights=abs(U[vac,:])**2
  fids=[];times=np.linspace(0,30,601)
  mask=np.array([x.bit_count()==4 for x in ext])
  pp=np.zeros((len(E),len(E)));pp[np.where(mask)[0],np.where(mask)[0]]=1
  # Gauge eigenbasis freedom within exact/near-exact Kramers pairs: group adjacent equal pair.
  groups=[];tol=max(1e-20,np.ptp(E)*1e-8)
  for i in range(len(E)):
   if groups and abs(E[i]-E[groups[-1][0]])<=tol:groups[-1].append(i)
   else:groups.append([i])
  assert all(len(z)%2==0 for z in groups)
  v=np.zeros(len(E));v[vac]=1
  projected=[U[:,z]@(U[:,z].T@v) for z in groups]
  # universal bound for actual numerical H4: use *all eigenvectors separately* also; grouped bound assumes exact Kramers pairs
  ub=min(1.,sum(np.linalg.norm(x[mask]) for x in projected)**2)
  ubsep=min(1.,sum(abs(U[vac,j])*np.linalg.norm(U[mask,j]) for j in range(len(E)))**2)
  psi=U@(np.exp(-1j*(E[:,None]-E[0])*times[None,:]/norm)*(U[vac,:][:,None]))
  fids=np.sum(abs(psi[mask,:])**2,axis=0)
  fullp=max(abs(psi[full,:])**2)
  assert fullp<1e-10
  target=[dict(occupation=int(x),delta_over_coupling=float(abs(D[i]-D[vac])/abs(H4[i,vac])),coupling=float(H4[i,vac]),diagonal_delta=float(D[i]-D[vac])) for i,x in enumerate(ext) if x.bit_count()==4 and abs(H4[i,vac])>norm*1e-10]
  controls.append(dict(K=K,g=g,ke=ke,max_quad_probability=float(max(fids)),spectral_bound_grouped=ub,spectral_bound_separate=ubsep,full_partner_probability=float(fullp),offdiag_max=float(norm),diag_spread=float(np.ptp(D)),targets=target,all_eigenvalues=E.tolist(),weights_by_kramers_group=[float(np.linalg.norm(x)**2) for x in projected],PH_residual=float(np.linalg.norm(M@H4@M.T-H4))))
  print('scan',K,ke,max(fids),ub,min(x['delta_over_coupling'] for x in target),flush=True,file=__import__('sys').stderr)
print(json.dumps(dict(controls=controls,scope='parameter census complete fourth-order effective operator of exact active-site atom and Gauss electric link; spectral Kramers selection rule exact, numerical bounds at computed coefficients'),indent=2))
