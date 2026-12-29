"""Split-step two-Weyl walk with reciprocal quantum Z3 links and U1 flux spectral flow."""
import numpy as np, scipy.sparse as sp
import itertools,math,json
from scipy.optimize import brentq
rng=np.random.default_rng(20261229)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]).astype(complex)
sigma=[X,Y,Z];theta=.09
# all terms (axis, sin Pauli, sign, strength, time fraction); axis=-1 is onsite 2Z.
seq=[(0,X,1,1,.5),(1,Y,1,1,.5),(-1,Z,0,2,.5),
     (2,X,1,.5,.5),(2,X,-1,.5,1),(2,X,1,.5,.5),(-1,Z,0,2,.5),(1,Y,1,1,.5),(0,X,1,1,.5)]
def h(k):
 return np.array([np.sin(k[0]),np.sin(k[1]),2-np.sum(np.cos(k))])
def walk(k,t=theta):
 u=I.copy()
 for j,p,s,m,f in seq:
  H=Z if j<0 else s*np.sin(k[j])*p-np.cos(k[j])*Z
  u=u@(np.cos(t*m*f)*I-1j*np.sin(t*m*f)*H)
 return u
def bvec(u):return np.array([np.real(.5j*np.trace(p@u)) for p in sigma])
def b(k,t=theta):return bvec(walk(k,t))/t
def deriv(k,t=theta,eps=1e-6):
 return np.column_stack([(b(k+eps*np.eye(3)[i],t)-b(k-eps*np.eye(3)[i],t))/(2*eps) for i in range(3)])
def dtor(k):
 k=(k+np.pi)%(2*np.pi)-np.pi
 zz=min(abs(k[2]-np.pi/2),abs(k[2]+np.pi/2))
 return np.sqrt(k[0]**2+k[1]**2+zz**2)
# analytic certificate constants
c=2/(3*np.pi);err=np.sqrt(3)*(np.cosh(5*theta)-1)
thr=np.arccosh(1+c/np.sqrt(3))/5
assert err<c and 5*theta<2
nodes=[]
# Chern flux via triangle solid angles of eigenspin vector on small enclosing sphere;
# cube triangulation, outward orientation, normalized b maps.
def flux(center,r,N=12):
 verts=np.linspace(-1.,1.,N+1)
 tot=0
 def v(axis,sign,x,y):
  vv=np.zeros(3);vv[axis]=sign
  vv[(axis+1)%3]=x;vv[(axis+2)%3]=y
  k=center+r*vv/np.linalg.norm(vv)
  d=b(k);return d/np.linalg.norm(d)
 def solid(a,b,c):
  return 2*np.arctan2(np.dot(a,np.cross(b,c)),1+np.dot(a,b)+np.dot(b,c)+np.dot(c,a))
 for ax in range(3):
  for sign in [-1,1]:
   for i,j in itertools.product(range(N),repeat=2):
    a=v(ax,sign,verts[i],verts[j]);bb=v(ax,sign,verts[i+1],verts[j]);cc=v(ax,sign,verts[i+1],verts[j+1]);dd=v(ax,sign,verts[i],verts[j+1])
    tot+=sign*(solid(a,bb,cc)+solid(a,cc,dd))
 return tot/(4*np.pi)
for z in [-np.pi/2,np.pi/2]:
 k=np.array([0.,0.,z]);res=float(np.max(abs(walk(k)-I)));J=deriv(k)
 assert res<1e-14
 fl=flux(k,.2)
 assert abs(fl-np.sign(z))<1e-10
 nodes.append(dict(k=k.tolist(),residual=res,Jacobian=J.tolist(),singularValues=np.linalg.svd(J,compute_uv=False).tolist(),chirality=float(np.linalg.det(J)),berryDegree=fl))
