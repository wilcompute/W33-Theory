import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,itertools,json
from scipy.linalg import polar
X=np.array([[0,2,0,1,2,0,1],[1,0,0,0,0,2,2],[1,2,2,0,1,0,0]])
Z=np.array([[2,0,0,2,1,0,2],[2,1,2,0,1,0,2],[2,1,0,0,2,2,0]])
lx=np.array([2,2,0,1,0,0,0]);lz=np.array([0,2,2,0,1,0,0])
# weight-three logical X, split over two correctable 2-site patches.
a=np.zeros(7,dtype=int);b=a.copy();a[0]=lx[0];a[1]=1;b[1]=1
c=(lx-a)%3;d=(-b)%3
assert np.count_nonzero((a!=0)|(b!=0))==2 and np.count_nonzero((c!=0)|(d!=0))==2
assert (b@c-d@a)%3!=0
assert np.any(np.r_[Z@a,X@b]%3) and np.all(np.r_[Z@(a+c),X@(b+d)]%3==0)
N=3**7;pts=np.array(list(itertools.product(range(3),repeat=7)));p3=3**np.arange(6,-1,-1)
om=np.exp(2j*np.pi/3)
W=np.zeros((N,3),complex)
for i in range(3):
 v=np.array([(np.array(q)@X+i*lx)%3 for q in itertools.product(range(3),repeat=3)])
 W[v@p3,i]=1/np.sqrt(27)
assert np.linalg.norm(W.conj().T@W-np.eye(3))<1e-12
def pauli(x,z,V):
 out=np.empty_like(V);out[((pts+x)%3)@p3]=om**((pts@z)%3)[:,None]*V
 return out
def H(x,z,V):return pauli(x,z,V)+pauli(x,z,pauli(x,z,V))
def U(x,z,t,V):
 vals=np.exp(-1j*t*np.array([2,-1,-1]))
 coeff=np.fft.fft(vals)/3
 P=pauli(x,z,V);return coeff[0]*V+coeff[1]*P+coeff[2]*pauli(x,z,P)

def Hphi(x,z,phi,V):
 P=pauli(x,z,V);return om**phi*P+om**(-phi)*pauli(x,z,P)
def Uphi(x,z,phi,t,V):
 vals=np.exp(-1j*t*2*np.cos(2*np.pi*(np.arange(3)+phi)/3));co=np.fft.fft(vals)/3
 P=pauli(x,z,V);return co[0]*V+co[1]*P+co[2]*pauli(x,z,P)
a2=np.zeros(7,dtype=int);b2=a2.copy();b2[1]=lz[1];b2[2]=1;a2[2]=1
c2=(-a2)%3;d2=(lz-b2)%3
assert (b2@c2-d2@a2)%3!=0
F=[];data=[]
for name,x,z,y,w in [('X',a,b,c,d),('Z',a2,b2,c2,d2)]:
 assert np.count_nonzero((x!=0)|(z!=0))==2 and np.count_nonzero((y!=0)|(w!=0))==2
 assert np.any(np.r_[Z@x,X@z]%3) and not np.any(np.r_[Z@(x+y),X@(z+w)]%3)
 for phase in [0,1]:
  A=Hphi(x,z,0,W);B=Hphi(y,w,phase,W)
  assert max(np.linalg.norm(W.conj().T@A),np.linalg.norm(W.conj().T@B))<1e-12
  Q=W.conj().T@(Hphi(x,z,0,B)-Hphi(y,w,phase,A));assert np.linalg.norm(Q+Q.conj().T)<1e-12
  F.append(Q)
  # One small plaquette, overlap holonomy convergence.
  h=.005;n=16;coords=[(h*i/n,0) for i in range(n)]+[(h,h*i/n) for i in range(n)]+[(h*(1-i/n),h) for i in range(n)]+[(0,h*(1-i/n)) for i in range(n)]
  Ws=[Uphi(x,z,0,s,Uphi(y,w,phase,t,W)) for s,t in coords]
  V=np.eye(3,dtype=complex)
  for i in range(len(Ws)):V=V@polar(Ws[i].conj().T@Ws[(i+1)%len(Ws)])[0]
  from scipy.linalg import logm
  data.append(dict(logical=name,phase=phase,norm=float(np.linalg.norm(Q)),loop_error=float(np.linalg.norm(logm(V)/h**2-Q)),supportA=np.flatnonzero((x!=0)|(z!=0)).tolist(),supportB=np.flatnonzero((y!=0)|(w!=0)).tolist()))
def rv(M):return np.r_[M.real.ravel(),M.imag.ravel()]
basis=[];flat=[]
def add(M):
 v=rv(M)
 for u in flat:v-=u@v*u
 n=np.linalg.norm(v)
 if n>1e-9:
  v/=n;flat.append(v);basis.append(v[:9].reshape(3,3)+1j*v[9:].reshape(3,3))
for M in F:add(M)
hist=[len(basis)]
while True:
 old=list(basis)
 for i,A in enumerate(old):
  for B in old[:i]:add(A@B-B@A)
 hist.append(len(basis))
 if len(old)==len(basis):break
assert len(basis)==8 and all(abs(np.trace(M))<1e-10 for M in basis)
print('RESULT '+json.dumps(dict(rows=data,lie_rank_history=hist,scope='Supplied two-parameter deformations of seven-qutrit CSS projector; numerical Lie closure su3 from four exact Pauli-derived curvatures. Not fault-tolerant physical gates or emergence of gravity.')),flush=True)
