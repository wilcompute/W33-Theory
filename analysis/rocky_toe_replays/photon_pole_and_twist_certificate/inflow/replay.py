import numpy as np
from scipy.linalg import eigh
from itertools import product
from math import pi
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
I2=np.eye(2); I=np.eye(4)
a=[np.kron(Z,s) for s in (X,Y,Z)]
b=np.kron(X,I2)
Gam=np.kron(Y,I2)
theta=.025
def rot(B,t): return np.cos(t)*np.eye(len(B))+1j*np.sin(t)*B
def prep(N,sgn):
 L=N//2
 B=np.kron(np.eye(N),b); Cz=-1j*a[2]@b; P=(I+Cz)/2
 Sz=np.kron(np.roll(np.eye(N),1,axis=0),P)+np.kron(np.eye(N),I-P)
 Az=rot(Sz@B@Sz.conj().T,theta)
 rs=[]
 for z in range(N):
  m=-.5 if z<L else .5
  d=min(z+.5,N-z-.5); f=abs(z-L+.5)
  M=.17*((-1)*np.exp(-d*d/20)+sgn*np.exp(-f*f/20))
  r=rot(b,-theta*(m+3)/2)
  rs.append(rot(Gam,-theta*M/2)@r)
 from scipy.linalg import block_diag
 return Az,block_diag(*rs)
def integrate(N,K,sgn,cut=True):
 Az,R=prep(N,sgn)
 # Reverse the two onsite end factors using spinor transpose symmetries.
 J=np.kron(np.eye(N),b)
 RR=J@R.T@J
 vs=np.linspace(-pi,pi,K,endpoint=False)
 V=[]; PP=[]; gap=1.; pgap=3.
 for px in vs:
  row=[]; ps=[]
  for py in vs:
   Ax=np.kron(np.eye(N),rot(np.cos(px)*b-np.sin(px)*a[0],theta/2))
   Ay=np.kron(np.eye(N),rot(np.cos(py)*b-np.sin(py)*a[1],theta/2))
   U=R@Ax@Ay@Az@Ay@Ax@RR
   H=(U.conj().T-U)/(2j*theta)
   E,F=eigh(H)
   assert E[2*N-1]<0<E[2*N]
   gap=min(gap,abs(E[2*N-1]),E[2*N])
   pgap=2-theta*(3.5+3+.34)
   F=F[:,:2*N]; row.append(F); ps.append(F@F.conj().T)
  V.append(row); PP.append(ps)
 V=np.asarray(V); PP=np.asarray(PP)
 lx=np.empty((K,K),complex); ly=lx.copy()
 min_overlap=1.
 for x,y in product(range(K),repeat=2):
  F=V[x,y].conj().T
  for out,Q in ((lx,V[(x+1)%K,y]),(ly,V[x,(y+1)%K])):
   O=F@Q; z,_=np.linalg.slogdet(O); out[x,y]=z
   min_overlap=min(min_overlap,np.linalg.svd(O,compute_uv=False)[-1])
 phase=np.angle(lx*np.roll(ly,-1,axis=0)*np.roll(lx.conj(),-1,axis=1)*ly.conj())
 c=phase.sum()/(2*pi)
 dx=(np.roll(PP,-1,axis=0)-np.roll(PP,1,axis=0))/(4*pi/K)
 dy=(np.roll(PP,-1,axis=1)-np.roll(PP,1,axis=1))/(4*pi/K)
 marker=np.diagonal(PP@(dx@dy-dy@dx),axis1=-2,axis2=-1).imag.sum(axis=(0,1)).reshape(N,4).sum(axis=-1)*2*pi/(K*K)
 near=np.abs(np.arange(N)-N/2+.5)<N/4
 print(N,K,sgn,'C',c,'gap',gap,'pi margin bound',pgap,'min overlap',min_overlap,'max plaquette angle',abs(phase).max(),'markers',marker[~near].sum(),marker[near].sum(),flush=True)
 return c, marker