maxerr=0;maxunit=0;minratio=1e9;minh=1e9
for k in rng.uniform(-np.pi,np.pi,(6000,3)):
 d=dtor(k);hh=h(k);bb=b(k);u=walk(k)
 maxerr=max(maxerr,np.linalg.norm(bb-hh)/d)
 minratio=min(minratio,np.linalg.norm(bb)/d);minh=min(minh,np.linalg.norm(hh)/d)
 maxunit=max(maxunit,np.max(abs(u.conj().T@u-I)))
 assert np.linalg.norm(hh)>=c*d-1e-12
 assert np.linalg.norm(bb)>= (c-err)*d-1e-12
 assert np.linalg.norm(bb-hh)<=err*d+1e-12
# fixed background U1 magnetic flux one flux quantum on xy torus, z Bloch.
def magflow(L,fluxint):
 n=L*L;B=2*np.pi*fluxint/n
 rowsx=[];rowsy=[];cols=[];px=[];py=[]
 for x,y in itertools.product(range(L),repeat=2):
  cols.append(x*L+y);rowsx.append(((x+1)%L)*L+y);rowsy.append(x*L+(y+1)%L)
  px.append(np.exp(-1j*B*L*y) if x==L-1 else 1)
  py.append(np.exp(1j*B*x))
 tx=sp.csr_matrix((px,(rowsx,cols)),shape=(n,n));ty=sp.csr_matrix((py,(rowsy,cols)),shape=(n,n))
 hol=tx@ty@tx.conj().T@ty.conj().T
 ph=np.exp(-1j*B)
 # commutator sign depends on convention; calculate actual and assert uniform plaquette
 assert np.max(abs(hol.toarray()-ph*np.eye(n)))<1e-10
 eye=sp.eye(2*n,format='csr',dtype=complex)
 def fatt(j,p,s,m,f,kz):
  if j<0:HH=sp.kron(sp.eye(n),Z,format='csr')
  elif j==2:HH=sp.kron(sp.eye(n),s*np.sin(kz)*p-np.cos(kz)*Z,format='csr')
  else:
   T=[tx,ty][j];aa=(-Z-1j*s*p)/2
   HH=sp.kron(T,aa,format='csr')+sp.kron(T.conj().T,aa.conj().T,format='csr')
  return np.cos(theta*m*f)*eye-1j*np.sin(theta*m*f)*HH
 def kernel(kz):
  u=eye
  for j,p,s,m,f in seq:u=u@fatt(j,p,s,m,f,kz)
  # sign-equivalent exact sine-spectrum, no Floquet π crossing because product norm bound
  H=(u.conj().T-u)/(2j*theta)
  return H.toarray()
 grid=np.linspace(-np.pi,np.pi,65)
 counts=[];near=[]
 for kz in grid:
  ev=np.linalg.eigvalsh(kernel(kz));counts.append(int(np.count_nonzero(ev<0)));near.append(float(ev[np.argmin(abs(ev))]))
 jumps=[]
 for i in range(len(grid)-1):
  if counts[i+1]!=counts[i]:
   # root by binary search on count, no band-label assignment ambiguity
   lo,hi=grid[i],grid[i+1];leftCount=counts[i]
   for _ in range(26):
    mid=(lo+hi)/2
    if int(np.count_nonzero(np.linalg.eigvalsh(kernel(mid))<0))==leftCount:lo=mid
    else:hi=mid
   root=(lo+hi)/2
   def closest(kz):
    es=np.linalg.eigvalsh(kernel(kz));return es[np.argmin(abs(es))]
   slope=(closest(root+1e-4)-closest(root-1e-4))/2e-4
   jumps.append([float(root),counts[i+1]-counts[i],float(slope)])
 assert sum(j[1] for j in jumps)==0
 return dict(L=L,flux=fluxint,negativeCounts=counts,jumps=jumps,minNonzeroNear=min(abs(np.array(near))))
flows=[magflow(L,F) for L,F in [(6,1),(10,1),(14,1),(10,-1),(10,2)]]
# dynamical Z3 on 2x2x1 periodic lattice, exact gauge sector; spanning tree solve.
L=(2,2,1);N=math.prod(L);q=3
coords=list(itertools.product(*[range(l) for l in L]));vmap={v:i for i,v in enumerate(coords)}
def nxt(v,j):
 a=list(coords[v]);a[j]=(a[j]+1)%L[j];return vmap[tuple(a)]
