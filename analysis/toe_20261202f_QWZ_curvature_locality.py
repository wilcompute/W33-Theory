import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np,json
from scipy.linalg import eigh
rng=np.random.default_rng(120226)
# Non-W33 comparator: local gapped Chern insulator with weak random compact U1 links.
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1])
rows=[]
for L in [10,16]:
 for m in [-1.,3.]:
  N=L*L;I=np.eye(N);H=np.kron(I,m*sz).astype(complex);links=[]
  def idx(x,y):return (x%L)*L+y%L
  for x in range(L):
   for y in range(L):
    a=idx(x,y)
    for mu,T in enumerate([(sz-1j*sx)/2,(sz-1j*sy)/2]):
     b=idx(x+(mu==0),y+(mu==1));B=T*np.exp(1j*rng.uniform(-.04,.04))
     sl=slice(2*a,2*a+2);tl=slice(2*b,2*b+2);H[sl,tl]+=B;H[tl,sl]+=B.conj().T
     links.append((a,b,B,mu))
  e,U=eigh(H);V=U[:,e<0];W=U[:,e>0];gap=e[e>0][None,:]-e[e<0][:,None]
  def d(e):
   a,b,B,_=links[e];sl=slice(2*a,2*a+2);tl=slice(2*b,2*b+2);B=1j*B
   return (V[sl].conj().T@B@W[tl]+V[tl].conj().T@B.conj().T@W[sl])/gap
  def dd(a,b):
   x,y=divmod(a,L);u,v=divmod(b,L);return min(abs(x-u),L-abs(x-u))+min(abs(y-v),L-abs(y-v))
  X=d(0);hist={}
  for i,(a,b,B,mu) in enumerate(links):
   dist=min(dd(a,0),dd(a,L),dd(b,0),dd(b,L));F=2*np.imag(np.vdot(X,d(i)));hist.setdefault(dist,[]).append(F)
  vals=[dict(distance=int(k),count=len(v),rms=float(np.sqrt(np.mean(np.array(v)**2))),max=float(max(abs(np.array(v))))) for k,v in sorted(hist.items())]
  row=dict(L=L,m=m,gap=float(min(abs(e))),distances=vals);rows.append(row);print('LOCALITY',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,scope='Non-W33 2D QWZ single-particle comparator with local phase derivatives and random weak link fields; finite samples not volume uniform proof or SM current.')),flush=True)
