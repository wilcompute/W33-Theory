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

def grad_stress(h,phi,pi,m2):
 u=[forward(phi,i) for i in range(3)];du=[np.zeros_like(phi) for _ in range(3)];gphi=np.zeros_like(phi);gpi=np.zeros_like(pi)
 for a,(i,j) in enumerate(pairs):
  w=h[...,a]/(2 if i==j else 1)
  if i==j:
   w0=minus(w,i);gpi+=c2*w0*pi;gphi-=c2*m2*w0*phi
   du[i]+=.5*c2*c2*(w*plus(u[i],i)+minus(w*u[i],i))
   for b in range(3):
    if b!=i:du[b]-=.5*c2*c2*u[b]*(w0+plus(w0,b))
  else:
   v=.25*c2*c2*w*(u[j]+plus(u[j],i));du[i]+=v+minus(v,j)
   v=.25*c2*c2*w*(u[i]+plus(u[i],j));du[j]+=v+minus(v,i)
 gphi+=sum(minus(v,i)-v for i,v in enumerate(du))
 return gphi,gpi
L=4;shape=(L,)*3;V=L**3;n=6*V;G0=make(L,G,6,3);C0=make(L,C,1,6);K0=csr_matrix(make(L,K,6,6).astype(float));A0=csr_matrix(make(L,A,6,6).astype(float));F0=make(L,F,3,1);m2=.7
phi=.2*rng.normal(size=shape);pi=.2*rng.normal(size=shape);hw=.02*rng.normal(size=shape+(6,))
a,b=grad_stress(hw,phi,pi,m2);v=rng.normal(size=shape);w=rng.normal(size=shape)
def fun(phi,pi):return np.sum(hw*currents(phi,pi,m2)[2])
eps=1e-4;gradient_error=abs((fun(phi+eps*v,pi+eps*w)-fun(phi-eps*v,pi-eps*w))/(2*eps)-np.sum(a*v+b*w))
assert gradient_error<1e-10
# Supply a nonzero free physical TT wave, chosen so constraints vanish exactly.
hfree=np.zeros(shape+(6,));x=np.arange(L)[:,None,None];hfree[...,pairs.index((1,1))]=.02*np.cos(2*np.pi*x/L);hfree[...,pairs.index((2,2))]=-.02*np.cos(2*np.pi*x/L);hfree=hfree.ravel()
assert np.max(abs(C0@hfree))<1e-12
def data(phi,pi):
 e,J,f,ed,Jd,dpi,res=currents(phi,pi,m2)
 return (e-e.mean()).ravel(),(-J+J.mean(axis=(0,1,2))).ravel(),f.ravel(),dpi,e
rho,j,*_=data(phi,pi)
hs=np.linalg.lstsq(C0,rho,rcond=1e-10)[0];ps=np.linalg.lstsq(G0.T,j,rcond=1e-10)[0]
phi0=phi.copy();pi0=pi.copy()
rows=[]
for g0 in [.02,.01,.005,.0025]:
 y0=np.r_[phi0.ravel(),pi0.ravel(),hfree+g0*hs,g0*ps]
 def ode(t,y):
  phi=y[:V].reshape(shape);pi=y[V:2*V].reshape(shape);h=y[2*V:2*V+n];p=y[2*V+n:];rho,j,f,dpi,e=data(phi,pi)
  gphi,gpi=grad_stress(h.reshape(shape+(6,)),phi,pi,m2)
  return np.r_[(pi-g0*gpi).ravel(),(dpi+g0*gphi).ravel(),A0@p,-K0@h+g0*f]
 sol=solve_ivp(ode,(0,2),y0,rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,2,17),method='DOP853');assert sol.success
 checks=[]
 for t,y in zip(sol.t,sol.y.T):
  phi=y[:V].reshape(shape);pi=y[V:2*V].reshape(shape);h=y[2*V:2*V+n];p=y[2*V+n:];rho,j,f,dpi,e=data(phi,pi)
  E=float(e.sum()+.5*h@(K0@h)+.5*p@(A0@p)-g0*h@f)
  checks.append(dict(t=float(t),scalar=float(np.max(abs(C0@h-g0*rho))),momentum=float(np.max(abs(G0.T@p-g0*j))),energy=E))
 assert max(checks[0]['scalar'],checks[0]['momentum'])<1e-12
 row=dict(coupling=g0,max_scalar=max(r['scalar'] for r in checks),max_momentum=max(r['momentum'] for r in checks),max_energy_drift=max(abs(r['energy']-checks[0]['energy']) for r in checks),checks=checks)
 rows.append(row)
print('RESULT '+json.dumps(dict(rows=rows,gradient_error=float(gradient_error),scope='Reciprocal canonical Hamiltonian H_g+H_m-g h.f, with supplied free scalar stress, real linear tensor gravity and mean-subtracted periodic constraints. Approximate first-order consistency, not full first-class interacting gravity.' )),flush=True)