def exact_marker(N,K,sgn):
 Az,R=prep(N,sgn)
 J=np.kron(np.eye(N),b)
 RR=J@R.T@J
 def hs(j,p):
  f=rot(np.cos(p)*b-np.sin(p)*a[j],theta/2)
  df=1j*np.sin(theta/2)*(-np.sin(p)*b-np.cos(p)*a[j])
  return [np.kron(np.eye(N),x) for x in (f,df)]
 tab=[[hs(j,p) for p in np.linspace(-pi,pi,K,endpoint=False)] for j in (0,1)]
 mk=np.zeros(N)
 gap=1.
 for (A,dA),(B,dB) in product(*tab):
  C=B@Az@B
  dC=dB@Az@B+B@Az@dB
  U=R@A@C@A@RR
  dUx=R@(dA@C@A+A@C@dA)@RR
  dUy=R@A@dC@A@RR
  H=(U.conj().T-U)/(2j*theta)
  E,F=eigh(H); P,F=F[:,2*N:],F[:,:2*N]
  gap=min(gap,-E[2*N-1],E[2*N])
  den=E[:2*N][None,:]-E[2*N:][:,None]
  dPs=[(P.conj().T@((Q.conj().T-Q)/(2j*theta))@F)/den for Q in (dUx,dUy)]
  x,y=dPs; C=x.conj().T@y
  mk+=np.diagonal(F@(C-C.conj().T)@F.conj().T).imag.reshape(N,4).sum(axis=1)
 mk*=2*pi/(K*K)
 near=np.abs(np.arange(N)-N/2+.5)<N/4
 print(N,K,sgn,'exact-derivative markers',mk[~near].sum(),mk[near].sum(),'sample gap',gap,'global conservative gap',gap-2*pi/K,flush=True)
 return gap,mk

def covariant_demo():
 rng=np.random.default_rng(12730)
 coords=list(product(range(2),range(2),range(4)))
 N=len(coords); idx={x:i for i,x in enumerate(coords)}
 g=np.exp(2j*pi*rng.random(N))
 links=np.exp(2j*pi*rng.random((3,N)))
 def makestep(gauge):
  factors=[]
  for j in range(3):
   M=np.zeros((N,N),complex)
   for i,x in enumerate(coords):
    y=tuple((v+(k==j))%((2,2,4)[k]) for k,v in enumerate(x))
    m=idx[y]
    M[m,i]=links[j,i]*(g[m]*g[i].conjugate() if gauge else 1.)
   P=(I-1j*a[j]@b)/2
   S=np.kron(M,P)+np.kron(np.eye(N),I-P)
   factors.append(rot(S@np.kron(np.eye(N),b)@S.conj().T,theta/2))
  rx=np.vstack([(-.5 if x[2]<2 else .5,.14*(-1)**x[2]) for x in coords])
  from scipy.linalg import block_diag
  R=block_diag(*[rot(Gam,-theta*v/2)@rot(b,-theta*(m+3)/2) for m,v in rx])
  RR=block_diag(*[rot(b,-theta*(m+3)/2)@rot(Gam,-theta*v/2) for m,v in rx])
  F=factors[0]@factors[1]@factors[2]
  return R@F@factors[2]@factors[1]@factors[0]@RR
 U,V=makestep(False),makestep(True)
 G=np.kron(np.diag(g),I)
 uerr=np.max(abs(U@U.conj().T-np.eye(4*N)))
 gerr=np.max(abs(G@U@G.conj().T-V))
 assert max(uerr,gerr)<1e-13
 print('arbitrary link unitarity and covariance residuals',uerr,gerr,flush=True)

if __name__=='__main__':
 covariant_demo()
 for size in (16,24,32):
  out=[integrate(24,size,s) for s in (-1,1)]
  assert abs(out[1][0]-out[0][0]-1)<1e-10
 exact=[]
 for s in (-1,1):
  gap,mk=exact_marker(24,48,s)
  assert gap>2*pi/48+.01
  assert abs(mk.sum()-(s+1)/2)<.003
  exact.append(mk)
 assert abs((exact[1]-exact[0]).sum()-1)<.003

 near=np.abs(np.arange(24)-24/2+.5)<24/4
 assert (exact[1]-exact[0])[near].sum()>.90

