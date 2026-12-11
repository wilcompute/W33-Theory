"""Outside experiment 3: reversible exchange clock vs thermodynamic arrow.
Finite quantum collisions, exact entropy ledger and reversal.
Known thermal-operation identity independently verified."""
import numpy as np,itertools as it
from scipy.linalg import eigvalsh
from scipy.special import xlogy
beta=1.2;tau=np.diag([1,np.exp(-beta)]);tau/=np.trace(tau)
psi=np.array([np.sqrt(.2),np.sqrt(.8)]);s0=np.outer(psi,psi)
def entropy(r):
 e=np.maximum(eigvalsh((r+r.conj().T)/2),0);return -sum(xlogy(e,e))
def kronall(v):
 z=np.array([[1.]])
 for a in v:z=np.kron(z,a)
 return z
def marg(r,n):
 d=2**(n-1);z=r.reshape(2,d,2,d)
 return np.trace(z,axis1=1,axis2=3),np.trace(z,axis1=0,axis2=2)
def setup(n):
 rho=kronall([s0]+[tau]*(n-1));num=np.array([i.bit_count() for i in range(2**n)])
 bath=np.array([(i%(2**(n-1))).bit_count() for i in range(2**n)])
 swaps=[]
 for j in range(1,n):
  perm=[]
  for i in range(2**n):
   a=(i>>(n-1))&1;b=(i>>(n-1-j))&1
   perm.append(i^((a^b)*(1<<(n-1)))^((a^b)*(1<<(n-1-j))))
  swaps.append(np.eye(2**n)[perm])
 return rho,num,bath,swaps
angle=np.pi/8
def U(S):return np.cos(angle)*np.eye(len(S))-1j*np.sin(angle)*S
def ledger(r,r0,n,bath):
 a,b=marg(r,n);a0,b0=marg(r0,n)
 de=(np.diag(r-r0).real@bath);ss=entropy(a)-entropy(a0)+beta*de
 I=entropy(a)+entropy(b)-entropy(r);D=entropy(b0)-entropy(b)+beta*de
 assert abs(ss-I-D)<1e-10 and ss>=-1e-10
 return ss,I,D,a
# Fresh collision channel has monotone D(rho||tau), exact exponential
# population relaxation and contraction of coherence.
r=s0.copy();z=[]
for j in range(32):
 w=U(np.eye(4)[[0,2,1,3]]);out=w@np.kron(r,tau)@w.conj().T;r,_=marg(out,2)
 rel=-entropy(r)-np.trace(r@np.diag(np.log(np.diag(tau)))).real
 z.append(rel)
 assert abs(r[1,1].real-(tau[1,1]+np.cos(angle)**(2*(j+1))*(s0[1,1]-tau[1,1])))<1e-12
assert np.all(np.diff(z)<=1e-12)
print('fresh bath relative entropy after 1,8,32',*[z[j-1] for j in [1,8,32]])
# Same microscopic exchange with one reused bath: exact recurrence at8.
for n,steps in [(2,8),(5,16)]:
 r0,num,bath,swaps=setup(n);r=r0.copy();seq=[U(swaps[j%(n-1)]) for j in range(steps)]
 values=[]
 for j,u in enumerate(seq):
  assert np.linalg.norm(u*num[None,:]-num[:,None]*u)<1e-12
  r=u@r@u.conj().T
  ss,I,D,a=ledger(r,r0,n,bath);values.append(ss)
  if j in [0,3,7,15]:print('finite bath',n-1,'step',j+1,'entropy production',ss,'mutual info',I,'bath relative entropy',D,'system excited',a[1,1].real)
 if n==2:assert np.linalg.norm(r-r0)<1e-12 and abs(values[-1])<1e-12
 assert min(np.diff(values))<0
 for u in seq[::-1]:r=u.conj().T@r@u
 assert np.linalg.norm(r-r0)<1e-11
print('PASS exact energy conservation, global reversibility, entropy ledger; fresh reservoir assumption supplies arrow')
