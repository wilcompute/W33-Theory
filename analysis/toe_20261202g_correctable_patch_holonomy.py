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
HA=H(a,b,W);HB=H(c,d,W);single=max(np.linalg.norm(W.conj().T@HA),np.linalg.norm(W.conj().T@HB))
F=W.conj().T@(H(a,b,HB)-H(c,d,HA));assert single<1e-12 and np.linalg.norm(F)>1
rows=[]
for h in [.1,.05,.02,.01,.005]:
 n=16;coords=[(h*i/n,0) for i in range(n)]+[(h,h*i/n) for i in range(n)]+[(h*(1-i/n),h) for i in range(n)]+[(0,h*(1-i/n)) for i in range(n)]
 Ws=[U(a,b,s,U(c,d,t,W)) for s,t in coords]
 V=np.eye(3,dtype=complex)
 for i in range(len(Ws)):V=V@polar(Ws[i].conj().T@Ws[(i+1)%len(Ws)])[0]
 from scipy.linalg import logm
 L=logm(V)/h**2
 rows.append(dict(h=h,curvature_error=float(np.linalg.norm(L-F)),opposite_error=float(np.linalg.norm(L+F)),holonomy_distance=float(np.linalg.norm(V-np.eye(3)))))
print('RESULT '+json.dumps(dict(a=a.tolist(),b=b.tolist(),c=c.tolist(),d=d.tolist(),phase=int((b@c-d@a)%3),single_projection=float(single),curvature_norm=float(np.linalg.norm(F)),curvature_real=F.real.tolist(),curvature_imag=F.imag.tolist(),rows=rows,scope='Exact CSS Pauli support and syndrome test plus finite 2187D code-frame Berry holonomy. Local pair controls individually correctable but overlapping union logical; geometric code deformation supplied, no dynamical adiabatic protection or graviton.')),flush=True)
