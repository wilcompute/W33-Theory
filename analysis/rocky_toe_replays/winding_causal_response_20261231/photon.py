"""Acoustic Gaussian bridge benchmark and exact finite-difference sheet score tests."""
import numpy as np,json,itertools
from scipy.special import ive,logsumexp
from scipy.linalg import eigh,eigvalsh
# Gaussian OU endpoint bridge integrated variance; block open Hodge calculation.
rows=[]
for L in [8,16,32,64,128,256,1024]:
 M=L//2;R=M-1;k=2*np.pi/L;lam=4*np.sin(k/2)**2
 v=np.sqrt(2/M)*np.cos(np.pi*(np.arange(M)+.5)/M);e=np.sqrt(2/M)*np.sin(np.pi*(np.arange(R)+1)/M)
 D=np.eye(M,k=1)[:R]-np.eye(M)[:R]
 # D maps vertex→edge forward, Dv=-sqrt(lam)e
 assert np.linalg.norm(D@v+np.sqrt(lam)*e)<1e-11
 # exact per cube overlap; product with z ground and y sin
 per=(np.sqrt(2/L**3)/np.sqrt(2)*np.dot(v,np.cos(k*np.arange(M)))*e.sum()*np.sqrt(M))**2
 weight=8*per;exact=4*np.cos(np.pi/L)**2/np.tan(np.pi/L)**2/L**2
 assert abs(weight-exact)<1e-12
 for tau in [1.,3.,10.]:
  x=np.sqrt(2)*tau;gain=1-2*np.tanh(x/2)/x
  # numerical conditional OU integrated covariance via quadrature, U=omega=1
  t=(np.arange(1000)+.5)*x/1000;dt=x/1000
  cov=.5*np.exp(-abs(t[:,None]-t))
  cov_end=.5*np.stack([np.exp(-t),np.exp(-(x-t))],axis=1)
  cov_two=.5*np.array([[1,np.exp(-x)],[np.exp(-x),1]])
  csum=cov.sum()*dt**2-(cov_end.sum(axis=0)*dt)@np.linalg.solve(cov_two,cov_end.sum(axis=0)*dt)
  assert abs(csum/x-gain)<2e-5
  rows.append(dict(L=L,tau=tau,lambda_=lam,lambda_box=2*lam,projection=weight,conditional_factor=gain,bridge_lower=weight*gain,quadrature=float(csum/x)))
# One plaquette Trotter bridge with 5 steps, 4 inner electric heights; truncated enumeration errors negligible.
def V(x,eps,K,start,end,gaussian=False):
 path=np.column_stack([np.full(len(x),start),x,np.full(len(x),end)])
 j=np.diff(path,axis=1);kin=2*eps*np.sum(x*x,axis=1)
 if gaussian:return kin+np.sum(j*j,axis=1)/2
 b=np.log(ive(np.arange(int(np.max(abs(j)))+1),eps*K))[abs(j)]
 return kin-b.sum(axis=1)
tests=[]
N=10
X=np.array(list(itertools.product(range(-N,N+1),repeat=4)),dtype=np.int16)
# shifts on disjoint supports in both heights and differences: site1/site4.
sh=np.array([[1,0,0,0],[0,0,0,1],[1,1,0,0],[0,1,1,1]],dtype=np.int16)
for eps,K,start,end,gauss in [(.13,2.,0,0,False),(.2,10.,1,-1,False),(.1,.7,0,1,False),(.2,3.,1,1,True)]:
 E=V(X,eps,K,start,end,gauss);p=np.exp(-E-logsumexp(-E));y=2*eps*X.sum(axis=1);mean=p@y;var=p@((y-mean)**2)
 plus=[];minus=[]
 for a in sh:
  plus.append(np.exp(E-V(X-a,eps,K,start,end,gauss)))
  minus.append(np.exp(E-V(X+a,eps,K,start,end,gauss)))
 phi=(np.array(plus)-np.array(minus))/2
 assert max(abs(phi@p))<1e-8
 u=phi@(p*(y-mean));ut=2*eps*sh.sum(axis=1);assert np.max(abs(u-ut))<1e-7
 G=(phi*p)@phi.T
 assert abs(G[0,1])<1e-7
 direct=(np.linalg.pinv(G)@u)@u;assert direct<=var+1e-8
 # exact mixed-difference Gram independent evaluation
 GG=np.empty_like(G);B=np.empty_like(G);Cmax=max(np.log(2),2*np.log(ive(0,eps*K)/ive(1,eps*K))) if not gauss else 1.
 dif=np.diff(np.pad(sh,((0,0),(1,1))),axis=1)
 for i,a in enumerate(sh):
  for j,b in enumerate(sh):
   zz=0.
   for s in [-1,1]:
    for t in [-1,1]:
     mix=E+V(X+s*a+t*b,eps,K,start,end,gauss)-V(X+s*a,eps,K,start,end,gauss)-V(X+t*b,eps,K,start,end,gauss)
     zz+=s*t*(p@np.exp(mix))/4
   GG[i,j]=zz
   B[i,j]=4*eps*np.sum(abs(a*b))+Cmax*np.sum(abs(dif[i]*dif[j]))
 assert np.max(abs(GG-G))<1e-6
 assert np.max(abs(G)-np.sinh(B))<1e-6
 conservative=np.dot(ut,ut)/np.max(np.sinh(B).sum(axis=1))
 assert conservative<=var+1e-10
 if gauss:
  A=4*eps*sh@sh.T+dif@dif.T;assert np.max(abs(G-np.sinh(A)))<1e-7
 tests.append(dict(eps=eps,K=K,endpoints=[start,end],gaussian=gauss,variance=float(var),exact_score_lower=float(direct),curvature_lower=float(conservative),disjoint_gram=float(G[0,1]),gram_identity_residual=float(np.max(abs(GG-G))),tail_mass=float(p[np.any(abs(X)==N,axis=1)].sum())))
curv=[]
for x in [.001,.01,.1,1,5,20]:
 n=np.arange(1,101);# avoid underflow by truncating valid range
 vals=ive(n-1,x)*ive(n+1,x);good=(vals>1e-300)
 c=2*np.log(ive(n[good],x))-np.log(ive(n[good]-1,x))-np.log(ive(n[good]+1,x))
 assert np.max(c)<=np.log(2)+1e-10 and np.min(c)>-1e-10
 curv.append(dict(x=x,zero_curvature=float(2*np.log(ive(0,x)/ive(1,x))),nonzero_max=float(np.max(c))))
print(json.dumps(dict(gaussian_box=rows,bridge_score=tests,bessel=curv),indent=2))
