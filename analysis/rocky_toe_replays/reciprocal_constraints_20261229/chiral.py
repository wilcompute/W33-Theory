"""Reciprocal walk chirality, icosa port masks and Z3 dynamic gauge.
Python/NumPy/SciPy; no repository imports."""
import numpy as np,itertools,json,math
from scipy.optimize import brentq
from scipy.linalg import expm
rng=np.random.default_rng(314159)
I=np.eye(2,dtype=complex)
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def dotspin(n): return np.einsum('i,ijk->jk',n,pauli)
# 1. Shell and winding homotopy.
directions=rng.normal(size=(4096,3));directions/=np.linalg.norm(directions,axis=1)[:,None]
eta=.28;lam=np.cosh(eta)
rows=[]
for theta in [.1,.4,.8,1.0]:
 c,s=np.cos(theta/2),np.sin(theta/2); radii=[]; residual=0;derivative_min=1e9;angle_res=0
 for u in directions:
  def f(r):
   k=r*u
   return -c*np.sum(1-np.cos(k))+s*np.linalg.norm(np.sin(k))
  hi=np.pi/(2*np.max(abs(u)))
  assert f(hi)<0
  # avoid trivial r=0
  r=brentq(f,1e-5,hi,xtol=1e-13);radii.append(r)
  residual=max(residual,abs(f(r)))
  k=r*u;S=np.sin(k); C=np.cos(k)
  fp=-c*np.dot(u,S)+s*np.dot(u,S*C)/np.linalg.norm(S)
  derivative_min=min(derivative_min,-fp)
  assert fp<0
  mu=(c*np.sum(C)+s*np.linalg.norm(S))/(3*lam)
  angle_res=max(angle_res,abs(np.arccos(mu)-np.arccos(c/lam)))
 assert residual<1e-10
 axis=theta;diag=2*np.sqrt(3)*np.arctan(np.tan(theta/2)/np.sqrt(3))
 rows.append(dict(theta=theta,minRadius=min(radii),maxRadius=max(radii),axis=axis,diag=diag,maxResidual=residual,minNegativeDerivative=derivative_min,maxAngleResidual=angle_res))
# 2. Icosa masks and quantitative defect.
phi=(1+np.sqrt(5))/2;phip=1-phi
def axes(p):
 return np.array([[0,0,1,1,p,-p],[1,1,p,-p,0,0],[p,-p,0,0,1,1]])/np.sqrt(1+p*p)
A=axes(phi);B=axes(phip)
assert np.max(abs(A@B.T))<1e-12
assert np.max(abs(A@A.T-2*np.eye(3)))<1e-12
verts=[]
for ix in itertools.combinations(range(6),3):
 for signs in itertools.product((-1,1),repeat=3):
  b=B[:,ix].T
  if abs(np.linalg.det(b))<1e-10: continue
  v=np.linalg.solve(b,signs)
  if np.max(abs(B.T@v))>1+1e-10: continue
  if not any(np.linalg.norm(v-x)<1e-10 for x in verts):verts.append(v)
assert len(verts)==20
acts=[]
for v in verts:
  z=B.T@v
  a=tuple(int(round(x)) if abs(abs(x)-1)<1e-10 else 0 for x in z)
  assert sum(x!=0 for x in a)==3;acts.append(a)
masks={i:0 for i in range(7)}
maxMoment=0
for spec in itertools.product((-1,0,1),repeat=6):
 # 0 = both directions allowed; +/-1 = only corresponding direction available
 ok=[v for v,a in zip(verts,acts) if all(s==0 or s==t for s,t in zip(spec,a))]
 if not ok:continue
 # interior of supporting face ensures omitted weights exactly those forced; feasible
 x=B.T@np.mean(ok,axis=0); wplus=(1+x)/12;wminus=(1-x)/12
 assert min(np.min(wplus),np.min(wminus))>-1e-10
 mom=A@(wplus-wminus)
 cov=np.einsum('i,ji,ki->jk',wplus+wminus,A,A)
 err=max(np.max(abs(mom)),np.max(abs(cov-np.eye(3)/3)))
 maxMoment=max(maxMoment,err); assert err<1e-10
 masks[sum(s!=0 for s in spec)]+=1
assert list(masks.values())==[1,12,30,20,0,0,0]
projGram=(A.T@A)**2; cubeGram=(A.T@A)**3
signDefects=[np.linalg.norm(A@np.array(s)/6) for s in itertools.product((-1,1),repeat=6)]
defect=min(signDefects);jointDefect=defect/(1+np.sqrt(5/2))
# sampled regular bounded acceptance ball internal positions: points near generic support plane
# window radius 2 (accept if internal |y+shift|<=2); test all masks actual.
Y=rng.normal(size=(10000,3));Y/=np.linalg.norm(Y,axis=1)[:,None];Y*=2*rng.random((10000,1))**(1/3)
mp=np.linalg.norm(Y[:,:,None]+B[None,:,:],axis=1)<=2
mm=np.linalg.norm(Y[:,:,None]-B[None,:,:],axis=1)<=2
degrees=np.sum(mp,axis=1)+np.sum(mm,axis=1); feasible=0;feasibleDeg={}
for pos,neg,deg in zip(mp,mm,degrees):
 if not np.all(pos|neg):continue
 spec=tuple(0 if p and n else 1 if p else -1 for p,n in zip(pos,neg))
 if any(all(s==0 or s==t for s,t in zip(spec,a)) for a in acts):
  feasible+=1;feasibleDeg[int(deg)]=feasibleDeg.get(int(deg),0)+1
