"""Compact rotor twist/Fisher criterion and local Whitney positive decomposition."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh, cg, minres
from itertools import product,combinations
import json,math
# actual torus mass construction
D={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
faces=sorted({tuple(sorted((i,(i+1)%7,(i+j)%7))) for i in range(7) for j in (3,5)})
edges=sorted({e for f in faces for e in combinations(f,2)});ei={e:i for i,e in enumerate(edges)}
def whitney(b):
 g=np.array([[1.,b],[b,1.]])/np.sqrt(1-b*b);gi=np.linalg.inv(g)
 M=np.zeros((21,21));Ts=[];le=list(combinations(range(3),2))
 for f in faces:
  R=np.vstack((np.zeros(2),[D[(v-f[0])%7] for v in f[1:]]));grad=np.linalg.inv(np.vstack([np.ones(3),R.T]))[:,1:];lm=(np.ones((3,3))+np.eye(3))/24
  A=np.array([[lm[i,k]*(grad[j]@gi@grad[l])-lm[i,l]*(grad[j]@gi@grad[k])-lm[j,k]*(grad[i]@gi@grad[l])+lm[j,l]*(grad[i]@gi@grad[k]) for k,l in le] for i,j in le]);ids=[ei[e] for e in combinations(f,2)]
  I=np.eye(21)[ids];Ts.append((I,A));M+=I.T@A@I
 alpha=.99/(2*max(np.linalg.eigvalsh(A)[-1] for _,A in Ts));A=np.eye(21)-alpha*M
 Q=[I.T@(np.eye(3)/2-alpha*T)@I for I,T in Ts]
 assert max(abs(sum(Q)-A).ravel())<1e-11 and min(np.linalg.eigvalsh(A))>0
 assert min(np.linalg.eigvalsh(np.eye(3)/2-alpha*T)[0] for _,T in Ts)>0
 r=np.linalg.eigvalsh(A)[-1];out=[]
 for n in (1,2,3,4,8,16):
  P=alpha*sum(np.linalg.matrix_power(A,k) for k in range(n+1));Qsum=np.zeros_like(P)
  for j in range(n+1):
   R=np.linalg.matrix_power(A,j//2)
   Qsum+=R.T@R if j%2==0 else sum(R.T@q@R for q in Q)
  err=max(abs(P-alpha*Qsum).ravel());e=np.linalg.eigvalsh(P)
  assert err<1e-11 and min(e)>=alpha-1e-11
  rel=max(abs(np.linalg.eigvalsh(M@P)-1));assert rel<=r**(n+1)+1e-10
  out.append(dict(n=n,decomposition_residual=err,min_p=e[0],relative_inverse_error=rel,theorem_bound=r**(n+1)))
 return dict(b=b,alpha=alpha,r=r,local_min_margin=min(np.linalg.eigvalsh(np.eye(3)/2-alpha*T)[0] for _,T in Ts),degrees=out)
def cube():
 xyz=list(product(range(2),repeat=3));ix={x:i for i,x in enumerate(xyz)}
 ed=[];ex={}
 for x in xyz:
  for j in range(3):
   if x[j]==0:
    y=list(x);y[j]=1;l=len(ed);ed.append((ix[x],ix[tuple(y)]));ex[x,tuple(y)]=l
 G=np.zeros((8,12),int)
 for l,(x,y) in enumerate(ed):G[x,l]=1;G[y,l]=-1
 path=np.zeros((8,12),int);tree=[]
 for x in xyz[1:]:
  j=max(i for i,v in enumerate(x) if v);z=list(x);z[j]=0;l=ex[tuple(z),x];tree.append(l);path[ix[x]]=path[ix[tuple(z)]];path[ix[x],l]+=1
 chords=[l for l in range(12) if l not in tree]
 Z=np.empty((12,5),int)
 for i,l in enumerate(chords):
  x,y=ed[l];Z[:,i]=path[x]-path[y];Z[l,i]+=1
 pla=[]
 for i,j in combinations(range(3),2):
  other=3-i-j
  for side in range(2):
   x=[0,0,0];x[other]=side;x1=x.copy();x1[i]=1;x2=x1.copy();x2[j]=1;x3=x.copy();x3[j]=1
   a=np.zeros(12,int)
   for u,v,s in [(x,x1,1),(x1,x2,1),(x3,x2,-1),(x,x3,-1)]:a[ex[tuple(u),tuple(v)]]=s
   pla.append(a)
 # simple oriented cycle census, via chord vectors in {-1,0,1}
 cycles=[]
 for k in product(range(-1,2),repeat=5):
  w=Z@k; nz=np.flatnonzero(w)
  if not len(nz) or w[nz[0]]<0 or max(abs(w))!=1:continue
  deg=abs(G[:,nz]).sum(1)
  if np.any((deg!=0)&(deg!=2)):continue
  verts=set(np.flatnonzero(deg));seen={next(iter(verts))}
  for _ in verts:
   for e in nz:
    a,b=ed[e]
    if a in seen or b in seen:seen|={a,b}
  if seen==verts:cycles.append(w)
 cycles.sort(key=lambda w:(sum(abs(w)),tuple(w.tolist())))
 assert not np.any(G@np.array(cycles).T)
 return Z,chords,np.array(pla),np.array(cycles)
def compact(M):
 Z,ch,P,loops=cube(); rows=np.array(list(product(range(-M,M+1),repeat=5)));N=len(rows);shape=(2*M+1,)*5;ids=np.arange(N).reshape(shape)
 def shift(d):
  if max(abs(d))>2*M:return sp.csr_matrix((N,N))
  sa=tuple(slice(max(0,-int(k)),min(2*M+1,2*M+1-int(k))) for k in d)
  sb=tuple(slice(max(0,int(k)),min(2*M+1,2*M+1+int(k))) for k in d)
  a=ids[sb].ravel();b=ids[sa].ravel()
  return sp.csr_matrix((np.ones(len(a)),(a,b)),shape=(N,N))
 E=rows@Z.T; f=P[0]/2;g=P@f;lam=g@g;ef=E@f
 W=[shift(p[ch]) for p in P];H0=sp.diags(np.sum(E*E,axis=1)/2);mag=-sum((w+w.T)/2 for w in W)
 out=[]
 for K in (.05,.2,1.,2.) if M==2 else (.2,1.,2.):
  H=H0+K*mag; en,V=eigsh(H,k=1,which='SA',tol=2e-12,v0=np.ones(N));v=V[:,0];v*=np.sign(v.sum());A=H-en[0]*sp.eye(N)
  x=ef*v;x-=v*(v@x);m0=x@x;m1=x@(A@x)
  R,info=cg(A,x,rtol=1e-10,maxiter=2000);assert info==0
  mneg=x@R;response=2*mneg;curv=1-response
  assert curv>=-1e-8
  # finite difference exact electric twist in truncated matrix
  eps=.001;EE=[]
  for t in [-eps,eps]:
   et=eigsh(H+sp.diags(t*ef+np.full(N,t*t/2)),k=1,which='SA',tol=2e-12,v0=v,return_eigenvectors=False)[0];EE.append(et)
  fd=(sum(EE)-2*en[0])/eps**2
  assert abs(fd-curv)<2e-6
  memo={}
  def cos(w):
   key=tuple(w.tolist());key=min(key,tuple((-w).tolist()))
   if key not in memo:
    # direct closed Wilson shift
    memo[key]=float(v@(shift(w[ch])@v))
   return memo[key]
  b=np.array([(f@w)*cos(w) for w in loops]);G=np.array([[(w@z)*(cos(w+z)+cos(w-z))/2 for z in loops] for w in loops]);assert np.linalg.eigvalsh(G)[0]>0
  trials=[]
  for length in (4,6,8):
   n=sum(np.sum(abs(loops),axis=1)<=length)
   val=b[:n]@np.linalg.solve(G[:n,:n],b[:n]);assert val<=response+1e-7 or M==2
   trials.append(dict(max_cycle_length=length,cycles=int(n),trial_susceptibility=val,fraction_of_exact=val/response))
  # dynamic Rayleigh-Ritz lower bound using A z_i rather than A^-1 z_i
  T=np.column_stack([((shift(w[ch])-shift(-w[ch]))/2)@v for w in loops])
  AT=A@T; T1=T.T@AT; T3=AT.T@(A@AT); cross=x@AT
  dyn=[]
  for nu in (.25,.5,1.,2.):
   # (A²+ν²I)^−1 then χ=2 <Ax,solution>
   Q=sp.linalg.LinearOperator((N,N),matvec=lambda u:A@(A@u)+nu*nu*u)
   y,info=cg(Q,x,rtol=1e-9,maxiter=3000);assert info==0
   chi=2*(A@x)@y
   assert chi<=min(2*mneg,m0/nu,2*m1/nu**2)+1e-9
   dtrial=[]
   for n in (6,22,28):
    Q=T3[:n,:n]+nu**2*T1[:n,:n]
    lb=2*cross[:n]@np.linalg.solve(Q,cross[:n])
    assert lb<=chi+1e-8
    dtrial.append(dict(cycles=n,lower=lb,fraction_of_exact=lb/chi))
   dyn.append(dict(nu=nu,chi=chi,dynamic_variational=dtrial))
  out.append(dict(M=M,coupling=K,dimension=N,variance=m0,m1=m1,m_minus1=mneg,twist_curvature=curv,finite_difference_curvature=fd,phase_trial=trials,dynamic=dyn))
 return out
def moments():
 # static false positive (soft tiny-residue line + massive line) vs acoustic
 out=[]
 for L in (8,16,32,64,128,256,512):
  lam=4*np.sin(np.pi/L)**2; kap=np.sqrt(lam)
  for label,w,z in [('acoustic',np.array([kap]),np.array([kap/2])),('static_only',np.array([lam**2,2.]),np.array([lam**2/4,lam/4]))]:
   m0=z.sum();mminus=sum(z/w);m1=sum(z*w);chi=sum(2*w*z/(w*w+lam));band=sum(z[(w>=kap/4)&(w<=4*kap)])
   assert chi<=m0/kap+1e-12
   out.append(dict(L=L,label=label,lambda_=lam,variance_over_sqrt_lambda=m0/kap,m1_over_lambda=m1/lam,m_minus1=mminus,chi_scaled=chi,band_weight_over_sqrt_lambda=band/kap))
 return out
if __name__=='__main__':
 print(json.dumps(dict(whitney=[whitney(b) for b in (-.9,-.5,0,.5,.9)],compact=compact(2)+compact(3),spectral_comparators=moments()),indent=2))
