"""FCC x time high-order Wilson-overlap with non-Abelian static links.
Finite-volume vectorlike overlap diagnostic, not a dynamical chiral gauge measure.
"""
import numpy as np,itertools as it
from scipy.linalg import expm,eigh
from scipy.sparse import coo_matrix,eye,kron
rng=np.random.default_rng(12879)
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
gamma=[np.kron(X,a) for a in [X,Y,Z]]+[np.kron(Y,I)]
g5=gamma[0]@gamma[1]@gamma[2]@gamma[3]
assert np.allclose(g5@g5,np.eye(4))
B=np.array([[0,1,1],[1,0,1],[1,1,0]],int)
R=np.array([np.eye(3)[i]+e*np.eye(3)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
dirs=[tuple(np.rint(np.linalg.solve(B,r)).astype(int))+(0,) for r in R]+[(0,0,0,1)]
lam=.75;mu=.30;L=3;pts=np.array(list(it.product(range(L),repeat=4)));N=len(pts);lookup={tuple(v):i for i,v in enumerate(pts)}
def funcs(t):
 u=np.sin(t);c=np.cos(t)
 return u*(1+u*u/6+3*u**4/40),2/3-c+c**3/3
def free(th):
 d,w=funcs(R@np.linalg.solve(B.T,th[:3]));dt,wt=funcs(th[3]);p=np.r_[R.T@d/4,dt]
 W=lam*sum(w)/(2*np.sqrt(6))+lam*wt/2
 return np.sqrt(p@p+(W-mu)**2)
mn=min(free(np.array(th)) for th in it.product(np.linspace(-np.pi,np.pi,19),repeat=4))
print('sampled free BZ kernel gap',mn,flush=True)
def shift(a,c,kind,eps):
 a=np.array(a);j=np.array([lookup[tuple((v+a)%L)] for v in pts]);blocks=[]
 for v in pts:
  # commuting diagonal torus flux; direct straight link in primitive coords.
  y=v+a;theta=2*np.pi/L**2*sum((v[i]+a[i]/2)*a[k]-L*(y[i]//L)*y[k] for i,k in [(0,1),(2,3)])
  Q=np.diag(np.exp(1j*theta*np.array([1,-1]+[0]*(c-2)))) if kind=='flux' else np.eye(c)
  z=rng.normal(size=(c,c))+1j*rng.normal(size=(c,c));z=(z+z.conj().T)/2;z-=np.trace(z)*np.eye(c)/c
  z/=max(np.linalg.norm(z,2),1e-10);blocks.append(expm(1j*eps*z)@Q)
 blocks=np.array(blocks)
 row=(j[:,None,None]*c+np.arange(c)[None,:,None])*np.ones((1,1,c),int)
 col=(np.arange(N)[:,None,None]*c+np.arange(c)[None,None,:])*np.ones((1,c,1),int)
 return coo_matrix((blocks.ravel(),(row.ravel(),col.ravel())),shape=(N*c,N*c)).tocsr()
def kernel(Us,c):
 n=N*c;P=[0]*4;W=0
 for j,U in enumerate(Us):
  C=(U+U.conj().T)/2
  D=sum(a*(U**k-U.conj().T**k)/(2j) for a,k in zip([75/64,-25/384,3/640],[1,3,5]))
  w=2*eye(n)/3-C+C**3/3
  if j<6:
   for i in range(3):P[i]+=R[j,i]*D/4
   W+=lam*w/(2*np.sqrt(6))
  else:P[3]=D;W+=lam*w/2
 A=sum(kron(1j*gamma[i],P[i]) for i in range(4))+kron(np.eye(4),W-mu*eye(n))
 G=kron(g5,eye(n)).tocsr();H=(G@A).toarray()
 assert np.linalg.norm(H-H.conj().T)<1e-9
 return H,G.toarray()
for c,kind,eps in [(2,'trivial',.035),(3,'trivial',.035),(2,'flux',0),(2,'flux',.02)]:
 Us=[shift(a,c,kind,eps) for a in dirs];H,G=kernel(Us,c)
 ev,V=eigh(H,check_finite=False);gap=min(abs(ev));assert gap>1e-8
 S=(V*np.sign(ev))@V.conj().T;D=np.eye(len(H))+G@S
 idx=-int(round(sum(np.sign(ev))/2))
 gw=np.linalg.norm(G@D+D@G-D@G@D)/np.sqrt(len(H))
 assert gw<1e-9
 # Exact site gauge covariance of Wilson kernel with random SU(c) rotations.
 mats=[]
 for _ in pts:
  z=rng.normal(size=(c,c))+1j*rng.normal(size=(c,c));z=(z+z.conj().T)/2;z-=np.trace(z)*np.eye(c)/c;mats.append(expm(.3j*z))
 from scipy.sparse import block_diag
 Q=block_diag(mats).tocsr();Q4=kron(np.eye(4),Q).toarray()
 H1,_=kernel([Q@u@Q.conj().T for u in Us],c)
 assert np.linalg.norm(H1-Q4@H@Q4.conj().T)/np.sqrt(len(H))<1e-10
 print('SU',c,kind,eps,'gap',gap,'index',idx,'GW residual',gw,flush=True)
 # Locality diagnostic: sign polynomial error bound from binomial series
 # H/sqrt(H²); rescale by max |ev|. Finite-volume measured gap only.
 ratio=1-(gap/max(abs(ev)))**2
 print('binomial locality convergence ratio',ratio,flush=True)
print('PASS finite static nonabelian overlap identities; no chiral measure or continuum anomaly conclusion')