# 3. Exactly reciprocal one-carrier quantum gauge loop.
# Square sites (0,0),(1,0),(1,1),(0,1); oriented real links clockwise.
ports=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
out=[0,2,1,3];opp=[1,0,3,2,5,4]
q=3;N=4;dim=N*6*2*q
# basis (site,port,spin,h), h=last-link E; static negative source at site 0.
def idx(x,p,z,h):return (((x*6+p)*2+z)*q+h)
def electric(x,h):
 e=[];eold=h
 for j in range(N):
  en=(eold+int(j==x)-int(j==0))%q;e.append(en);eold=en
 assert e[-1]==h
 return np.array(e)
def gauss(e,x):return np.array([(e[j]-e[j-1]-int(j==x)+int(j==0))%q for j in range(N)])
K=[(np.cosh(eta/2)*I+np.sinh(eta/2)*dotspin(n))/np.sqrt(6*lam) for n in ports]
V=np.vstack(K);C=2*V@V.conj().T-np.eye(12)
coin=np.kron(np.eye(N),np.kron(C,np.eye(q)))
shift=np.zeros((dim,dim),complex);count=0
theta=.8
for x in range(N):
 for p in range(6):
  # real forward/reverse port; other physical ports reflected locally
  if p==out[x]:
   y=(x+1)%N;j=x;d=-1;pp=opp[p]
  elif p==opp[out[(x-1)%N]]:
   y=(x-1)%N;j=y;d=1;pp=opp[p]
  else:y=x;j=None;d=0;pp=p
  G=np.cos(theta/2)*I-1j*np.sin(theta/2)*dotspin(ports[p]) if j is not None else I
  for h in range(q):
   e=electric(x,h)
   if j is not None:e[j]=(e[j]+d)%q
   hh=int(e[-1]);assert np.array_equal(e,electric(y,hh)); assert np.all(gauss(e,y)==0)
   count+=1
   for z,t in itertools.product(range(2),repeat=2):shift[idx(y,pp,t,hh),idx(x,p,z,h)]=G[t,z]
assert np.max(abs(shift@shift-np.eye(dim)))<1e-12
assert np.max(abs(coin@coin-np.eye(dim)))<1e-12
U=shift@coin
def unitarity(u):return float(np.max(abs(u.conj().T@u-np.eye(len(u)))))
# local homotopy from I to SC by exponentiating spectral projectors on each involution
hom=[]
for t in np.linspace(0,1,9):
 # exp(i*pi*t*(I-S)/2), etc.
 phase=np.exp(1j*np.pi*t)
 s=(np.eye(dim)+shift)/2+phase*(np.eye(dim)-shift)/2
 c=(np.eye(dim)+coin)/2+phase*(np.eye(dim)-coin)/2
 hom.append(unitarity(s@c))
 assert unitarity(s@c)<1e-12
 assert np.max(abs(s@c-(np.eye(dim) if t==0 else U)))<1e-12 if t in [0,1] else True
# projected discriminant: each physical edge block matches G times E shift factor /6lambda.
VV=np.kron(np.eye(N),np.kron(V,np.eye(q)))
D=VV.conj().T@shift@VV;Derr=0
for x,p in enumerate(out):
 y=(x+1)%N;G=np.cos(theta/2)*I-1j*np.sin(theta/2)*dotspin(ports[p])
 Eshift=np.roll(np.eye(q),-int(x==3),axis=0)
 block=D[y*2*q:(y+1)*2*q,x*2*q:(x+1)*2*q]
 Derr=max(Derr,float(np.max(abs(block-np.kron(G,Eshift)/(6*lam)))))
assert Derr<1e-12
# Dynamical gauge update: local electric diagonal and plaquette shift P on all four links,
# preserves Gauss; compare trajectories, not a full 3D chiral theory.
P=np.roll(np.eye(q),1,axis=0);Bmag=expm(1j*.23*(P+P.T))
Pfull=np.kron(np.eye(N*6*2),Bmag)
E2=np.zeros(dim)
for x,p,z,h in itertools.product(range(N),range(6),range(2),range(q)):
 e=electric(x,h);E2[idx(x,p,z,h)]=np.sum(np.where(e>1,e-q,e)**2)
initial=np.zeros(dim,complex)
for p,z in itertools.product(range(6),range(2)):initial[idx(0,p,z,0)]=K[p][z,0]
traj=[]
for g in [0,.3,.8]:
 update=Pfull@(np.exp(-1j*g*E2)[:,None]*U)
 assert unitarity(update)<1e-12
 psi=initial.copy();rr=[]
 for t in range(21):
  psi2=psi.reshape(N,6,2,q);prob=np.sum(abs(psi2)**2,axis=(1,2,3))
  # h reduced state is gauge-fixed cycle coordinate, not whole links full reduced density.
  joint=psi2.reshape(-1,q);rho=joint.T@joint.conj()
  rr.append([float(x) for x in [prob[0],np.vdot(psi,E2*psi).real,np.trace(rho@rho).real,abs(np.linalg.norm(psi)-1)]])
  psi=update@psi
 traj.append(dict(g=g,snapshots=rr))
print(json.dumps(dict(shell=rows,icosa=dict(maskCounts=masks,vertices=np.array(verts).tolist(),maxMomentResidual=maxMoment,projectorGramEigen=np.linalg.eigvalsh(projGram).tolist(),cubicGramEigen=np.linalg.eigvalsh(cubeGram).tolist(),minSixPortFirstDefect=defect,jointDefectLower=jointDefect,internalBallSamples=len(Y),degreeCounts={int(i):int(np.sum(degrees==i)) for i in np.unique(degrees)},feasible=feasible,feasibleByDegree=feasibleDeg),gauge=dict(dim=dim,gaussChecks=count,shiftInvolution=float(np.max(abs(shift@shift-np.eye(dim)))),unitarity=unitarity(U),homotopyMax=max(hom),discriminantResidual=Derr,trajectories=traj)),indent=2))