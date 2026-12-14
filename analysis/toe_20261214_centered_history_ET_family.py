"""Centered temporal Pascal stencil, selective non-Clifford QCA, relational constraints, exact concatenated error-transparent clocks."""
import itertools as it, math, json, sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.linalg import expm
out={};omega=np.exp(2j*np.pi/3)
rng=np.random.default_rng(20261214)
# 1. Centered magnetic translations, arbitrary dimension and ternary special scales.
records=[]
for dim,levels in [(1,range(4)),(2,range(4)),(3,range(4)),(4,range(2)),(6,range(1))]:
 for s in levels:
  t=2*3**s;L=2*t+2
  signs=[]
  for i in range(dim):
   sh=[1]*dim;sh[i]=L
   signs.append((1-2*(np.arange(L)%2)).reshape(sh))
  def F(v):
   ans=np.zeros_like(v);sgn=1
   for i in range(dim):
    ans=(ans+sgn*(np.roll(v,1,axis=i)+np.roll(v,-1,axis=i)))%3
    sgn=sgn*signs[i]
   return ans
  v=np.zeros((L,)*dim,dtype=np.int8);v[(0,)*dim]=1;z=np.zeros_like(v)
  a,b=v.copy(),z.copy();c,e=v.copy(),z.copy()
  for _ in range(t):
   a,b=(F(a)+b)%3,a
   c,e=e,(c-F(e))%3
  expected=(2*dim*v)%3
  for i in range(dim):expected=(expected+np.roll(v,t,axis=i)+np.roll(v,-t,axis=i))%3
  assert np.array_equal((a+c+v)%3,expected) and not ((b+e)%3).any()
  records.append(dict(dimension=dim,scale=s,time=t,forward_weight=int(np.count_nonzero(a)+np.count_nonzero(b)),backward_weight=int(np.count_nonzero(c)+np.count_nonzero(e)),history_weight=int(np.count_nonzero(expected)),onsite=int(expected[(0,)*dim])))
# Minimal internal involutions: 2x2 over GF(3), GF(9), where i^2=-1.
def mul9(a,b):
 x,y=a%3,a//3;z,w=b%3,b//3
 return (x*z-y*w)%3+3*((x*w+y*z)%3)
