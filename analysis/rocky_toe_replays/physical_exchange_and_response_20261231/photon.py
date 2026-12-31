"""Positive local mixed Whitney Maxwell parent and compact fixed-coupling moments."""
import itertools as it, json, math
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh, spsolve
from fractions import Fraction

D={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
faces=sorted({tuple(sorted((i,(i+1)%7,(i+j)%7))) for i in range(7) for j in (3,5)})
edges=sorted({e for f in faces for e in it.combinations(f,2)})
ei={e:i for i,e in enumerate(edges)}
B=np.zeros((21,7));C=np.zeros((14,21))
for i,(a,b) in enumerate(edges): B[i,a]=-1; B[i,b]=1
for i,f in enumerate(faces):
 for j,e in enumerate(it.combinations(f,2)): C[i,ei[e]]=1 if j!=1 else -1
sg=np.zeros(14);sg[0]=1
for _ in faces:
 for j in range(21):
  i,k=np.flatnonzero(C[:,j])
  if sg[i]:sg[k]=-C[i,j]*C[k,j]*sg[i]
  elif sg[k]:sg[i]=-C[i,j]*C[k,j]*sg[k]
C*=sg[:,None];assert not np.any(C@B)
def mass(b):
 g=np.array([[1.,b],[b,1.]])/np.sqrt(1-b*b); gi=np.linalg.inv(g); M=np.zeros((21,21)); le=list(it.combinations(range(3),2))
 for f in faces:
  R=np.vstack((np.zeros(2),[D[(v-f[0])%7] for v in f[1:]])); grad=np.linalg.inv(np.vstack([np.ones(3),R.T]))[:,1:]
  lm=(np.ones((3,3))+np.eye(3))/24
  A=np.array([[lm[i,k]*(grad[j]@gi@grad[l])-lm[i,l]*(grad[j]@gi@grad[k])-lm[j,k]*(grad[i]@gi@grad[l])+lm[j,l]*(grad[i]@gi@grad[k]) for k,l in le] for i,j in le])
  ids=[ei[e] for e in it.combinations(f,2)]; M[np.ix_(ids,ids)]+=A
 return M
def dual(b):
 M=mass(b); Mi=np.linalg.inv(M); K=C@Mi@C.T; L=B.T@M@B
 ev=np.linalg.eigvalsh(M);lo,hi=ev[0],ev[-1];alpha=2/(lo+hi);r=(hi-lo)/(hi+lo)
 spec=np.linalg.eigvalsh(K); pos=spec[1:]
 # identical nonzero Maxwell spectrum, six gauge + two harmonic nulls
 omega2=la.eigvalsh(C.T@C,M)
 assert sum(abs(omega2)<1e-8)==8 and np.max(abs(omega2[8:]-pos))<1e-8
 q=np.eye(7)[0]-np.eye(7)[1]; v=np.linalg.pinv(L)@q; p=M@B@v
 assert np.max(abs(B.T@p-q))<1e-9 and np.max(abs(C@Mi@p))<1e-9
 E=q@v/2;assert abs(p@Mi@p/2-E)<1e-10
 # vary the metric while holding the integer source and initial flux observable fixed
 eps=1e-6;dM=(mass(b+eps)-mass(b-eps))/(2*eps)
 dE=-.5*(B@v)@dM@(B@v)
 J=np.eye(14)[0]-np.eye(14)[1];w=Mi@C.T@J
 dK=-w@dM@w
 efunc=lambda b: q@np.linalg.pinv(B.T@mass(b)@B)@q/2
 kfunc=lambda b: J@C@np.linalg.solve(mass(b),C.T@J)
 eerr=abs(dE-(efunc(b+eps)-efunc(b-eps))/(2*eps))
 kerr=abs(dK-(kfunc(b+eps)-kfunc(b-eps))/(2*eps))
 assert eerr<1e-7 and kerr<1e-6
 # direct coupled current and magnetic flux evolution via sparse implicit local equations
 # Gauss rho(t)=t B^T j; dynamic p dot=-C^T phi+j, phi dot=C M^-1 p
 j=np.arange(21,dtype=float)/21;dt=.005;z=np.zeros(35);H=np.block([[np.zeros((21,21)),-C.T],[C@Mi,np.zeros((14,14))]])
 maxgauss=maxrecip=0.
 for i in range(100):
  z=np.linalg.solve(np.eye(35)-dt*H/2,(np.eye(35)+dt*H/2)@z+dt*np.r_[j,np.zeros(14)])
  maxgauss=max(maxgauss,max(abs(B.T@z[:21]-(i+1)*dt*B.T@j)))
  maxrecip=max(maxrecip,abs(sum(z[21:])))
 assert maxgauss<1e-9 and maxrecip<1e-9
 # local positive approximation to inverse: range grows by one graph step per degree.
 out=[];A=np.eye(21)-alpha*M;R=np.eye(21);P=np.zeros((21,21));mask=(abs(M)>1e-12).astype(int);walk=np.eye(21,dtype=int)
 for n in range(41):
  P+=alpha*R;R=R@A
  assert np.max(abs(P[walk==0]))<1e-9 if np.any(walk==0) else True
  if n in [0,1,2,4,8,16,32,40]:
   mu=np.linalg.eigvalsh(C@P@C.T)[1:];err=max(abs(mu/pos-1)); bound=r**(n+1)
   assert err<=bound+1e-10 and np.linalg.eigvalsh(P)[0]>0
   out.append(dict(degree=n,bound=float(bound),relative_spectral_error=float(err),max_range_entries=int(np.count_nonzero(abs(P)>1e-10))))
  walk=((walk@mask)>0).astype(int)
 return dict(b=b,electric_min_price=E,source_derivative=dE,face_probe_derivative=dK,source_derivative_error=eerr,face_derivative_error=kerr,lambda_min=lo,lambda_max=hi,reciprocal_gap=pos[0],dual_mode_error=max(abs(omega2[8:]-pos)),gauss_residual=maxgauss,mean_flux_residual=maxrecip,polynomial=out)
def cubic(L):
 # undirected physical link indexing keeps positive orientation
 sites=list(it.product(range(L),repeat=3)); idx={x:i for i,x in enumerate(sites)}
 shift=lambda x,j:tuple((y+(i==j))%L for i,y in enumerate(x))
 p=[]
 for x in sites:
  for i,j in it.combinations(range(3),2):
   inds=(3*idx[x]+i,3*idx[shift(x,i)]+j,3*idx[shift(x,j)]+i,3*idx[x]+j)
   p.append(set(inds))
 deg=[sum(bool(a&b) for b in p)-1 for a in p]
 assert max(deg)==12
 used=set();n=0
 for a in p:
  if not (a&used):used|=a;n+=1
 assert n*13>=len(p)
 return dict(L=L,plaquettes=len(p),packing=n,maximum_overlap_degree=max(deg))
def cube():
 xyz=list(it.product(range(2),repeat=3));idx={x:i for i,x in enumerate(xyz)}
 ed=[];ex={}
 for x in xyz:
  for j in range(3):
   if x[j]==0:
    y=list(x);y[j]=1;l=len(ed);ed.append((idx[x],idx[tuple(y)]));ex[tuple(x),tuple(y)]=l
 G=np.zeros((8,12),int)
 for l,(x,y) in enumerate(ed):G[x,l]=1;G[y,l]=-1
 path=np.zeros((8,12),int);tree=[]
 for x in xyz[1:]:
  j=max(i for i,v in enumerate(x) if v);z=list(x);z[j]=0;l=ex[tuple(z),x];tree.append(l);path[idx[x]]=path[idx[tuple(z)]];path[idx[x],l]+=1
 chords=[l for l in range(12) if l not in tree]
 Z=np.empty((12,5),int)
 for i,l in enumerate(chords):
  x,y=ed[l];Z[:,i]=path[x]-path[y];Z[l,i]+=1
 pla=[]
 for i,j in it.combinations(range(3),2):
  other=3-i-j
  for side in range(2):
   x=[0,0,0];x[other]=side;x1=x.copy();x1[i]=1;x2=x1.copy();x2[j]=1;x3=x.copy();x3[j]=1
   a=np.zeros(12,int)
   for u,v,s in [(x,x1,1),(x1,x2,1),(x3,x2,-1),(x,x3,-1)]:a[ex[tuple(u),tuple(v)]]=s
   pla.append(a)
 assert not np.any(G@Z) and not np.any(G@np.array(pla).T)
 return Z,chords,np.array(pla)
def compact():
 Z,ch,C=cube(); M=2;rows=np.array(list(it.product(range(-M,M+1),repeat=5)));ix={tuple(z):i for i,z in enumerate(rows)};N=len(rows)
 def shift(d):
  a=[];b=[]
  for i,z in enumerate(rows):
   y=tuple(z+d)
   if y in ix:a.append(ix[y]);b.append(i)
  return sp.csr_matrix((np.ones(len(a)),(a,b)),shape=(N,N))
 W=[shift(a[ch]) for a in C];Cs=[(S+S.T)/2 for S in W];Ss=[(S-S.T)/(2j) for S in W]
 H0=sp.diags(np.sum((rows@Z.T)**2,axis=1)/2)
 f=C[0].astype(float)/2;g=C@f;lam=g@g
 ef=rows@Z.T@f;out=[]
 for k in [.0025,.005,.01,.025,.05,.1,.5,1,2]:
  H=H0-k*sum(Cs); en,V=eigsh(H,k=1,which='SA',v0=np.ones(N),tol=1e-12);v=V[:,0];A=H-en[0]*sp.eye(N)
  c=np.array([v@(T@v) for T in Cs]);E=ef*v;S=sum(a*(T@v) for a,T in zip(g,Ss))
  m0=E@E;m1=E@(A@E);m3=(A@E)@(A@(A@E))
  ward=abs(m1-.5*k*np.dot(g*g,c))
  assert ward<1e-8
  ratio=m0/(k*k*lam/8)
  out.append(dict(K=k,mean_cos=float(np.mean(c)),electric_variance=float(m0),perturbative_ratio=float(ratio),ward_residual=float(ward),moment_lower=float(m1**1.5/m3**.5),magnetic_inverse_moment=float(m1/k**2),mean_electric_frequency=float(m1/m0),cubic_uniform_cos_bound=(math.sqrt(1+k*k/2)-1)/(13*k)))
  assert out[-1]['mean_cos']>out[-1]['cubic_uniform_cos_bound']
 assert abs(out[0]['perturbative_ratio']-1)<.002
 return out
if __name__=='__main__':
 out=dict(whitney=[dual(b) for b in [-.9,-.5,-.2,0,.2,.5,.9,.99]],compact=compact(),plaquette_packing=[cubic(L) for L in [3,4,5,6,8]])
 print(json.dumps(out,indent=2))
