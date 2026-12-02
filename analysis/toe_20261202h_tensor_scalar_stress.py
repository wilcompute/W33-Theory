import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,itertools,json
pairs=list(itertools.combinations_with_replacement(range(3),2));B=np.array([np.array([[int((a,b)==(i,j) or (b,a)==(i,j)) for b in range(3)] for a in range(3)]) for i,j in pairs])
def sym(k):
 q=2*np.sin(np.array(k)/2);P=(q@q)*np.eye(3)-np.outer(q,q)
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])));V=np.diag(np.exp(-.5j*np.array(k)))
 G=np.array([[q[i]*int(j==a)+q[j]*int(i==a) for a in range(3)] for i,j in pairs])
 C=np.einsum('ij,aij->a',P,B)[None,:]
 return U.conj().T@(1j*G)@V,C@U
N=7;g=[];c=[]
for k in itertools.product(range(N),repeat=3):
 a,b=sym(2*np.pi*np.array(k)/N);g.append(a);c.append(b)
def terms(v,shape):
 v=np.fft.fftn(np.array(v).reshape((N,)*3+shape),axes=(0,1,2))/N**3
 assert np.max(abs(v-np.rint(v.real)))<1e-9
 return [(tuple(i if i<=N//2 else i-N for i in k),np.rint(v[k].real).astype(np.int64)) for k in itertools.product(range(N),repeat=3) if np.max(abs(v[k]))>.1]
G,C=terms(g,(6,3)),terms(c,(1,6))
def rref(A,p):
 A=A.copy()%p;n=0;pv=[]
 for j in range(A.shape[1]):
  v=np.flatnonzero(A[n:,j])
  if not len(v):continue
  i=n+v[0];A[[n,i]]=A[[i,n]];A[n]=A[n]*pow(int(A[n,j]),-1,p)%p
  z=A[:,j].copy();z[n]=0;A=(A-z[:,None]*A[n])%p;pv.append(j);n+=1
  if n==len(A):break
 return n,A[:n],pv
def make(L,terms,m,n):
 pts=list(itertools.product(range(L),repeat=3));idx={a:i for i,a in enumerate(pts)};A=np.zeros((m*len(pts),n*len(pts)),dtype=np.int64)
 for a,i in idx.items():
  for k,B in terms:
   j=idx[tuple((x+y)%L for x,y in zip(a,k))];A[m*i:m*i+m,n*j:n*j+n]+=B
 return A

# Weakly invariant canonical Fierz-Pauli shears on the exact prior CSS code.
M=np.diag([1 if i==j else 2 for i,j in pairs]);t=np.array([int(i==j) for i,j in pairs])
Ac=(2*np.linalg.inv(M)-np.outer(t,t)).astype(np.int64)
def kin(k):
 U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])));return U.conj().T@Ac@U
A=terms([kin(2*np.pi*np.array(k)/N) for k in itertools.product(range(N),repeat=3)],(6,6))
def fp(k):
 q=2*np.sin(np.array(k)/2);r=q@q;I=np.eye(3);U=np.diag(np.exp(-.5j*np.array([k[i]+k[j] for i,j in pairs])))
 def f(h):
  v=h@q;R=r*h-np.outer(q,v)-np.outer(v,q)+np.outer(q,q)*np.trace(h)+I*(q@v-r*np.trace(h))
  return np.array([R[i,j] for i,j in pairs])
 return U.conj().T@M@np.column_stack([f(h) for h in B])@U
K=terms([fp(2*np.pi*np.array(k)/N) for k in itertools.product(range(N),repeat=3)],(6,6))
def conv(P,Q,star=False):
 out={}
 for a,X in P:
  for b,Y in Q:
   z=tuple(x-y if star else x+y for x,y in zip(a,b));out[z]=out.get(z,0)+X@(Y.T if star else Y)
 return {k:v for k,v in out.items() if np.any(v)}
AC=conv(A,C,True)
F=[((0,0,0),-np.ones((3,1),dtype=int))]+[(tuple(int(i==j) for i in range(3)),np.eye(3,dtype=int)[:,j:j+1]) for j in range(3)]
assert not conv(K,G)
assert all(np.array_equal(AC[k],v) for k,v in conv(G,F).items()) and AC.keys()==conv(G,F).keys()
assert all(np.array_equal(X,Y.T) for a,X in K for b,Y in K if tuple(-x for x in a)==b)
def null(A,p):
 r,R,piv=rref(A,p);free=[i for i in range(A.shape[1]) if i not in piv];V=np.zeros((A.shape[1],len(free)),dtype=np.int64);V[free,np.arange(len(free))]=1
 V[piv,:]=-R[:,free]%p
 return V

