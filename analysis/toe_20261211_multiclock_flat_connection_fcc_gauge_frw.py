"""Exact multitime flat-connection construction for finite Hamiltonian
systems. FCC scalar with spatially varying weights; nonlinear coupled
FRW-cell control; not hypersurface-deformation algebra of GR.
Closure can be manufactured for arbitrary couplings at cost of
nonlocal dressed generators, so closure alone does not select them."""
import numpy as np,itertools as it
from scipy.linalg import expm
from scipy.integrate import solve_ivp
# For A_i Hamiltonian matrices, A=sum A_i, bar t mean clocks,
# S(t)=exp(bar t A) product_i exp((t_i-bar t) A_i).
# S(0)=I, S(t,...,t)=exp(t A), partial_i S(0)=A_i.
# B_i=(partial_i S) S^-1. MC: partial_i B_j-partial_j B_i=[B_i,B_j].
# For B_i=J K_i(t), constraints P_i+z^T K_i(t) z/2 commute.
# Sum B_i=A (translation all clocks). Dressed generators typically
# nonlocal. Same identity for skew-Hermitian quantum generators
# with H_i=i B_i and C_i=-i partial_i+H_i.
def connection(Ai,t):
 n=len(Ai);A=sum(Ai);bar=np.mean(t);E=expm(bar*A);F=np.eye(len(A),dtype=A.dtype);V=[]
 for i in range(n):
  V.append(F@Ai[i]@np.linalg.inv(F))
  F=F@expm((t[i]-bar)*Ai[i])
 Ei=np.linalg.inv(E);mean=sum(V)/n
 B=[A/n+E@(v-mean)@Ei for v in V]
 return E@F,np.array(B)
def check(Ai,t,eps=1e-5):
 S,B=connection(Ai,t);A=sum(Ai);n=len(t)
 assert np.linalg.norm(sum(B)-A)<1e-9
 ds=[]
 for i in range(n):
  e=np.eye(n)[i]*eps;Sp,Bp=connection(Ai,t+e);Sm,Bm=connection(Ai,t-e)
  assert np.linalg.norm((Sp-Sm)/(2*eps)-B[i]@S)<2e-7
  ds.append((Bp-Bm)/(2*eps))
 res=max(np.linalg.norm(ds[i][j]-ds[j][i]-(B[i]@B[j]-B[j]@B[i])) for i,j in it.combinations(range(n),2))
 assert res<3e-7
 assert np.linalg.norm(connection(Ai,np.ones(n)*.17)[0]-expm(.17*A))<1e-9
 return S,B,res