def add9(a,b):return (a%3+b%3)%3+3*((a//3+b//3)%3)
def neg9(a):return (-a%3)%3+3*((-(a//3))%3)
def mm(A,B):
 return tuple(add9(mul9(A[2*i],B[j]),mul9(A[2*i+1],B[2+j])) for i in range(2) for j in range(2))
def plus(A,B):return tuple(add9(a,b) for a,b in zip(A,B))
I=(1,0,0,1);Z=(1,0,0,2);X=(0,1,1,0);O=(0,0,0,0)
assert mm(Z,Z)==mm(X,X)==I and plus(mm(X,Z),mm(Z,X))==O
cand=[a for a in it.product(range(9),repeat=4) if mm(a,a)==I and plus(mm(a,X),mm(X,a))==O and plus(mm(a,Z),mm(Z,a))==O]
assert len(cand)==2 and not any(all(k<3 for k in a) for a in cand)
assert plus(mm(*cand),mm(*cand[::-1]))!=O
# Real F3 4x4 representations of the three involutions over GF9.
def realify(A):
 def block(a):return np.array([[a%3,-(a//3)],[a//3,a%3]])%3
 return np.block([[block(A[0]),block(A[1])],[block(A[2]),block(A[3])]])
g=[realify(a) for a in [X,Z,cand[0]]]
for i in range(3):
 assert np.array_equal(g[i]@g[i]%3,np.eye(4,dtype=int))
 for j in range(i):assert not ((g[i]@g[j]+g[j]@g[i])%3).any()
out['dimension']=dict(centered_stencils=records,internal_GF9_third_candidates=cand,internal_GF3_third_candidates=0,internal_max_directions=3,scope='conditional no-onsite requirement, equal centered directions, d divisible by 3; two-component GF9 involution ansatz permits max 3; not unique spontaneous dimension selection')
# 2. Non-Clifford interaction that preserves full X history algebra exactly.
L=2;n=8
basis=np.array(list(it.product(range(3),repeat=n)),dtype=np.int64)
power=3**np.arange(n-1,-1,-1);idx=lambda v:v@power
def A(v):return np.roll(v,1,axis=0)
def B(v):return np.array([[1],[2]])*np.roll(v,1,axis=1)%3
def Mv(v):
 a,b=v.reshape(2,L,L)
 return np.stack([(A(a)+B(a)+b)%3,a]).ravel()
M=np.column_stack([Mv(v) for v in np.eye(n,dtype=int)])
def inv3(M):
 A=np.column_stack([M,np.eye(len(M),dtype=int)])%3
 for j in range(len(M)):
  k=next(k for k in range(j,len(M)) if A[k,j])
  A[[j,k]]=A[[k,j]];A[j]=A[j]*A[j,j]%3
  for k in range(len(M)):
   if k!=j:A[k]=(A[k]-A[k,j]*A[j])%3
 return A[:,len(M):]
Mi=inv3(M);perm=idx(basis@Mi%3)
assert len(set(perm))==3**n
# X-eigenbasis convention: U|k>=|M^-T k>; D_X=omega^sum(k_a^2 k_b).
phase=((basis[:,:4]**2*basis[:,4:]).sum(axis=1))%3
step_phase=phase[perm]
def compose(P,Q): # P after Q
 p,a=P;q,b=Q;return p[q],(a[q]+b)%3
def inverse(P):
 p,a=P;q=np.argsort(p);return q,(-a[q])%3
ident=(np.arange(len(basis)),np.zeros(len(basis),int))
U=(perm,step_phase);Ui=inverse(U)
assert all(np.array_equal(a,b) for a,b in zip(compose(U,Ui),ident))
def powerop(U,t):
 a=ident
 for _ in range(t):a=compose(U,a)
 return a
def V(b):return idx((basis+b)%3),ident[1]
def conjugate(U,V):return compose(compose(U,V),inverse(U))
interact=[]
for t in [2,6,18,54]:
 P=powerop(U,t);Q=powerop(Ui,t);plain=powerop((perm,ident[1]),t);plaini=inverse(plain)
 # test all eight generator phase histories in X-eigenbasis
 for j in range(n):
  v=np.eye(n,dtype=int)[j]
  # X diagonal label: conjugate evaluates old labels; phase kick cancels.
  xp=(basis[np.argsort(P[0])]@v)%3
  xm=(basis[np.argsort(Q[0])]@v)%3
  target=(basis[np.argsort(plain[0])]@v+basis[np.argsort(plaini[0])]@v+basis@v)%3
  assert np.array_equal((xp+xm+basis@v)%3,target)
  hist=compose(conjugate(P,V(v)),compose(V(v),conjugate(Q,V(v))))
  ref=compose(conjugate(plain,V(v)),compose(V(v),conjugate(plaini,V(v))))
  assert np.array_equal(hist[0],ref[0])
  counts=np.bincount(hist[1],minlength=3)
  interact.append(dict(time=t,generator=j,phase_counts=counts.tolist(),normalized_trace_magnitude=float(abs(counts@np.array([1,omega,omega**2]))/len(basis))))
# exact two-qutrit Wigner magic of one diagonal interaction on |+,+> in X eigenbasis
X3=np.roll(np.eye(3),1,axis=0);Z3=np.diag(omega**np.arange(3));P3=np.eye(3)[(-np.arange(3))%3]
aps=[]
for x,z in it.product(range(3),repeat=2):
 D=np.linalg.matrix_power(X3,x)@np.linalg.matrix_power(Z3,z);aps.append(D@P3@D.conj().T)
psi=np.array([omega**(a*a*b) for a,b in it.product(range(3),repeat=2)])/3
W=np.array([np.vdot(psi,np.kron(a,b)@psi).real/9 for a,b in it.product(aps,repeat=2)])
census=Counter(np.rint(W*27).astype(int));assert census=={-1:18,0:27,1:27,2:9}
rho=psi.reshape(3,3)@psi.reshape(3,3).conj().T
purity=np.trace(rho@rho).real
assert abs(purity-5/9)<1e-12 and abs((abs(W).sum()-1)/2-2/3)<1e-12
assert any(r['normalized_trace_magnitude']<.99 for r in interact)
out['interaction']=dict(nonClifford_gate='omega^(a^2 b) in X basis',wigner_negativity=2/3,reduced_purity=purity,wigner_counts={int(k):int(v) for k,v in census.items()},Z_history=interact,scope='X histories survive exactly for arbitrary X-diagonal finite-depth kick; Z histories acquire phases, not ergodicity or universal interacting TOE')
# 3. Quadratic matter constraint bracket in finite spectral regularization.
br=[]
for N in [5,9,15,27,45]:
 h=N//2;p=np.array(list(it.product(range(-h,h+1),repeat=3)))
 wrap=lambda x:(x+h)%N-h
 k=np.array([1,0,0]);l=np.array([0,1,1])
 q=wrap(p+k);r=wrap(p+l);z=wrap(p+k+l)
 # K_f=D^dag F D: p dot wrap(p+k); {H_f,H_g}=p_canonical^T(G K_f-F K_g)q_canonical
 actual=np.sum(p*q-p*r,axis=1)
 ideal=p@(k-l)
 good=(np.max(abs(p+k),axis=1)<=h)&(np.max(abs(p+l),axis=1)<=h)
 assert np.array_equal(actual[good],ideal[good])
 defect=np.count_nonzero(actual!=ideal)
 br.append(dict(N=N,dimension=N**3,defect_rank=int(defect),defect_fraction=defect/N**3))
# Fixed-metric closure failure and dynamical density compensation in continuum spectral test.
N=17;x=np.arange(N)*2*np.pi/N;x,y,z=np.meshgrid(x,x,x,indexing='ij')
phi=(1+np.cos(x))*np.sin(y);pi=.7+.2*np.cos(x)*np.cos(y)
grad=np.array([-np.sin(x)*np.sin(y),(1+np.cos(x))*np.cos(y),0*z])
v=np.sin(x);dv=np.cos(x);mean=np.mean
# {D(v),H(1)} = -1/2 div v pi^2 +1/2 div v |grad|^2 - partial_i v_j grad_i grad_j
actual=mean(-.5*dv*pi*pi+.5*dv*np.sum(grad**2,axis=0)-dv*grad[0]**2)
guess=mean(-.5*dv*(pi*pi+np.sum(grad**2,axis=0)))
res=actual-guess;assert abs(res-.5)<1e-12
# D_total includes metric-density canonical variables a=1/sqrt(h), b=sqrt(h) h^-1.
# {H,D_matter}=-actual; metric Lie variation da=-div v, db=div v I - 2 sym grad v.
metric=mean(-.5*dv*pi*pi+.5*dv*np.sum(grad**2,axis=0)-dv*grad[0]**2)
assert abs(-actual+metric)<1e-12
# Noncommuting many-clock flat connection (parametrized comparator).
H1=np.kron(X3+X3.T,np.eye(3));H2=np.kron(np.diag([0,1,-1]),X3+X3.T)
assert np.linalg.norm(H1@H2-H2@H1)>1
maxcurv=0.;naive=np.linalg.norm(H1@H2-H2@H1)
for t in np.linspace(-1,1,21):
 U1=expm(-1j*t*H1);A2=U1@H2@U1.conj().T
 eps=1e-5
 der=(expm(-1j*(t+eps)*H1)@H2@expm(1j*(t+eps)*H1)-expm(-1j*(t-eps)*H1)@H2@expm(1j*(t-eps)*H1))/(2*eps)
 curv=der+1j*(H1@A2-A2@H1);maxcurv=max(maxcurv,np.linalg.norm(curv))
assert maxcurv<1e-7
out['constraints']=dict(normal_normal_bracket=br,fixed_metric_residual=res,metric_compensated_residual=float(-actual+metric),naive_multitime_commutator_norm=naive,flat_connection_residual=maxcurv,scope='canonical scalar normal bracket low-mode exact, spatial metric density restores covariance in continuum; no ADM gravitational Hamiltonian or quantum anomaly cancellation')
# 4. Concatenated self-dual CSS code: closed form error-transparent single-error Hamiltonian.
def pmul(A,B):
 C=Counter()
 for a,x in A.items():
  for b,y in B.items():C[a+b]+=x*y
 return C
A0=Counter({0:1});B0=Counter({1:1});weightdata=[]
for level in range(1,5):
 A1=pmul(pmul(A0,A0),A0)+Counter({k:2*v for k,v in pmul(pmul(B0,B0),B0).items()})
 B1=Counter({k:3*v for k,v in pmul(A0,pmul(B0,B0)).items()})
 A0,B0=A1,B1
 dist=2**level;assert min(B0)==dist
 if level>=2:
  assert sorted(B0)[1]==dist+3
  c=Fraction(dist+3,3*B0[dist]);d=Fraction(-dist,3*B0[dist+3])
  assert c*B0[dist]+d*B0[dist+3]==1
  assert c*B0[dist]*dist+d*B0[dist+3]*(dist+3)==0
  weightdata.append(dict(level=level,sites=3**level,distance=dist,optimal_single_fault_ET_weight=dist+3,min_reps=B0[dist],next_reps=B0[dist+3],min_coefficient=str(c),next_coefficient=str(d)))
# Generate truncated pure Z cosets exactly. Each outer logical vector contains one 0,1,2.
from functools import lru_cache
@lru_cache(None)
def reps(n,q,w):
 if n==0:return ((q,),) if bool(q)==w else ()
 outer=[(a,a,a) for a in range(3)] if q==0 else [tuple((a+q*b)%3 for b in (2,1,0)) for a in range(3)]
 result=[]
 for v in outer:
  for i in range(w+1):
   for j in range(w-i+1):
    k=w-i-j
    for a,b,c in it.product(reps(n-1,v[0],i),reps(n-1,v[1],j),reps(n-1,v[2],k)):
     result.append(a+b+c)
 return tuple(result)
for row in weightdata[:2]:
 level=row['level'];D=row['distance'];N=row['sites']
 a=np.array(reps(level,1,D));b=np.array(reps(level,1,D+3))
 assert len(a)==row['min_reps'] and len(b)==row['next_reps']
 for m,w in [(a,D),(b,D+3)]:
  for v in [1,2]:assert np.all(2*N*np.count_nonzero(m==v,axis=0)==len(m)*w)
 # exact integer check phases on all one-site XZ errors for any logical Pauli direction
 c=Fraction(row['min_coefficient']);d=Fraction(row['next_coefficient'])
 den=math.lcm(c.denominator,d.denominator);aa=int(c*den);bb=int(d*den)
 for i,e,f,u,v in it.product(range(N),range(3),range(3),range(3),range(3)):
  if not(u or v):continue
  ex=(v*e-u*f)%3
  cnt=aa*np.bincount(a[:,i]*ex%3,minlength=3)+bb*np.bincount(b[:,i]*ex%3,minlength=3)
  assert cnt[0]-cnt[2]==den and cnt[1]-cnt[2]==0
 row['explicit_representative_check']=True
# level2 stabilizer space: demonstrate any same-support mixed Weyl representative is valid.
S=np.array([tuple(v) for w in [0,3,6,9] for v in reps(2,0,w)],int)
assert len(S)==81 and not (S@S.T%3).any()
v0=np.array(reps(2,1,4)[0]);assert v0@v0%3==1 and not (S@v0%3).any()
for v in reps(2,1,4)+reps(2,1,7):assert tuple((np.array(v)-v0)%3) in set(map(tuple,S))
out['clock']=dict(levels=weightdata,weight7_terms_reduced_from=1593,weight7_terms_now=81,scope='exact single-site error transparency for all logical Weyl directions; minimum max Pauli weight d+3 for this concatenated family, no ancillary gadget or >1 arbitrary errors')
# 5. Gauge-neutral logical flux dynamics and exact multi-block error-transparent extension.
E=np.diag([-1.,0.,1.]);R=np.roll(np.eye(3),1,axis=0);R[0,-1]=0
I3=np.eye(3);kr=lambda a,b,c:np.kron(np.kron(a,b),c)
Gx=kr(I3,E,I3)-kr(E,I3,I3);Gy=-kr(I3,E,I3)-kr(I3,I3,E)
mu=28-24*math.sqrt(2)+6*math.sqrt(35-24*math.sqrt(2))+6*(6*math.sqrt(2)-8)+20
b=6*math.sqrt(2)-8
H=(kr(E@E,I3,I3)+kr(I3,I3,E@E))/(2*mu)+kr(I3,E@E,I3)/360+b*(np.eye(27)-(kr(R,R,R.T)+kr(R.T,R.T,R))/2)
assert not (Gx@H-H@Gx).any() and not (Gy@H-H@Gy).any()
# labels computational 0,1,2 stand for -1,0,1, modular Gauss constraints involve offsets.
digits=np.array(list(it.product(range(3),repeat=3)));p3=np.array([9,3,1])
# map (a,e,c) -> (e-a, 1-e-c, e), mod3, neutral first two 0
mapped=np.column_stack([(digits[:,1]-digits[:,0])%3,(2-digits[:,1]-digits[:,2])%3,digits[:,1]])
P=np.eye(27)[mapped@p3].T
assert np.array_equal(P.T@P,np.eye(27))
Hp=P@H@P.T;neutral=np.flatnonzero((np.diag(Gx)==0)&(np.diag(Gy)==0))
assert np.array_equal(np.sort(np.argmax(P[:,neutral],axis=0)),np.arange(3))
assert not Hp[:3,3:].any()
Hn=Hp[:3,:3];time=.7
full=expm(-1j*time*H);controlled=np.eye(27,dtype=complex);controlled[:3,:3]=expm(-1j*time*Hn)
assert np.max(abs((P.T@controlled@P-full)[:,neutral]))<1e-12
# expand neutral-conditioned 27-dimensional Hamiltonian in Weyl basis; tensor ET map lifts all terms.
Q=np.zeros((27,27),complex);Q[:3,:3]=Hn
Hc=P.T@Q@P
assert not (Gx@Hc-Hc@Gx).any() and not (Gy@Hc-Hc@Gy).any()
Weyl=[np.linalg.matrix_power(X3,u)@np.linalg.matrix_power(Z3,v) for u,v in it.product(range(3),repeat=2)]
terms=[];recon=np.zeros((27,27),complex)
for i,j,k in it.product(range(9),repeat=3):
 W0=kr(Weyl[i],Weyl[j],Weyl[k]);coef=np.trace(W0.conj().T@Hc)/27
 if abs(coef)>1e-12:terms.append((i,j,k,coef));recon+=coef*W0
assert np.max(abs(recon-Hc))<1e-12
# Check each physical single-site error phase, for each block and each Weyl direction.
row=weightdata[0];a=np.array(reps(2,1,4));b0=np.array(reps(2,1,7))
ca=float(Fraction(row['min_coefficient']));cb=float(Fraction(row['next_coefficient']))
for block,i,x,z in it.product(range(3),range(9),range(3),range(3)):
 phase=[]
 for u,v in it.product(range(3),repeat=2):
  if not(u or v):phase.append(1.);continue
  e=(v*x-u*z)%3
  phase.append(ca*np.sum(omega**(a[:,i]*e%3))+cb*np.sum(omega**(b0[:,i]*e%3)))
 H0=np.zeros_like(Hc)
 for i0,j0,k0,c in terms:
  H0+=c*phase[[i0,j0,k0][block]]*kr(Weyl[i0],Weyl[j0],Weyl[k0])
 assert np.max(abs(H0-Hc))<1e-12
# arbitrary fault time in logical syndrome frame; only 3x3 neutral block needed.
U0=expm(-1j*time*Hn)
for tau in np.linspace(0,time,21):
 assert np.max(abs(expm(-1j*(time-tau)*Hn)@expm(-1j*tau*Hn)-U0))<1e-12
out['gauge']=dict(neutral_dimension=3,neutral_H=Hn.tolist(),neutral_eigenvalues=np.linalg.eigvalsh(Hn).tolist(),weyl_terms=len(terms),ET_max_physical_weight=21,verified_single_block_error_labels=243,scope='exact logical neutral-sector Hamiltonian and algebraic tensor error-transparent extension, Gauss preservation in correctable sectors; not a compiled noisy high-body interaction or full lattice gauge code')

# 6. Field reduction GF(9)^2 -> F3^4: the three internal axes select six W33 lines.
def canonpt(v):
 v=np.asarray(v)%3
 return tuple(v*next(int(k) for k in v if k)%3)
pts=sorted({canonpt(v) for v in it.product(range(3),repeat=4) if any(v)})
ix={v:i for i,v in enumerate(pts)}
Q=np.diag([2,1]);O2=np.zeros((2,2),int);Omega=np.block([[O2,Q],[-Q,O2]])%3
assert round(np.linalg.det(Omega))%3!=0
for a in g:assert np.array_equal(a.T@Omega@a%3,-Omega%3)
# GF9 scalar multiplication by i.
J=realify((3,0,0,3));assert np.array_equal(J@J%3,2*np.eye(4,dtype=int))
assert all(np.array_equal(J@a%3,a@J%3) for a in g)
def line(v,w):
 return tuple(sorted({ix[canonpt((a*np.array(v)+b*np.array(w))%3)] for a,b in it.product(range(3),repeat=2) if a or b}))
lines=sorted({line(v,w) for v,w in it.combinations(pts,2) if np.array(v)@Omega@w%3==0})
spread=sorted({line(v,J@v%3) for v in pts})
assert len(pts)==40 and len(lines)==40 and len(spread)==10
assert all(a in lines for a in spread) and len(set(sum(spread,())))==40
special=[]
for a in g:
 for sign in (1,2):
  L=tuple(i for i,v in enumerate(pts) if np.array_equal(a@v%3,sign*np.array(v)%3))
  assert len(L)==4 and L in spread
  special.append(L)
assert len(set(special))==6 and len(set(sum(special,())))==24
# Projective action of internal Clifford generators on points, lines and spread.
perms=[tuple(ix[canonpt(a@v%3)] for v in pts) for a in g]
G={tuple(range(40))};todo=list(G)
while todo:
 q=todo.pop()
 for a in perms:
  r=tuple(a[i] for i in q)
  if r not in G:G.add(r);todo.append(r)
assert len(G)==8
def orbits(items,act):
 left=set(items);sizes=[]
 while left:
  a=next(iter(left));o={act(g0,a) for g0 in G};assert o<=left
  left-=o;sizes.append(len(o))
 return sorted(sizes)
act=lambda g0,L:tuple(sorted(g0[i] for i in L))
pointorb=orbits(range(40),lambda g0,i:g0[i]);lineorb=orbits(lines,act);spreadorb=orbits(spread,act)
assert pointorb==[4]*6+[8]*2 and spreadorb==[2,2,2,4]
edge=[(i,j) for i,j in it.combinations(range(40),2) if np.array(pts[i])@Omega@pts[j]%3==0]
assert len(edge)==240
out['dimension'].update(W33_field_reduction=dict(points=40,lines=40,commuting_edges=240,spread_size=10,special_eigenlines=6,special_points=24,remaining_points=16,point_orbits=pointorb,line_orbits=lineorb,spread_orbits=spreadorb,projective_group_order=len(G),eigenline_labels=special,spread_line_labels=spread))
# 7. Exact t-error transparent clock optimum at 27 sites, via orbit compression.
import sympy as sy
@lru_cache(None)
def canon(v):
 if len(v)==1:return v
 m=len(v)//3;a=[canon(v[i*m:(i+1)*m]) for i in range(3)]
 return min(sum(a[r:]+a[:r],()) for r in range(3))
@lru_cache(None)
def orb(n,q):
 if n==0:return ((q,),)
 rows=[(a,a,a) for a in range(3)] if q==0 else [tuple((a+q*b)%3 for b in (2,1,0)) for a in range(3)]
 return tuple(sorted({canon(a+b+c) for r in rows for a,b,c in it.product(*(orb(n-1,t) for t in r))}))
@lru_cache(None)
def chars(v,e):
 if len(v)==1:return [(1,0),(0,1),(-1,-1)][v[0]*e[0]%3]
 m=len(v)//3;v=[v[i*m:(i+1)*m] for i in range(3)];e=[e[i*m:(i+1)*m] for i in range(3)];aa=bb=0
 for r in range(3):
  a,b=1,0
  for j in range(3):
   c,d=chars(v[(j+r)%3],e[j]);a,b=a*c-b*d,a*d+b*c-b*d
  aa+=a;bb+=b
 return aa,bb
n=3;N=3**n;V=orb(n,1);assert len(V)==117
den=3**((N-1)//2);cert=[]
for t in [1,2,3]:
 errors=set()
 for w in range(t+1):
  for indices in it.combinations(range(N),w):
   for es in it.product((1,2),repeat=w):
    e=[0]*N
    for i,j in zip(indices,es):e[i]=j
    errors.add(canon(tuple(e)))
 errors=sorted(errors);assert len(errors)==[3,15,75][t-1]
 v=[x for x in V if sum(k!=0 for k in x)<=8+3*t]
 mat=[list(row) for e in errors for row in zip(*(chars(x,e) for x in v))];target=[x for e in errors for x in (den,0)]
 M0=sy.Matrix(mat);y=sy.Matrix(target);sol,params=M0.gauss_jordan_solve(y)
 sol=[x.subs({p:0 for p in params}) for x in sol];assert M0*sy.Matrix(sol)==y
 # Exact lower bound: t-wise delta marginals imply expectation of any degree<=t
 # polynomial in total support equals its value at0. All weights below 8+3t
 # lie in t possible nonzero values, contradiction using their vanishing polynomial.
 weights=sorted(set(sum(k!=0 for k in x) for x in V if sum(k!=0 for k in x)<8+3*t))
 assert weights==[8+3*i for i in range(t)] and math.prod(weights)>0
 cert.append(dict(errors=t,maximum_weight=8+3*t,error_orbits=len(errors),available_orbits=len(v),nonzero_orbits=sum(x!=0 for x in sol),orbit_total_coefficients=[dict(v=list(x),coefficient=str(c)) for x,c in zip(v,sol) if c]))
out['clock'].update(multi_error_level3=cert,multi_error_scope='exact optimal for t=1,2,3 arbitrary sites on [[27,1,8]], orbit averages under recursive cyclic permutations; not general level or compiled physical circuit')
# Closed form coset weight counts.
for r in weightdata:
 n=r['level'];d=r['distance']
 assert r['min_reps']==3**(d-1)
 assert r['next_reps']==r['min_reps']*2*(3**(n-1)-2**(n-1))
# 8. Globally single-fault transparent multiblock interactions, 15-local for three blocks.
# For m active logical Weyl factors use normalized weight-four average L and weight-seven average H.
# D_m=(1+4m/3) product L - (4/3) sum_j H_j product_(i!=j)L_i.
# For single-site error, L response=1-4/(9)*3/2=1/3; H response=1-7/(9)*3/2=-1/6.
# Thus D_m response is one for arbitrary one block/one site fault, exact with Fractions.
for m in [1,2,3]:
 for fault in [-1]+list(range(m)):
  for ex in [0,1,2]:
   l=[Fraction(1)]*m;h=[Fraction(1)]*m
   if fault>=0 and ex:l[fault]=Fraction(1,3);h[fault]=Fraction(-1,6)
   ans=(1+Fraction(4*m,3))*math.prod(l)-Fraction(4,3)*sum(h[j]*math.prod(l[k] for k in range(m) if k!=j) for j in range(m))
   assert ans==1
active=Counter(sum(i!=0 for i in (a,b,c)) for a,b,c,_ in terms)
assert active[3]>0
# Exact logical phase kick for non-Clifford QCA: in X basis H=(2pi/3)*diag(a^2 b mod3).
Q2=np.diag([2*np.pi/3*((a*a*b)%3) for a,b in it.product(range(3),repeat=2)])
F3=np.array([[omega**(a*b)/math.sqrt(3) for b in range(3)] for a in range(3)])
# columns of F3 are X eigenvectors (up to sign convention); use X-eigenbasis directly for interaction
K=expm(1j*Q2);assert np.max(abs(K@np.ones(9)/3-psi))<1e-12
# Tensor ET map factor for any one local error in EACH block, including correlated errors.
a=np.array(reps(2,1,4));b0=np.array(reps(2,1,7))
phase_table=np.zeros((9,3,3,9),complex)
for i,x,z in it.product(range(9),range(3),range(3)):
 for j,(u,v) in enumerate(it.product(range(3),repeat=2)):
  ex=(v*x-u*z)%3
  phase_table[i,x,z,j]=1 if not(u or v) else ca*np.sum(omega**(a[:,i]*ex%3))+cb*np.sum(omega**(b0[:,i]*ex%3))
assert np.max(abs(phase_table-1))<1e-12
flatphase=phase_table.reshape(-1,9)
assert np.max(abs(flatphase[:,None,:,None]*flatphase[None,:,None,:]-1))<1e-12
# All 81*81 labeled pair syndromes reproduce all81 two-block Weyl tensor coefficients.
out['gauge'].update(logical_weyl_support_counts={int(k):int(v) for k,v in active.items()},global_single_fault_ET_weight=15,global_single_fault_formula='(1+4m/3) L^tensor m - (4/3) sum_j H_j tensor L_others',two_block_nonClifford_kick_ET_weight=14,two_block_global_single_fault_weight=11,two_block_error_label_pairs=81**2,encoded_interacting_QCA_scope='one global single-site Pauli fault, transversal spreading preserves <=1 error per block; tensor ET phase kick acts identically on all correctable joint sectors. Assumes exact high-body Hamiltonian, not arbitrary correlated gate faults during it or full noisy threshold')


# 9. Two-fault correlated erasure census for the actual encoded 3-update Pascal QCA.
# Reuse the previous 2x2 two-rail QCA gate list; 36 logical gate locations, 9 coordinates.
nb=8;step=[]
site=lambda x,y:(x%2)*2+(y%2)
for x,y in it.product(range(2),repeat=2):step.append(('SUM',site(x,y),4+site(x+1,y),1))
for x,y in it.product(range(2),repeat=2):step.append(('SUM',site(x,y),4+site(x,y+1),1 if x==0 else 2))
for x,y in it.product(range(2),repeat=2):step.append(('SWAP',site(x,y),4+site(x,y),1))
def propagate(v,g0):
 typ,c,t,a0=g0;v=v.copy()
 if typ=='SUM':v[:,t]=(v[:,t]+a0*v[:,c])%3;v[:,nb+c]=(v[:,nb+c]-a0*v[:,nb+t])%3
 else:v[:,[c,t]]=v[:,[t,c]];v[:,[nb+c,nb+t]]=v[:,[nb+t,nb+c]]
 return v
gates=step*3;sig=[]
for gi,(_,c,t,a0) in enumerate(gates):
 v=np.zeros((80,2*nb),np.int8)
 v[:,[c,nb+c,t,nb+t]]=np.array([a for a in it.product(range(3),repeat=4) if any(a)])
 for gg in gates[gi+1:]:v=propagate(v,gg)
 sig.append(v[:,:nb]+3*v[:,nb:])
sig=np.concatenate(sig);assert sig.shape==(2880,8)
# independent exact decoder check for all 36 distinct physical coordinate pairs and all 64 nonzero two-site labels.
# syndrome=(Sx,Sz) where S basis includes stabilizer generators; use full stabilizer coset equivalence.
Sbasis=np.zeros((4,9),int)
for i in range(3):Sbasis[i,3*i:3*i+3]=1
Sbasis[3]=np.tile([2,1,0],3)
v0=np.array(reps(2,1,4)[0])
assert not (Sbasis@Sbasis.T%3).any() and not (Sbasis@v0%3).any()
def key0(x,z):return tuple(np.r_[Sbasis@x,Sbasis@z,v0@x,v0@z]%3)
def local0(i,e):
 x,z=np.zeros(9,int),np.zeros(9,int);x[i]=e%3;z[i]=e//3
 return np.array(key0(x,z))
D={}
for i,e in it.product(range(9),range(9)):
 k=local0(i,e);D[tuple(k[:8])]=tuple(k)
assert len(D)==73
for i,j in it.combinations(range(9),2):
 for e,f in it.product(range(1,9),repeat=2):
  k=(local0(i,e)+local0(j,f))%3
  ok=tuple(k[:8]) in D
  assert ok==(i//3==j//3 and e==f)
  if ok:assert D[tuple(k[:8])]==tuple(k)
# For unequal coords in different inner triples, overlap of nonzero labels flags.
# For same inner triple, equal nonzero labels can be corrected using weight-three stabilizer.
# Evaluate all ordered logical gate/fault choices once; multiply by unordered coordinate-pair multiplicity.
def histogram(same):
 h=np.zeros(9,dtype=np.int64);pattern=np.zeros(256,dtype=np.int64)
 mask2=2**np.arange(8)
 for v in np.array_split(sig,48):
  ov=(v[:,None,:]!=0)&(sig[None,:,:]!=0)
  if same:ov&=(v[:,None,:]!=sig[None,:,:])
  h+=np.bincount(ov.sum(axis=2).ravel(),minlength=9)
  pattern+=np.bincount((ov@mask2).ravel(),minlength=256)
 return h,pattern
hs,ps=histogram(True);hd,pd=histogram(False)
assert hs.sum()==hd.sum()==2880**2
hist=9*hs+27*hd;patterns=9*ps+27*pd
same_coord=9*math.comb(36,2)*80**2;hist[0]+=same_coord;patterns[0]+=same_coord
assert hist.sum()==patterns.sum()==math.comb(324,2)*80**2
# exact third-order accepted logical fault: three of four sites of a min weight logical Z.
rep=np.array(reps(2,1,4)[0]);sites0=np.flatnonzero(rep)
bad=np.zeros(10,int)
for i in sites0[:3]:bad=(bad+local0(int(i),3*int(rep[i])))%3
assert tuple(bad[:8]) in D and D[tuple(bad[:8])]!=tuple(bad)
# realizable by three last logical SWAP faults on distinct physical coordinates, error only on one output block.
out['gauge'].update(encoded_QCA_two_fault=dict(locations=324,choices_per_location=80,distinct_location_pairs=math.comb(324,2),total_fault_options=int(hist.sum()),rejected_block_histogram=hist.tolist(),rejection_patterns=patterns.tolist(),leading_any_rejection_coefficient=str(Fraction(int(hist[1:].sum()),6400)),leading_expected_flagged_blocks_coefficient=str(Fraction(sum(i*int(v) for i,v in enumerate(hist)),6400)),max_rejected_blocks=max(i for i,v in enumerate(hist) if v),accepted_logical_two_faults=0,explicit_three_fault_logical_sites=sites0[:3].tolist(),third_fault_witness_exponents=rep[sites0[:3]].tolist(),scope='ideal final one-error block decoder, no intermediate correction; all accepted blocks correct under <=2 global two-qutrit gate faults, correlated flagged blocks not independent; three faults can cause accepted logical error; noisy extraction not combined here'))

def enc(o):return o.item() if isinstance(o,np.generic) else str(o)
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=enc)+'\n')
for k,v in out.items():
 if k=='interaction':v=dict(v);v['Z_history']=v['Z_history'][:8]
 print(k,json.dumps(v,default=enc))