from scipy.sparse import csr_matrix
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261202);c2=2.
def plus(f,i):return np.roll(f,-1,axis=i)
def minus(f,i):return np.roll(f,1,axis=i)
def back(f,i):return f-minus(f,i)
def forward(f,i):return plus(f,i)-f
def currents(phi,pi,m2,lam=0.):
 u=[forward(phi,i) for i in range(3)]
 dpi=c2*sum(back(v,i) for i,v in enumerate(u))-m2*phi-lam*phi**3
 e=.5*pi*pi+.5*m2*phi*phi+.25*lam*phi**4+c2*.25*sum(v*v+minus(v*v,i) for i,v in enumerate(u))
 J=[c2*.5*(pi+plus(pi,i))*u[i] for i in range(3)]
 edot=pi*dpi+(m2*phi+lam*phi**3)*pi+c2*.5*sum(v*forward(pi,i)+minus(v*forward(pi,i),i) for i,v in enumerate(u))
 Jdot=[c2*.5*((dpi+plus(dpi,i))*u[i]+(pi+plus(pi,i))*forward(pi,i)) for i in range(3)]
 S={}
 V=.5*m2*phi**2+.25*lam*phi**4
 for i,j in pairs:
  if i==j:
   S[i,i]=c2*(.5*plus(pi*pi,i)-plus(V,i)+c2*.5*u[i]*plus(u[i],i)-c2*.25*sum(plus(u[a]**2+minus(u[a]**2,a),i) for a in range(3) if a!=i))
  else:S[i,j]=c2*c2*.25*(u[i]+plus(u[i],j))*(u[j]+plus(u[j],i))
 f=np.stack([S[i,j]/(2 if i==j else 1) for i,j in pairs],axis=-1)
 resid=[Jdot[i]-sum(back(S[min(i,j),max(i,j)],j) for j in range(3)) for i in range(3)]
 expected=[-c2*lam*.25*u[i]**3*(phi+plus(phi,i)) for i in range(3)]
 assert max(np.max(abs(r-e)) for r,e in zip(resid,expected))<1e-10
 return e,np.stack(J,axis=-1),f,edot,np.stack(Jdot,axis=-1),dpi,np.stack(resid,axis=-1)
rows=[]
for L in [4,8,12]:
 for m2 in [0.,.7,3.]:
  for lam in [0.,.3]:
   phi=rng.normal(size=(L,)*3);pi=rng.normal(size=phi.shape)
   e,J,f,ed,Jd,dpi,res=currents(phi,pi,m2,lam)
   rows.append(dict(L=L,m2=m2,quartic=lam,energy_residual=float(np.max(abs(ed-sum(back(J[...,i],i) for i in range(3))))),momentum_residual=float(np.max(abs(res))),global_momentum_derivative=np.sum(Jd,axis=(0,1,2)).tolist()))
# Full local forced gravity + free scalar integration, independent ODE and constraint evaluation.
L=4;shape=(L,)*3;V=L**3;n=6*V;G0=make(L,G,6,3);C0=make(L,C,1,6);K0=csr_matrix(make(L,K,6,6).astype(float));A0=csr_matrix(make(L,A,6,6).astype(float));F0=make(L,F,3,1);coupling=.02;m2=.7
phi=.2*rng.normal(size=shape);pi=.2*rng.normal(size=shape)
def sources(phi,pi):
 e,J,f,ed,Jd,dpi,res=currents(phi,pi,m2)
 rho=coupling*(e-e.mean()).ravel();j=coupling*(-J+J.mean(axis=(0,1,2))).ravel();return rho,j,coupling*f.ravel(),dpi,ed,Jd
rho,j,f,dpi,ed,Jd=sources(phi,pi)
assert np.max(abs(F0.T@j-coupling*ed.ravel()))<1e-12
assert np.max(abs(G0.T@f+coupling*Jd.ravel()))<1e-12
h=np.linalg.lstsq(C0,rho,rcond=1e-10)[0];p=np.linalg.lstsq(G0.T,j,rcond=1e-10)[0]
y0=np.r_[phi.ravel(),pi.ravel(),h,p]
def ode(t,y):
 phi=y[:V].reshape(shape);pi=y[V:2*V].reshape(shape);h=y[2*V:2*V+n];p=y[2*V+n:];rho,j,f,dpi,ed,Jd=sources(phi,pi)
 return np.r_[pi.ravel(),dpi.ravel(),A0@p,-K0@h+f]
sol=solve_ivp(ode,(0,8),y0,rtol=1e-10,atol=1e-12,t_eval=np.linspace(0,8,33),method='DOP853');assert sol.success
checks=[]
for t,y in zip(sol.t,sol.y.T):
 phi=y[:V].reshape(shape);pi=y[V:2*V].reshape(shape);h=y[2*V:2*V+n];p=y[2*V+n:];rho,j,*_=sources(phi,pi)
 checks.append(dict(t=float(t),scalar_constraint=float(np.max(abs(C0@h-rho))),momentum_constraint=float(np.max(abs(G0.T@p-j))),tensor_amplitude=float(np.linalg.norm(h))))
assert max(max(r['scalar_constraint'],r['momentum_constraint']) for r in checks)<1e-8
print('RESULT '+json.dumps(dict(rows=rows,checks=checks,scope='Exact local symmetric staggered free-scalar stress continuity; continuous-time one-way sourced linear tensor evolution, mean-subtracted periodic sources. Quartic potential breaks fixed energy-flux momentum conservation by exact trapezoid error. No backreaction or Newton coupling derivation.')),flush=True)
