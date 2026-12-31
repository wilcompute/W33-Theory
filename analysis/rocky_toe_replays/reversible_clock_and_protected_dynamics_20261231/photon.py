"""Photon-transparent coexact record hopping and all-orders convex acoustic bounds."""
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh,expm_multiply
import itertools as it
import json, math

def cube(L):
 sites=list(it.product(range(L),repeat=3));ids={x:i for i,x in enumerate(sites)};V=L**3
 def st(x,i):return tuple((v+(j==i))%L for j,v in enumerate(x))
 B=np.zeros((3*V,V),int);C=np.zeros((3*V,3*V),int);D=np.zeros((V,3*V),int);ps=list(it.combinations(range(3),2))
 for x in sites:
  v=ids[x]
  for i in range(3):B[3*v+i,v]=-1;B[3*v+i,ids[st(x,i)]]=1
  for a,(i,j) in enumerate(ps):
   C[3*v+a,3*v+i]=1;C[3*v+a,3*ids[st(x,i)]+j]=1;C[3*v+a,3*ids[st(x,j)]+i]=-1;C[3*v+a,3*v+j]=-1
   h=3-i-j;s=(-1)**h;D[v,3*ids[st(x,h)]+a]=s;D[v,3*v+a]=-s
 assert not np.any(C@B) and not np.any(D@C)
 return B,C,D,sites
def record():
 B,C,D,sites=cube(5);coords=np.array(sites);V=len(sites);c=sites.index((2,2,2));d=sites.index((2,2,3))
 v=D.T[:,c];q=D@v
 assert not np.any(C.T@v) and sum(q)==0 and not np.any(coords.T@q) and q@q==42
 pair=np.zeros(V,int);pair[c]=1;pair[d]=-1
 assert np.any(coords.T@pair)
 ret=[]
 for centers in ((c,),(c,d)):
  ids=np.flatnonzero(np.any(D[list(centers)]!=0,axis=0));m=len(ids)
  A=C[ids].T;A=A[np.any(A!=0,axis=1)];assert m in (6,11)
  rows=np.array(list(it.product((-1,0,1),repeat=m)),dtype=np.int8);valid=rows[np.all(rows@A.T==0,axis=1)]
  expected=[]
  for t in it.product((-1,0,1),repeat=len(centers)):
   u=np.asarray(t)@D[np.array(centers)][:,ids]
   if max(abs(u))<=1: expected.append(tuple(u.tolist()))
  assert set(map(tuple,valid.tolist()))==set(expected)
  for w in valid:
   qq=D[:,ids]@w;assert sum(qq)==0 and not np.any(coords.T@qq)
  ret.append(dict(centers=len(centers),face_support=m,cases=len(rows),transparent=len(valid),charge_norm_squared=sorted(set(int(np.dot(D[:,ids]@w,D[:,ids]@w))for w in valid))))
 # actual magnetic cluster dynamics in two adjacent cube potential degrees
 M=5;vs=np.array(list(it.product(range(-M,M+1),repeat=2)));idx={tuple(u):i for i,u in enumerate(vs)};N=len(vs)
 nv=vs@D[[c,d]];qv=nv@D.T
 K=.05;mu=.1
 e=2*np.pi**2*K*np.sum(nv*nv,axis=1)+mu/2*np.sum(qv*qv,axis=1); H0=sp.diags(e)
 Hhop=sp.csr_matrix((N,N))
 for j in range(2):
  a=[];b=[]
  for i,x in enumerate(vs):
   y=x.copy();y[j]+=1
   if tuple(y) in idx:a.append(idx[tuple(y)]);b.append(i)
  T=sp.csr_matrix((np.ones(len(a)),(a,b)),shape=(N,N));Hhop+=T+T.T
 out=[]
 for h in (0.,.5,2.,5.):
  H=H0-h*Hhop
  if h==0:
   g=np.zeros(N);g[np.argmin(e)]=1;ev=[min(e)]
  else:ev,vec=eigsh(H,k=1,which='SA',v0=np.arange(N,dtype=float)+1,tol=1e-12);g=vec[:,0]
  init=np.zeros(N);init[idx[(0,0)]]=1
  p=[]
  for t in (.1,.5,1.):
   v=expm_multiply(-1j*t*H,init);p.append(float(np.clip(1-abs(v[idx[(0,0)]])**2,0,1)))
  out.append(dict(h=h,ground_energy=float(ev[0]),ground_charge_norm_squared=float(np.dot(g*g,np.sum(qv*qv,axis=1))),charge_excitation_probabilities=p))
 return dict(local_checks=ret,cluster_dynamics=out,one_cube_charge=q[q!=0].tolist())
