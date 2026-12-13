"""Exact ternary QCA renormalization, phase-noise instruments, local fractal CSS and walk controls."""
import itertools as it, math, json, sys
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.linalg import eigvalsh,expm
om=np.exp(2j*np.pi/3)
def J(n):
 I=np.eye(n,dtype=np.int64);return np.block([[0*I,I],[-I,0*I]])%3
def M(L,sign=1):
 I=np.eye(L,dtype=np.int64);S=np.roll(I,1,axis=0);F=(I+S+S.T)%3
 return np.block([[0*I,-sign*I],[sign*I,F]])%3
def powm(A,k):
 R=np.eye(len(A),dtype=np.int64)
 while k:
  if k&1:R=R@A%3
  A=A@A%3;k//=2
 return R
def rank(A):
 A=np.array(A,dtype=np.int64)%3;r=0
 for j in range(A.shape[1]):
  ix=np.flatnonzero(A[r:,j])
  if not len(ix):continue
  k=r+ix[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  f=A[:,j].copy();f[r]=0;A=(A-f[:,None]*A[r])%3;r+=1
  if r==len(A):break
 return r
def err(A):return float(np.max(np.abs(A)))
E=np.array([[1,0],[1,1],[1,0],[0,2],[2,2],[0,2]],dtype=np.int64)
D=np.diag([1,2]);D3=np.diag([1]*3+[2]*3);Em=D3@E@D%3
assert np.array_equal(E.T@J(3)@E%3,J(1)) and np.array_equal(Em.T@J(3)@Em%3,J(1))
def embed(L,sign):
 R=np.zeros((6*L,2*L),dtype=np.int64)
 for i in range(L):R[np.ix_(np.r_[3*i:3*i+3,3*L+3*i:3*L+3*i+3],[i,L+i])]=E if sign==1 else Em
 return R
rg=[]
for L in [1,2,3,4,9,12]:
 for sign in [1,-1]:
  B=embed(L,sign);assert np.array_equal(B.T@J(3*L)@B%3,J(L))
  assert np.array_equal(powm(M(3*L,sign),3)@B%3,B@M(L,-sign)%3)
  C=embed(3*L,sign)@embed(L,-sign)%3
  assert np.array_equal(powm(M(9*L,sign),9)@C%3,C@M(L,sign)%3)
 rg.append(L)
# Coefficient-by-coefficient check, exhaustive unique local nondegenerate two-plane.
L=12;B=powm(M(L),3);blocks=[np.r_[3*i:3*i+3,L+3*i:L+3*i+3] for i in range(4)]
A=[B[np.ix_(x,blocks[1])] for x in blocks]
V=[np.array(v) for v in it.product(range(3),repeat=6) if any(v) and next(x for x in v if x)==1]
seen=set();invariant=[]
for i,x in enumerate(V):
 for y in V[i+1:]:
  w=x@J(3)@y%3
  if not w:continue
  Q=(np.outer(y,x@J(3))-np.outer(x,y@J(3)))*w%3;k=Q.tobytes()
  if k in seen:continue
  seen.add(k)
  if all(np.array_equal(Q@T%3,T@Q%3) for T in A):invariant.append(Q)
assert len(seen)==7371 and len(invariant)==1
assert np.array_equal(invariant[0],E@(-J(1))@E.T@J(3)%3)
# Encoded exact Weyl algebra via [[3,1,2]] ternary secret sharing.
X=np.roll(np.eye(3),1,axis=0);Z=np.diag(om**np.arange(3));I=np.eye(3)
W=lambda a,b:np.linalg.matrix_power(X,int(a))@np.linalg.matrix_power(Z,int(b))
def kron(ops):
 R=np.ones((1,1),complex)
 for A in ops:R=np.kron(R,A)
 return R
V0=np.zeros((27,3),complex)
for a,t in it.product(range(3),repeat=2):V0[np.ravel_multi_index((t,(t+a)%3,(t-a)%3),(3,3,3)),a]=1/math.sqrt(3)
XL=kron([I,X,X@X]);ZL=kron([I,Z@Z,Z])
assert err(XL@V0-V0@X)<1e-12 and err(ZL@V0-V0@Z)<1e-12
assert err(ZL@XL-om*XL@ZL)<1e-12
assert err((kron([Z]*3)@kron([X]*3)-kron([X]*3)@kron([Z]*3)))<1e-12
# Exact Schur-channel and erasure-flag RG. A is unflagged Schur matrix; flag effect diag(1-diag(A)).
c=np.array([0,1,2]);idx=np.array([[(t+c*a)%3 for t in range(3)] for a in range(3)])
def phase_rg(A,r=0.):
 R=np.zeros((3,3),complex)
 for a,b in it.product(range(3),repeat=2):
  for t,s in it.product(range(3),repeat=2):
   z=np.prod(A[idx[a,t],idx[b,s]])
   # actual X-check outcome, classical readout error r. Decode any reported-zero branch.
   w=(1-r)+r/2*(om**(s-t)+om**(2*(s-t)))
   R[a,b]+=w*z/9
  for l in range(3):
   for j in range(3):
    xx=(j+(c-c[l])*a)%3;yy=(j+(c-c[l])*b)%3
    R[a,b]+=(1-A[j,j].real)*np.prod([A[xx[i],yy[i]] for i in range(3) if i!=l])/3
 assert err(R-R.conj().T)<1e-10 and min(eigvalsh(R))>-1e-10 and max(R.diagonal().real)<1+1e-10
 return R
def metrics(A):
 # average acceptance, entanglement infidelity counting flag as failure, conditioned on acceptance
 p=float(np.trace(A).real/3);f=float(A.sum().real/9)
 return dict(acceptance=p,unconditional_entanglement_fidelity=f,conditional_entanglement_fidelity=f/p if p>1e-15 else None)
# Explicit projection Kraus for no-erasure coherent systematic rotation.
for th in [.01,.1,.4]:
 d=np.exp(1j*np.array([th,-th,0]));A0=np.outer(d,d.conj())
 k=V0.conj().T@np.diag(kron([d,d,d]).ravel())@V0
 assert err(k-np.diag([(1+2*math.cos(3*th))/3,1,1]))<1e-12
 assert err(phase_rg(A0)-np.outer(k.diagonal(),k.diagonal().conj()))<1e-12
noise=[]
for th,loss,r in [(0,.1,0),(.1,0,0),(.3,.05,0),(.3,.05,.001),(.1,.1,.01),(.5,.05,0)]:
 d=np.exp(1j*np.array([th,-th,0]));A0=(1-loss)*np.outer(d,d.conj());rows=[]
 for j in range(7):
  rows.append(metrics(A0));A0=phase_rg(A0,r)
 noise.append(dict(theta=th,loss=loss,syndrome_readout_error=r,levels=rows))
# Pure erasure and stochastic Z-error closure comparison.
for e in [.01,.1,.49,.51,.9]:
 B0=phase_rg((1-e)*np.ones((3,3)))
 assert err(B0-(1-3*e**2+2*e**3)*np.ones((3,3)))<1e-12
# Common-mode logical burst using minimal logical operator -> no syndrome at all.
assert err(V0.conj().T@ZL@V0-Z)<1e-12
# Native sequential syndrome circuit: 3 SUM(data,ancilla) Z measurement then 3 SUM(ancilla,data) X measurement.
# Track fault after gate, reported syndrome, actual data syndrome and logical.
gates=[(j,3) for j in range(3)]+[(4,j) for j in range(3)]
faults=Counter()
for g,(cc,tt) in enumerate(gates):
 for v in it.product(range(3),repeat=4):
  if not any(v):continue
  x=np.zeros(5,dtype=int);z=np.zeros(5,dtype=int);x[cc],z[cc],x[tt],z[tt]=v
  for c0,t0 in gates[g+1:]:x[t0]=(x[t0]+x[c0])%3;z[c0]=(z[c0]-z[t0])%3
  report=(x[3]%3,z[4]%3)
  actual=(sum(x[:3])%3,sum(z[:3])%3)
  if report!=(0,0):kind='flag'
  elif actual!=(0,0):kind='missed_syndrome'
  elif len(set(x[:3]))==len(set(z[:3]))==1:kind='stabilizer'
  else:kind='undetected_logical'
  faults[kind]+=1
assert sum(faults.values())==480
# 2D and 3D reversible QCA, nearest-neighbor symmetric trace chosen to vanish at u_i=1.
multi=[]
for dim,steps in [(1,81),(2,27),(3,9)]:
 # choose f= -2dim + sum shifts, over F3. On ring L=3^n exact period4L.
 periods=[]
 for L in [3,9] if dim<3 else [3]:
  N=L**dim;I0=np.eye(N,dtype=np.int64);F=(-2*dim)*I0
  grid=np.arange(N).reshape((L,)*dim)
  for axis in range(dim):
   S=I0[np.roll(grid,1,axis=axis).ravel()];F+=S+S.T
  A0=np.block([[0*I0,-I0],[I0,F]])%3
  assert np.array_equal(powm(A0,2*L),-np.eye(2*N,dtype=np.int64)%3)
  assert np.array_equal(powm(A0,4*L),np.eye(2*N,dtype=np.int64)) and not np.array_equal(powm(A0,4*L//3),np.eye(2*N,dtype=np.int64))
  periods.append([L,4*L])
 # Infinite lattice impulse; arrays padded by enough radius so no wrap.
 W0=2*steps+3;shape=(W0,)*dim;center=(steps+1,)*dim
 a=np.zeros(shape,dtype=np.int8);a[center]=2;b=np.zeros_like(a);b[center]=(-2*dim)%3
 for axis in range(dim):
  for shift in [-1,1]:
   p=list(center);p[axis]+=shift;b[tuple(p)]=1
 counts=[int(np.count_nonzero(a))];total=counts[0]
 for t in range(1,steps+1):
  wt=int(np.count_nonzero(b));total+=wt
  if t in [3**j for j in range(6)]:assert wt==2*dim+int((-2*dim)%3!=0);counts.append([t,wt,total])
  d0=(-2*dim)*b-a
  for axis in range(dim):d0+=np.roll(b,1,axis=axis)+np.roll(b,-1,axis=axis)
  a,b=b,d0%3
 multi.append(dict(dimension=dim,periods=periods,Frobenius_trace_support=counts))
# Local 3D CSS with polynomial checks F=y-(2-x), G=z-(2-x^2).
# Finite-torus quotient F3[x]/(x^L-1) dimension L by substitution. Test check rank L=3,9.
def shift(L,axis,k=1):
 N=L**3;I0=np.eye(N,dtype=np.int64);return I0[np.roll(np.arange(N).reshape(L,L,L),k,axis=axis).ravel()]
fract=[]
for L in [3,9,27]:
 def mul(a,b):
  out=np.zeros(L,dtype=np.int64)
  for i in np.flatnonzero(b):out=(out+b[i]*np.roll(a,int(i)))%3
  return out
 one=np.eye(L,dtype=np.int64)[0];f=(2*one-np.roll(one,1))%3;g=(2*one-np.roll(one,2))%3
 fp=[one];gp=[one]
 for j in range(L):fp.append(mul(fp[-1],f));gp.append(mul(gp[-1],g))
 assert np.array_equal(fp[-1],one) and np.array_equal(gp[-1],one)
 rel=[]
 for b,c0 in it.product(range(L),repeat=2):
  h=mul(fp[b],gp[c0]);nz=np.flatnonzero(h)
  if len(nz)==1 and h[nz[0]]==1:rel.append([int(-nz[0]%L),b,c0])
 assert len(rel)==3
 a=np.zeros((L,L,L),dtype=np.int64);b0=np.zeros_like(a)
 for j in range(L):a[:,0,j]=gp[-j%L];b0[:,j,0]=fp[j][(-np.arange(L))%L]
 # F/G act as positive rolls here; G a=0, F* b0=0.
 assert not (np.roll(a,1,axis=2)-2*a+np.roll(a,2,axis=0)).__mod__(3).any()
 assert not (np.roll(b0,-1,axis=1)-2*b0+np.roll(b0,-1,axis=0)).__mod__(3).any()
 assert int(np.sum(a*b0)%3)==1
 w=int(np.count_nonzero(a));assert w==6**round(math.log(L,3)) and np.count_nonzero(b0)==w
 if L<=9:
  N=L**3;I0=np.eye(N,dtype=np.int64);F=(shift(L,1)-2*I0+shift(L,0))%3;G=(shift(L,2)-2*I0+shift(L,0,2))%3
  HX=np.column_stack([F.T,G.T]);HZ=np.column_stack([-G,F])%3
  assert not (HX@HZ.T%3).any()
  assert rank(HX)==rank(HZ)==N-L
 fract.append(dict(L=L,physical_qutrits=2*L**3,logical_qutrits=2*L,logical_pair_weight=w,charge_translation_relations=rel))
# Clock benchmark: exact Floquet period-tripling, finite-size perturbed response, no thermodynamic inference.
def clock(n,eps,Jscale,chiral):
 words=np.array(list(it.product(range(3),repeat=n)));ix=np.arange(3**n).reshape((3,)*n)
 rng=np.random.default_rng(314+n);couplings=Jscale*rng.uniform(.6,1.4,n)
 H=sum(couplings[j]*np.cos(2*np.pi*(words[:,j]-words[:,(j+1)%n])/3+chiral) for j in range(n))
 phase=np.exp(-1j*H);kick=X@expm(-1j*eps*(X+X.T))
 psi=np.zeros(3**n,complex);psi[0]=1;obs=om**words[:,0];out=[]
 for t in range(90):
  out.append(np.vdot(psi,obs*psi));a=(phase*psi).reshape((3,)*n)
  for j in range(n):a=np.moveaxis(np.tensordot(kick,a,axes=(1,j)),0,j)
  psi=a.ravel()
 assert abs(np.vdot(psi,psi)-1)<1e-10
 return float(abs(np.mean(np.array(out)*om**(-np.arange(90)))))
clocks=[]
for n in [3,5,7]:
 for e in [0,.04,.1]:
  for js,ch in [(0,0),(1,0),(1,.37)]:
   value=clock(n,e,js,ch)
   if e==0:assert abs(value-1)<1e-10
   clocks.append(dict(N=n,epsilon=e,J=js,chirality=ch,period3_contrast=value))
# Four tetrahedral steps have unique differences -> mutually orthogonal transition matrices.
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
assert len({tuple(a-b) for a,b in it.permutations(tet,2)})==12
# Eight-branch split step Weyl walk: exact unitary and first-order cone, doubling.
Y=np.array([[0,-1j],[1j,0]]);sig=[np.array([[0,1],[1,0]]),Y,np.diag([1,-1])]
def walk(k):
 R=np.eye(2,dtype=complex)
 for t,S in zip(k,sig):R=R@(math.cos(t)*np.eye(2)-1j*math.sin(t)*S)
 return R
nodes=[]
for k in it.product([0,np.pi/2,np.pi,3*np.pi/2],repeat=3):
 U=walk(k)
 if min(err(U-np.eye(2)),err(U+np.eye(2)))<1e-9:
  sign=1 if err(U-np.eye(2))<1e-9 else -1
  deriv=[(walk(np.array(k)+np.eye(3)[j]*1e-5)-walk(np.array(k)-np.eye(3)[j]*1e-5))/(2e-5) for j in range(3)]
  J0=np.array([[(-np.trace(S@a)/(2j*sign)).real for a in deriv] for S in sig])
  nodes.append(dict(k_over_pi=[round(t/np.pi,2) for t in k],quasienergy=0 if sign==1 else 1,chirality=int(round(np.linalg.det(J0)))))
assert len(nodes)==16 and Counter((x['quasienergy'],x['chirality']) for x in nodes)=={(0,1):4,(0,-1):4,(1,1):4,(1,-1):4}
out=dict(RG_local_plane_count=len(seen),RG_invariant_plane_count=len(invariant),RG_E=E.tolist(),RG_E_minus=Em.tolist(),RG_test_coarse_ring_sizes=rg,encoded_Weyl_exact=True,phase_noise=noise,sequential_syndrome_single_faults=dict(faults),multidimensional_QCA=multi,local_fractal_CSS=fract,clock_contrast=clocks,Weyl_nodes=nodes)
# Four-branch deterministic Weyl cone via a tetrahedral qubit SIC Naimark dilation.
# Each row of V is a subnormalized spinor bra; V^dagger V=I.
V4=[]
for v in tet:
 H=sum(v[j]*sig[j] for j in range(3))/math.sqrt(3)
 ev,U=np.linalg.eigh(H);V4.append(U[:,-1].conj()/math.sqrt(2))
V4=np.array(V4);assert err(V4.conj().T@V4-np.eye(2))<1e-12
P4=V4@V4.conj().T;C4=2*P4-np.eye(4)
assert err(C4@C4-np.eye(4))<1e-12
ev,U=np.linalg.eigh(P4);W4=U[:,:2]
def vel(V):
 return [V.conj().T@np.diag(tet[:,j])@V for j in range(3)]
Hplus=vel(V4);Hminus=vel(W4)
assert max(err(H-S/math.sqrt(3)) for H,S in zip(Hplus,sig))<1e-12
for H in [Hplus,Hminus]:
 for i,j in it.product(range(3),repeat=2):
  assert err(H[i]@H[j]+H[j]@H[i]-2*(i==j)*np.eye(2)/3)<1e-12
chir=[float((np.trace(H[0]@H[1]@H[2])/(2j)).real*3**1.5) for H in [Hplus,Hminus]]
assert err(np.array(chir)-[1,-1])<1e-12
disp=[]
for h in [.1,.05,.025,.0125]:
 for direction in [np.array([1,0,0]),np.array([1,1,1])/math.sqrt(3),np.array([1,1,0])/math.sqrt(2)]:
  U=C4@np.diag(np.exp(-1j*tet@(h*direction)))
  assert err(U.conj().T@U-np.eye(4))<1e-12
  phases=np.sort(np.angle(np.linalg.eigvals(U)));near=np.sort(phases[np.abs(phases)<np.pi/2])
  assert len(near)==2
  disp.append([h,direction.tolist(),(near/h).tolist()])
  assert err(near/h-np.array([-1,1])/math.sqrt(3))<.005
# Exact U(1) gauge covariance with arbitrary phases on finite periodic shift links.
L=3;N=L**3;sites=list(it.product(range(L),repeat=3));idx0={v:i for i,v in enumerate(sites)}
rng=np.random.default_rng(12013);theta=rng.normal(size=N);link=rng.normal(size=(N,4))
S0=np.zeros((4*N,4*N),complex);S1=S0.copy()
for n0,r0 in enumerate(sites):
 for i,v in enumerate(tet):
  m0=idx0[tuple((np.array(r0)+v)%L)]
  S0[4*m0+i,4*n0+i]=np.exp(1j*link[n0,i])
  S1[4*m0+i,4*n0+i]=np.exp(1j*(link[n0,i]+theta[m0]-theta[n0]))
G0=np.diag(np.repeat(np.exp(1j*theta),4));U0=np.kron(np.eye(N),C4)@S0;U1=np.kron(np.eye(N),C4)@S1
assert err(U0.conj().T@U0-np.eye(4*N))<1e-12 and err(U1-G0@U0@G0.conj().T)<1e-12
# A square commutator of shifts has gauge-invariant nontrivial plaquette phase.
p0=0;i,j=0,1
move=lambda n,i:idx0[tuple((np.array(sites[n])+tet[i])%L)]
p1,p2=move(p0,i),move(p0,j);p3=move(p1,j);assert p3==move(p2,i)
flux=link[p0,i]+link[p1,j]-link[p2,i]-link[p0,j]
link2=np.array([[link[n,i]+theta[move(n,i)]-theta[n] for i in range(4)] for n in range(N)])
assert abs(flux-(link2[p0,i]+link2[p1,j]-link2[p2,i]-link2[p0,j]))<1e-12
out.update(tetrahedral_Naimark_chiralities=chir,tetrahedral_Naimark_speed=1/math.sqrt(3),tetrahedral_Naimark_dispersion=disp,tetrahedral_gauge_covariance=True,tetrahedral_plaquette_flux=float(flux))
# Two-boundary clock test: future effect changes conditional middle statistics, never unconditioned past.
U=X@expm(-.13j*(X+X.T));past=np.eye(3)[0];future=np.eye(3)[1]
a=U@past;E0=U.conj().T@np.outer(future,future)@U
w=np.array([abs(a[j])**2*E0[j,j].real for j in range(3)])
forward=abs(a)**2;assert err(w+forward*(1-E0.diagonal().real)-forward)<1e-12
out.update(clock_two_boundary_conditional=(w/w.sum()).tolist(),clock_unconditioned=forward.tolist(),clock_postselection_probability=float(w.sum()))

# Fractal charge separation: recursive F^(3^n-1) creates F^(3^n) three defects.
# F=1+x+y, build exact ordered one-site Pauli sequence via Lucas digit factorization.
def path(n):
 if n==0:return [(0,0,1)]
 L=3**(n-1);old=path(n-1)
 return [(a+L*i,b+L*j,w*c%3) for i,j,c in [(0,0,1),(1,0,2),(0,1,2),(2,0,1),(1,1,2),(0,2,1)] for a,b,w in old]
barriers=[]
for n in range(6):
 ops=path(n);L=3**n;sy={};peak=0
 assert len({(a,b) for a,b,c in ops})==6**n
 for a,b,c in ops:
  for i,j in [(0,0),(1,0),(0,1)]:
   pos=(a+i,b+j);v=(sy.get(pos,0)+c)%3
   if v:sy[pos]=v
   else:sy.pop(pos,None)
  peak=max(peak,len(sy))
 assert sy=={(0,0):1,(L,0):1,(0,L):1}
 assert peak<=3+15*n
 barriers.append(dict(depth=n,separation=L,operator_weight=len(ops),peak_violations=peak))
out.update(fractal_charge_separation=barriers)

# Metric and tilt response from changing the four-channel coin subspace.
# E_i=(I+sum_i v_i H_i)/4 rank one -> v_i^T g v_i=(1+v_i dot t)^2.
Ds=[np.diag(tet[:,j]) for j in range(3)]
G=[];T=[]
for i,j,r in it.product(range(2),range(2),[1,1j]):
 A=np.zeros((2,2),complex);A[i,j]=r;dV=W4@A
 dH=[dV.conj().T@d@V4+V4.conj().T@d@dV for d in Ds]
 dg=np.array([[np.trace(dH[a]@Hplus[b]+Hplus[a]@dH[b]).real/2 for b in range(3)] for a in range(3)])
 dt=np.array([np.trace(h).real/2 for h in dH])
 assert abs(np.trace(dg))<1e-12 and err(np.array([dg[1,2],dg[0,2],dg[0,1]])-dt)<1e-12
 G.append(dg[np.triu_indices(3)]);T.append(dt)
G=np.array(G).T;T=np.array(T).T
assert np.linalg.matrix_rank(G,tol=1e-10)==5 and np.linalg.matrix_rank(T,tol=1e-10)==3
assert np.linalg.matrix_rank(np.r_[G,T],tol=1e-10)==5
assert np.linalg.matrix_rank(np.column_stack([G,np.eye(3)[np.triu_indices(3)]]),tol=1e-10)==6
# Nonlinear exact rank-one moment relation for random subspaces.
for j in range(32):
 B=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2));V=np.linalg.qr(B)[0]
 H=vel(V);t=np.array([np.trace(h).real/2 for h in H]);g=np.array([[np.trace((h-t[i]*np.eye(2))@(k-t[j]*np.eye(2))).real/2 for j,k in enumerate(H)] for i,h in enumerate(H)])
 assert abs(np.trace(g)-1-t@t)<1e-12
 assert err(np.array([g[1,2]-t[1]*t[2],g[0,2]-t[0]*t[2],g[0,1]-t[0]*t[1]])-t)<1e-12
out.update(tetrahedral_coin_metric_rank=5,tetrahedral_coin_tilt_rank=3,tetrahedral_joint_metric_tilt_rank=5,tetrahedral_metric_with_scale_rank=6)

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