edge=[(v,nxt(v,j),j) for v in range(N) for j in range(3)]
# 3-edge spanning tree from BFS, directed orientation kept
tree=[];seen={0};route=[0]
for v in route:
 for j,(a,bb,ax) in enumerate(edge):
  if a==v and bb not in seen:seen.add(bb);route.append(bb);tree.append(j)
  elif bb==v and a not in seen:seen.add(a);route.append(a);tree.append(j)
assert len(tree)==N-1
free=[j for j in range(len(edge)) if j not in tree];nf=len(free);H=q**nf
powers=q**np.arange(nf)
digits=(np.arange(H)[:,None]//powers[None,:])%q
# incidence matrix, self loops exactly zero.
inc=np.zeros((N,len(edge)),dtype=np.int64)
for j,(a,bb,ax) in enumerate(edge):inc[a,j]+=1;inc[bb,j]-=1
inv=np.rint(np.linalg.inv(inc[1:,tree])).astype(np.int64);assert np.array_equal(inc[1:,tree]@inv,np.eye(N-1,dtype=int))
e=np.zeros((N,H,len(edge)),dtype=np.int64);e[:,:,free]=digits[None,:,:]
for x in range(N):
 rho=np.eye(N,dtype=int)[x]-np.eye(N,dtype=int)[0]
 rhs=rho[None,1:]-digits@inc[1:,free].T
 e[x][:,tree]=(rhs@inv.T)%q
 assert np.all((e[x]@inc.T-rho)%q==0)
# forward T_j maps x->neighbor and e_link -> e_link-1; permutation on physical sector.
perms=[];checks=0
for j in range(3):
 p=np.empty(N*H,dtype=int)
 for x in range(N):
  l=3*x+j;y=nxt(x,j)
  out=np.arange(H)
  if l in free:
   a=free.index(l);out=out+(((digits[:,a]-1)%q)-digits[:,a])*powers[a]
  p[x*H:(x+1)*H]=y*H+out
  es=e[x].copy();es[:,l]=(es[:,l]-1)%q
  assert np.array_equal(es,e[y,out]);checks+=H
 assert len(set(p))==N*H;perms.append((p,np.argsort(p)))
# plaquette P transports pure field along oriented closed paths, no charge movement.
pp=[]
for x,i,j in itertools.product(range(N),range(3),range(3)):
 if j<=i:continue
 y=nxt(x,i);z=nxt(x,j);assert nxt(y,j)==nxt(z,i)
 changes=np.zeros(len(edge),dtype=int);changes[3*x+i]+=1;changes[3*y+j]+=1;changes[3*z+i]-=1;changes[3*x+j]-=1
 assert np.all(inc@changes==0)
 out=np.arange(H)+(((digits+changes[free])%q)-digits)@powers
 for v in range(N):assert np.array_equal((e[v]+changes)%q,e[v,out])
 p=(np.arange(N)[:,None]*H+out).reshape(-1);pp.append(np.argsort(p))
# wave ψ has columns spin. left multiplying spin matrices represented right multiply transpose.
def Hj(psi,j,p,s):
 if j<0:return psi@Z.T
 fwd,rev=perms[j];aa=(-Z-1j*s*p)/2
 return psi[rev]@aa.T+psi[fwd]@aa.conj()
test=rng.normal(size=(N*H,2))+1j*rng.normal(size=(N*H,2));test/=np.linalg.norm(test)
invres=[]
for j,p,s,m,f in seq:
 rr=np.max(abs(Hj(Hj(test,j,p,s),j,p,s)-test));invres.append(float(rr));assert rr<1e-12
def step(psi):
 for j,p,s,m,f in seq:psi=np.cos(theta*m*f)*psi-1j*np.sin(theta*m*f)*Hj(psi,j,p,s)
 return psi
# magnetic exp(iκ(P+P†)) from order-3 P, Fourier polynomial.
kap=.11
w=np.exp(2j*np.pi*np.arange(q)/q)
coeff=np.array([np.mean(np.exp(1j*kap*(w+np.conj(w)))*w**(-l)) for l in range(q)])
E2=np.sum(np.where(e>1,e-q,e)**2,axis=2).reshape(-1)
dyn=[]
for g in [0,.14,.6]:
 psi=np.zeros((N*H,2),complex);psi[0,0]=1;rr=[]
 for t in range(11):
  norm=np.linalg.norm(psi);pr=np.sum(abs(psi)**2,axis=1)
  rr.append(dict(t=t,energy=float(pr@E2),site0=float(np.sum(pr[:H])),normError=float(abs(norm-1))))
  if t==10:break
  psi=step(psi)*np.exp(-1j*g*E2)[:,None]
  for p in pp:tmp=psi[p];psi=coeff[0]*psi+coeff[1]*tmp+coeff[2]*tmp[p]
 assert max(x['normError'] for x in rr)<1e-11
 dyn.append(dict(g=g,trajectory=rr))
# exact finite-theta isotropy and slice topology; preserve baseline gauge/flow comparator.
a=1.;bb=np.arcsin(2*np.sin(theta))/theta-1;cc=2*np.arcsin(np.sin(theta)/2)/theta
seq_iso=[(j,p,s,(a if j==0 else bb if j==1 else cc/2 if j==2 else a+bb),f) for j,p,s,m,f in seq]
base_seq=seq;seq=seq_iso
isobound=np.sqrt(a*a+bb*bb+cc*cc)*(np.cosh((2*a+2*bb+cc)*theta)-1);isoc=2*cc/(3*np.pi)
assert isobound<isoc and a>=cc and bb>=cc
target=np.sin(theta)/theta
isoNodes=[]
for sz in [-1,1]:
 k=np.array([0.,0.,sz*np.pi/2]);J=deriv(k);res=np.max(abs(J-target*np.diag([1,1,sz])))
 assert res<1e-8 and np.max(abs(walk(k)-I))<1e-14
 isoNodes.append(dict(sign=sz,Jacobian=J.tolist(),residual=float(res)))
for k in rng.uniform(-np.pi,np.pi,(1000,3)):
 assert np.linalg.norm(b(k))>=(isoc-isobound)*dtor(k)-1e-12
# degree on k_z slices via oriented solid-angle quadrature of the exact finite-tick Bloch vector
def slice_deg(kz,N=32):
 pts=np.linspace(-np.pi,np.pi,N+1)
 vec=np.zeros((N+1,N+1,3))
 for i,j in itertools.product(range(N+1),repeat=2):
  v=b(np.array([pts[i],pts[j],kz]));vec[i,j]=v/np.linalg.norm(v)
 def solid(x,y,z):return 2*np.arctan2(np.dot(x,np.cross(y,z)),1+np.dot(x,y)+np.dot(y,z)+np.dot(z,x))
 area=0
 for i,j in itertools.product(range(N),repeat=2):
  a0,c0,d0,e0=vec[i,j],vec[i+1,j],vec[i+1,j+1],vec[i,j+1]
  area+=solid(a0,c0,d0)+solid(a0,d0,e0)
 return area/(4*np.pi)
slices=[]
for kz in [-2.5,-1.8,-1.4,0.,1.4,1.8,2.5]:
 d=slice_deg(kz)
 assert abs(d-(-1 if abs(kz)<np.pi/2 else 0))<1e-10
 slices.append([kz,d])
seq=base_seq
iso=dict(weights=[a,bb,cc],derivativeErrorBound=isobound,cLower=isoc,exactPhaseSpeed=float(np.sin(theta)),nodes=isoNodes,sliceDegrees=slices)

print(json.dumps(dict(exactIsotropy=iso,certificate=dict(theta=theta,threshold=thr,c=c,derivativeErrorBound=err,nodes=nodes,randomTests=6000,maxActualErrorRatio=maxerr,minActualBPerDist=minratio,minHPerDist=minh,maxUnitarity=maxunit),magneticFlux=flows,dynamicGauge=dict(size=L,physicalDimension=2*N*H,GaussShiftChecks=checks,plaquetteCount=len(pp),involutionResidual=max(invres),trajectories=dyn)),indent=2))