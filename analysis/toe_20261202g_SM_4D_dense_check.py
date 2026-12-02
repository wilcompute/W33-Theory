import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np,itertools,json
from scipy.linalg import expm
rng=np.random.default_rng(20261203)
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
g=[np.kron(s[0],a) for a in s]+[np.kron(s[1],np.eye(2))]
g5=np.kron(s[2],np.eye(2));I=np.eye(4)
def gen():
 A=np.zeros((5,5),complex)
 for a,b in [(0,3),(3,5)]:
  Z=rng.normal(size=(b-a,b-a))+1j*rng.normal(size=(b-a,b-a));A[a:b,a:b]=(Z+Z.conj().T)/2
 A-=np.trace(A)*np.eye(5)/5
 return A/np.linalg.norm(A,2)
U=np.array([expm(1j*.04*gen()) for j in range(4)])
T=[gen(),gen()];pairs=list(itertools.combinations(range(5),2))
blocks=[('bar5',[(i,) for i in range(3)]),('bar5',[(i,) for i in range(3,5)]),('10',[a for a in pairs if a[1]<3]),('10',[a for a in pairs if a[0]<3<=a[1]]),('10',[(3,4)])]
def rep(U,typ,inds):
 if typ=='bar5':return U.conj()[np.ix_([i[0] for i in inds],[i[0] for i in inds])]
 return np.array([[np.linalg.det(U[np.ix_(a,b)]) for b in inds] for a in inds])
def dr(U,V,typ,inds):
 if typ=='bar5':return V.conj()[np.ix_([i[0] for i in inds],[i[0] for i in inds])]
 return np.array([[V[a[0],b[0]]*U[a[1],b[1]]+U[a[0],b[0]]*V[a[1],b[1]]-V[a[0],b[1]]*U[a[1],b[0]]-U[a[0],b[1]]*V[a[1],b[0]] for b in inds] for a in inds])
rows=[]
for L in [2]:
 coords=np.array(list(itertools.product(range(L),repeat=4)));N=len(coords);phase=np.exp(2j*np.pi*coords/L)
 total=np.zeros((L,)*4,complex);gaps=[];direct=np.zeros(N)
 for typ,inds in blocks:
  d=len(inds);H=np.broadcast_to(np.kron(3*g5,np.eye(d)),(N,4*d,4*d)).astype(complex).copy()
  for j in range(4):
   M=np.kron(g5@(-I+g[j])/2,rep(U[j],typ,inds));Q=phase[:,j,None,None]*M;H+=Q+Q.conj().transpose(0,2,1)
  ev,V=np.linalg.eigh(H);a=2*d;assert np.all(ev[:,:a]<0) and np.all(ev[:,a:]>0)
  gaps.append(float(np.min(abs(ev))))
  W=V[:,:,a:];Vm=V[:,:,:a].conj().transpose(0,2,1)
  # Reference local phase tangent on direction 0, other on direction 1.
  B=[np.kron(g5@(-I+g[j])/2,dr(U[j],1j*T[j]@U[j],typ,inds)) for j in range(2)]
  acc=np.zeros(N,complex)
  for i,k in enumerate(coords):
   gap=ev[:,None,a:]-ev[i,:a][None,:,None]
   dx=[]
   for j in range(2):
    M=phase[:,j,None,None]*B[j]+phase[i,j].conj()*B[j].conj().T
    dx.append((Vm[i]@M@W)/gap)
   value=np.sum(dx[0].conj()*dx[1],axis=(1,2))
   off=(coords-k)%L;flat=np.ravel_multi_index(off.T,(L,)*4)
   acc[flat]+=value
  total+=acc.reshape((L,)*4)/(N*N)
  # Independent real-space dense construction.
  idx={tuple(c):i for i,c in enumerate(coords)};nbr=np.array([[idx[tuple((c+np.eye(4,dtype=int)[j])%L)] for j in range(4)] for c in coords]);r=4*d
  full=np.kron(np.eye(N),np.kron(3*g5,np.eye(d))).astype(complex)
  def insert(M,x,j,A):
   y=nbr[x,j];a=slice(r*x,r*(x+1));b=slice(r*y,r*(y+1));M[a,b]+=A;M[b,a]+=A.conj().T
  for x in range(N):
   for j in range(4):insert(full,x,j,np.kron(g5@(-I+g[j])/2,rep(U[j],typ,inds)))
  ef,Vf=np.linalg.eigh(full);p=ef>0;vf=Vf[:,~p];wf=Vf[:,p];de=ef[p][None,:]-ef[~p][:,None]
  A=np.zeros_like(full);insert(A,0,0,B[0]);X=(vf.conj().T@A@wf)/de
  for x in range(N):
   A=np.zeros_like(full);insert(A,x,1,B[1]);Y=(vf.conj().T@A@wf)/de
   direct[x]+=2*np.imag(np.vdot(X,Y))
 F=2*np.imag(np.fft.ifftn(total)*N)
 err=float(max(abs(direct-F.ravel())));assert err<1e-12;print('DENSE_CHECK',err,flush=True)
 # reverse order curvature is negative automatically; no claim exact measure current.
 ds=np.minimum(coords,L-coords).sum(axis=1)
 vals=[dict(distance=int(j),count=int(sum(ds==j)),rms=float(np.sqrt(np.mean(F.ravel()[ds==j]**2))),maximum=float(max(abs(F.ravel()[ds==j])))) for j in sorted(set(ds))]
 row=dict(dense_error=err,L=L,volume=N,min_gap=min(gaps),distances=vals,curvature=F.ravel().tolist())
 rows.append(row);print('PROGRESS',json.dumps({k:v for k,v in row.items() if k!='curvature'}),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,noncommuting_norm=float(np.linalg.norm(U[0]@U[1]-U[1]@U[0])),analytic_gap_lower=.36,scope='Independent dense real-space replay of 4D hypercubic Wilson comparator, full 5bar+10 SM quotient noncommuting constant links and local independently varying link derivatives; exact Fourier block expression, not native refinement or complete gauge current.')),flush=True)