def oscillator(L,h,N=20,U=1.,K=.5,two=False):
 V=L**3; lam=4*np.sin(np.pi/L)**2; w=np.sqrt(U*K*lam); sig=w/(2*U)
 d=np.diag(np.sqrt(np.arange(1,N)),1);p=np.sqrt(sig)*(d+d.T)
 pe,PV=la.eigh(p)
 def W(a):return (PV*np.exp(2j*np.pi*a*pe))@PV.T
 f=np.sqrt(2/V)*np.cos(2*np.pi*np.arange(L)/L)
 h0=np.diag(w*(np.arange(N)+.5))
 if not two:
  pot=sum(np.real(W(a)) for a in f)*L**2
  H=h0-2*h*(pot-V*np.eye(N));O=p
 else:
  I=np.eye(N);H=np.kron(h0,I)+np.kron(I,h0);O=np.kron(p,I)
  # same link orientation, orthogonal spatial momenta along x and z
  s1=sum(W(a) for a in f);s2=s1
  pot=np.real(np.kron(s1,s2))*L;H-=2*h*(pot-V*np.eye(N*N))
 ev,S=la.eigh(H);omega=ev[1:]-ev[0];weights=(S[:,1:].T@(O@S[:,0]))**2
 m0=sum(weights);m1=weights@omega;mm=weights@(1/omega);m3=weights@(omega**3)
 low=U-8*np.pi**2*abs(h);high=U+8*np.pi**2*abs(h)
 assert low>0
 assert abs(m1-K*lam/2)<1e-9
 assert .5*np.sqrt(K*lam/high)-1e-9<=m0<=.5*np.sqrt(K*lam/low)+1e-9
 assert 1/(2*high)-1e-8<=mm<=1/(2*low)+1e-8
 assert m3<= K*K*lam*lam*high/2+1e-8
 delta=.35;y=omega**2/(U*K*lam);tail=sum((omega*weights/m1)[abs(y-1)>=delta]);bound=(1+delta)/delta**2*(high/U+U/low-2)
 assert tail<=bound+1e-8
 return dict(L=L,h=h,two=two,truncation=N,lambda_=lam,variance=m0,variance_lower=.5*np.sqrt(K*lam/high),variance_upper=.5*np.sqrt(K*lam/low),inverse_moment=mm,inverse_lower=1/(2*high),inverse_upper=1/(2*low),first_moment=m1,third_moment=m3,squared_speed_band_tail=tail,band_bound=bound,chi_scaled=float(sum(2*omega*weights/(omega**2+lam*U*K))))
def response(L,U,K):
 x=4*np.sin(np.pi*np.arange(L)/L)**2;lam=x[:,None,None]+x[None,:,None]+x[None,None,:];kap=np.sqrt(lam)
 sigma=np.sqrt(K/U)*kap.mean()/3;Z=np.exp(-2*np.pi**2*sigma)
 ccoef=4*np.pi**2/U*Z
 # integer charge quadrupole with zero net dipole, exact lattice electrostatics
 q=np.zeros((L,L,L));q[0,0,0]+=1;q[L//2,0,0]+=1;q[1,0,0]-=1;q[L//2-1,0,0]-=1
 qh=np.fft.fftn(q); vhat=np.divide(qh,lam,out=np.zeros_like(qh),where=lam>1e-12)
 v=np.fft.ifftn(vhat).real
 EL=np.stack([np.roll(v,-1,axis=j)-v for j in range(3)],axis=-1)
 assert np.max(abs(sum(np.roll(EL[...,j],1,axis=j)-EL[...,j] for j in range(3))-q))<1e-9
 N=np.sum(EL*EL);assert abs(N-np.sum(q*v))<1e-9
 out=[]
 for z in (1.,.1,.01,.001):
  c=4*Z*np.sum(np.sin(np.pi*z*EL)**2)
  linear=4*np.pi**2*Z*z*z*N
  assert c<=linear+1e-10
  ratio=c/linear
  out.append(dict(source_scale=z,relative_to_linear_susceptibility=float(ratio),first_order_source_energy=float(c)))
 assert abs(out[-1]['relative_to_linear_susceptibility']-1)<1e-5
 return dict(L=L,U=U,K=K,electric_variance=sigma,relative_velocity_derivative=ccoef,relative_speed_squared_derivative=2*ccoef,source_correction=out)
if __name__=='__main__':
 out=dict(record=record(),oscillators=[oscillator(L,h,N=24,two=False)for L in (4,8,16,32,64) for h in (-.003,-.00005,0.,.00005,.003)]+[oscillator(L,h,N=12,two=True)for L in (4,6,8)for h in (-.003,.003)],response=[response(L,U,K)for L in (4,8,16,32,64)for U,K in [(1.,1.),(1.,.01)]])
 print(json.dumps(out,indent=2))