# 3x3x3 periodic FCC primitive-coordinate patch. Metric supplied via
# positive edge coefficients varying in position; six undirected
# neighbor directions in primitive coordinates.
P=list(it.product(range(3),repeat=3));ix={p:i for i,p in enumerate(P)};n=len(P)
dirs=[(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(1,0,-1),(0,1,-1)]
edges={tuple(sorted((i,ix[tuple((a+b)%3 for a,b in zip(x,d))]))) for i,x in enumerate(P) for d in dirs}
assert len(edges)==6*n
I=np.eye(n);O=np.zeros_like(I);J=np.block([[O,I],[-I,O]])
def scalar(mass,coupling):
 K=[np.zeros((2*n,2*n)) for _ in P]
 for i in range(n):K[i][i,i]=mass**2;K[i][n+i,n+i]=1
 for i,j in edges:
  v=I[i]-I[j];M=coupling*(1+.2*np.sin(i+j))*np.outer(v,v)/2
  K[i][:n,:n]+=M;K[j][:n,:n]+=M
 return np.array([J@k for k in K])
rng=np.random.default_rng(1211);t=rng.uniform(-.1,.1,n)
for mass,coupling in [(.3,.4),(1.2,1.7)]:
 Ai=scalar(mass,coupling)
 S,B,res=check(Ai,t)
 assert np.linalg.norm(S.T@J@S-J)<1e-9
 assert all(np.linalg.norm(J@b-(J@b).T)<1e-9 for b in B)
 # compare original support of local generator with dressed support.
 off=np.sqrt(sum(np.linalg.norm(b[abs(a)<1e-14])**2 for a,b in zip(Ai,B)))
 raw=max(np.linalg.norm(Ai[i]@Ai[j]-Ai[j]@Ai[i]) for i,j in edges)
 assert off>1e-3 and raw>1e-3
 print('FCC mass/coupling',mass,coupling,'raw commutator',raw,'flatness residual',res,'outside original support norm',off,flush=True)
# Quantum gauge-invariant control on two plaquette strip: states
# vacuum, individual adjoint loops, both loops with shared R.
# Matrix elements sqrt(dim R/d²) for creation/annihilation; this
# is a projection, not a closed full Haar space. Every state is
# gauge invariant. Assign half shared electric correction to each
# local energy. Same flat connection works for arbitrary g.
dims=np.array([1,248,3875,27000,30380]);cas=np.array([0,60,96,124,120])
H0=np.diag(np.r_[0,4,0,4+(cas/60-2)/2]);H1=np.diag(np.r_[0,0,4,4+(cas/60-2)/2])
W0=np.zeros((8,8));W1=W0.copy();W0[0,1]=W0[1,0]=W1[0,2]=W1[2,0]=1
W0[2,3:]=W0[3:,2]=W1[1,3:]=W1[3:,1]=np.sqrt(dims)/248
for g in [.1,1.3]:
 Ai=-1j*np.array([H0-g*W0,H1-g*W1]);U,B,res=check(Ai,np.array([.14,-.07]))
 assert np.linalg.norm(U.conj().T@U-np.eye(8))<1e-10
 print('projected E8 gauge control g',g,'flatness residual',res)
# Nonlinear coupled FRW cells, external embedding clocks, NOT GR
# spatial constraints. Flow of H=sum local Hamiltonians at equal
# clocks, each with half of adjacent gradient energy.
n=3;edges=[(0,1),(1,2),(2,0)];m=.7;Lam=3.
def energy(z,weights,kg,km):
 a,phi,p,pi=z.reshape(4,n)
 H=np.sum(weights*(-p*p/(12*a)+pi*pi/(2*a**3)-3*a+Lam*a**3+.5*a**3*m*m*phi*phi))
 for i,j in edges:
  w=(weights[i]+weights[j])/2
  H+=w*(kg/2*(a[i]-a[j])**2+km/4*(a[i]+a[j])*(phi[i]-phi[j])**2)
 return H
def field(z,weights,kg,km):
 a,phi,p,pi=z.reshape(4,n)
 da=-weights*p/(6*a);dq=weights*pi/a**3
 dp=weights*(-p*p/(12*a*a)+3*pi*pi/(2*a**4)+3-3*Lam*a*a-1.5*a*a*m*m*phi*phi)
 ds=-weights*a**3*m*m*phi
 for i,j in edges:
  w=(weights[i]+weights[j])/2
  d=a[i]-a[j];q=phi[i]-phi[j]
  dp[i]-=w*(kg*d+km/4*q*q);dp[j]-=w*(-kg*d+km/4*q*q)
  ds[i]-=w*km/2*(a[i]+a[j])*q;ds[j]+=w*km/2*(a[i]+a[j])*q
 return np.r_[da,dq,dp,ds]
def flow(z,dt,w,kg,km):
 if dt==0:return z.copy()
 sol=solve_ivp(lambda t,z:field(z,w,kg,km),(0,dt),z,rtol=3e-12,atol=3e-13,method='DOP853')
 assert sol.success
 return sol.y[:,-1]
def fmap(z,t,kg,km,inverse=False):
 bar=np.mean(t);one=np.ones(n);I=np.eye(n)
 if inverse:
  z=flow(z,-bar,one,kg,km)
  for i in range(n):z=flow(z,-(t[i]-bar),I[i],kg,km)
 else:
  for i in reversed(range(n)):z=flow(z,t[i]-bar,I[i],kg,km)
  z=flow(z,bar,one,kg,km)
 return z
z=np.r_[[1.2,1.25,1.15],[.3,-.1,.2],[-4.8,-5.2,-4.4],[.2,.1,-.1]]
for kg,km in [(.2,.4),(.7,1.8)]:
 t=np.array([.08,-.03,.11]);u=np.array([.1,.15,-.01]);v=np.array([.13,.09,.16])
 f=lambda x,t,inv=False:fmap(x,t,kg,km,inv)
 move=lambda x,t,u:f(f(x,t,True),u)
 x=f(z,t);y=move(x,t,u);a=move(y,u,v);b=move(x,t,v)
 assert np.linalg.norm(a-b)<1e-9
 assert np.linalg.norm(f(z,np.ones(n)*.1)-flow(z,.1,np.ones(n),kg,km))<1e-10
 # Numerical symplectic Jacobian of canonical composition.
 eps=1e-5;D=np.column_stack([(f(z+e,t)-f(z-e,t))/(2*eps) for e in np.eye(12)*eps]);I=np.eye(6);O=np.zeros_like(I);J=np.block([[O,I],[-I,O]])
 sym=np.linalg.norm(D.T@J@D-J);assert sym<1e-7
 # independent gradient verification of canonical vector field.
 g=np.array([(energy(z+e,np.ones(n),kg,km)-energy(z-e,np.ones(n),kg,km))/(2*eps) for e in np.eye(12)*eps])
 assert np.linalg.norm(J@g-field(z,np.ones(n),kg,km))<1e-7
 print('nonlinear FRW cells couplings',kg,km,'subdivision residual',np.linalg.norm(a-b),'symplectic residual',sym,'endpoint scales',b[:3].tolist())
print('PASS multitime flat connection and nonlinear backreaction control; no local GR HDA, no coupling prediction')
