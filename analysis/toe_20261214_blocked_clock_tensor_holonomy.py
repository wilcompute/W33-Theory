"""TOE: positive blocked W33 scalar, autonomous clock, discrete tensor gauge, higher Pascal holonomy, erasure recovery."""
import itertools as it, math, json, sys
from collections import Counter
from pathlib import Path
import numpy as np
import sympy as s
out={};rng=np.random.default_rng(20261214)
# 1. Exact two-step Gaussian transfer and strictly finite-range positive comparator.
V=np.array([v for v in it.product([0,1,-1],repeat=4) if any(v) and next(x for x in v if x)==1])
a=28-24*math.sqrt(2)+6*math.sqrt(35-24*math.sqrt(2));b=6*math.sqrt(2)-8
w=np.array([a,b,1,1])[np.sum(V*V,axis=1)-1];tem=V[:,0]!=0
mu=a+6*b+20
assert np.max(abs(V.T@np.diag(w)@V-mu*np.eye(4)))<1e-12
def AB(k,m2=1.):
 B=sum(w[tem]*np.cos(V[tem,1:]@k))
 A=m2+2*w[tem].sum()+sum(2*w[~tem]*(1-np.cos(V[~tem,1:]@k)))
 return A,B
def cov(A,B,n):
 lam=2*B/(A+math.sqrt(A*A-4*B*B))
 return lam**abs(n)/math.sqrt(A*A-4*B*B)
samples=[]
for k in rng.uniform(-np.pi,np.pi,(64,3)):
 A,B=AB(k);assert A>2*abs(B)
 lam=2*B/(A+math.sqrt(A*A-4*B*B))
 # Explicit integrate odd sites in cyclic time (32 sites). Schur complement is tridiagonal on even slices.
 N=32;S=np.roll(np.eye(N),1,axis=0);M=A*np.eye(N)-B*(S+S.T);ev=np.arange(0,N,2);od=np.arange(1,N,2)
 T=M[np.ix_(ev,ev)]-M[np.ix_(ev,od)]@np.linalg.solve(M[np.ix_(od,od)],M[np.ix_(od,ev)])
 P=np.roll(np.eye(N//2),1,axis=0)
 expect=(A-2*B*B/A)*np.eye(N//2)-B*B/A*(P+P.T)
 assert np.max(abs(T-expect))<1e-12
 assert np.max(abs(np.linalg.inv(T)-np.linalg.inv(M)[np.ix_(ev,ev)]))<1e-12
 # Reflection Hankel for coarse link and original site.
 H=np.array([[cov(A,B,i+j) for i in range(4)] for j in range(4)])
 H2=np.array([[cov(A,B,2*(i+j+1)) for i in range(4)] for j in range(4)])
 assert np.linalg.eigvalsh(H).min()>-1e-12 and np.linalg.eigvalsh(H2).min()>-1e-12
 # Local comparator A times blocked inverse covariance.
 assert np.linalg.eigvalsh(A*T).min()>0
 samples.append(lam)
# Zero B on (k,0,0), linear in cos k.
const=a+4*b+4;coef=2*b+8+8
theta=math.acos(-const/coef)
A,B=AB(np.array([theta,0,0]));assert abs(B)<1e-12
# Direct finite integer kernel coefficients for comparator using cosine Laurent sums.
# For real symmetric support weights, each temporal vector first coord=1.
# A(k) = m^2+2 sum_all w - sum_spatial w(e^iv+e^-iv)
# B(k) = sum_tem w e^iv (symmetric).
Ac=Counter({(0,0,0):1+2*w.sum()});Bc=Counter()
for v,ww in zip(V,w):
 z=tuple(v[1:])
 if v[0]:Bc[z]+=float(ww)
 else:Ac[z]-=float(ww);Ac[tuple(-np.array(z))]-=float(ww)
def conv(C,D):
 E=Counter()
 for p,c in C.items():
  for q,d in D.items():E[tuple(np.array(p)+q)]+=c*d
 return E
AA=conv(Ac,Ac);BB=conv(Bc,Bc)
K=Counter()
for p,c in AA.items():K[(0,*p)]+=c
for p,c in BB.items():K[(0,*p)]-=2*c;K[(1,*p)]-=c;K[(-1,*p)]-=c
K={p:c for p,c in K.items() if abs(c)>1e-10}
assert max(abs(p[0]) for p in K)==1 and max(max(abs(x) for x in p[1:]) for p in K)==2
for _ in range(32):
 k=rng.uniform(-np.pi,np.pi,4);A,B=AB(k[1:]);val=sum(c*np.cos(np.dot(p,k)) for p,c in K.items())
 assert abs(val-(A*A-2*B*B*(1+np.cos(k[0]))))<1e-9
# Massless dispersion with original time unit: q=2*k0, E=-log(lambda^2)/2.
for _ in range(12):
 k=rng.normal(size=3)*1e-3;A,B=AB(k,0);E=math.acosh(A/(2*B))
 assert abs(E/np.linalg.norm(k)-1)<1e-5
out['transfer']=dict(mu=mu,sample_min_lambda=min(samples),sample_max_lambda=max(samples),B_zero_theta=theta,B_zero_cos=-const/coef,local_kernel_nonzero_offsets=len(K),spatial_range=2,coarse_temporal_range=1,blocked_kernel='A-2B^2/A*(1+cos q)',local_comparator='A^2-2B^2*(1+cos q)',scope='free scalar only, positive two-step transfer, zero eigenvalues at B=0; comparator preserves dispersion not original covariance')
# 2. Internal reversible Fibonacci approximants and autonomous continuous-valued temporal resource.
word='A'
for _ in range(27):word=''.join('AB' if c=='A' else 'A' for c in word)
alpha=(math.sqrt(5)-1)/2
assert all((math.floor((n+2)*alpha)-math.floor((n+1)*alpha)==(c=='A')) for n,c in enumerate(word[:10000]))
def mul(g,h):
 k,e=g;l,f=h;v=tuple((f[a]+e[(a+l)%3])%9 for a in range(3))
 return ((k+l)%3,tuple((a-v[0])%9 for a in v))
I=(0,(0,0,0));T=(0,(0,1,8));X=(1,(0,0,0))
clock=[];p,q=1,2
for _ in range(15):
 j=p;g=I;letters=[]
 for n in range(q):
  c='A' if j>=q-p else 'B';letters.append(c);g=mul(T if c=='A' else X,g);j=(j+p)%q
 assert j==p and letters.count('A')==p
 h=g;order=1
 while h!=I:h=mul(g,h);order+=1;assert order<=9
 approx=''.join(letters);periodic=approx*(len(word)//q+1)
 prefix=next((n for n,(a0,b0) in enumerate(zip(word,periodic)) if a0!=b0),len(word))
 assert prefix>=q-2
 clock.append(dict(p=p,q=q,prefix=prefix,block_order=order,clock_data_projective_period=q*order))
 p,q=q,p+q
# Exact finite permutation (clock, data projective group) and invertibility by reverse clock update.
for r in clock[:7]:
 p,q=r['p'],r['q'];imgs=set()
 for j,k in it.product(range(q),range(3)):
  jj=(j+p)%q;kk=k+(j<q-p);imgs.add((jj,kk%3))
 assert len(imgs)==3*q
# Quantum Choi Wigner negativity of fixed irrational diagonal gate.
omega=np.exp(2j*np.pi/3);XM=np.roll(np.eye(3),1,axis=0);ZM=np.diag(omega**np.arange(3));P=np.eye(3)[(-np.arange(3))%3]
A=[]
for x,z in it.product(range(3),repeat=2):
 D=np.linalg.matrix_power(XM,x)@np.linalg.matrix_power(ZM,z);A.append(D@P@D.conj().T)
AA=[np.kron(x,y) for x,y in it.product(A,repeat=2)]
def negativity(theta):
 U=np.diag(np.exp(1j*np.array([0,theta,-theta])));psi=U.ravel()/math.sqrt(3)
 W=np.array([np.vdot(psi,a@psi).real/9 for a in AA])
 vals=[(1+2*math.cos(delta+2*math.pi*k/3))/27 for delta in [2*theta,-theta,-theta] for k in range(3)]
 assert np.max(abs(np.sort(W)-np.sort([0]*54+vals*3)))<1e-12
 return (abs(W).sum()-1)/2
for n in range(128):negativity(2*np.pi*alpha*n)
th=np.linspace(0,2*np.pi,65536,endpoint=False)
neg=np.zeros_like(th)
for delta in [2*th,-th,-th]:
 for k in range(3):neg+=np.maximum(0,-(1+2*np.cos(delta+2*np.pi*k/3)))/9
mean=math.sqrt(3)/math.pi-1/3
assert abs(neg.mean()-mean)<1e-8
out['clock']=dict(approximants=clock,irrational_phase_mean_negativity=mean,quadrature_mean=float(neg.mean()),maximum_grid=float(neg.max()),scope='fixed reversible clock initialized in a basis state, rational approximants periodic; continuous-valued autonomous phase resource not a time crystal')
# 3. Compact discrete microscopic tensor gauge redundancy over F3.
def rref(A):
 A=np.asarray(A,dtype=np.int64).copy()%3;r=0;piv=[]
 for j in range(A.shape[1]):
  k=np.flatnonzero(A[r:,j])
  if not len(k):continue
  k=r+k[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*A[r,j]%3
  coeff=A[:,j].copy();coeff[r]=0;A=(A-coeff[:,None]*A[r])%3;piv.append(j);r+=1
  if r==len(A):break
 return A,piv
def rank(A):return len(rref(A)[1])
def null(A):
 A,p=rref(A);f=[j for j in range(A.shape[1]) if j not in p];B=np.zeros((A.shape[1],len(f)),int);B[f]=np.eye(len(f),dtype=int);B[p]=-A[:len(p),f]%3;return B
records=[]
for L in [1,2,3,4,6]:
 N=L**3;I0=np.eye(N,dtype=int);O=0*I0;idx=np.arange(N).reshape((L,)*3)
 x,y,z=[I0[:,np.roll(idx,1,axis=j).ravel()]-I0 for j in range(3)]
 G=np.block([[2*x,O,O],[O,2*y,O],[O,O,2*z],[y,x,O],[z,O,x],[O,z,y]])
 C=np.column_stack([-y@y-z@z,-x@x-z@z,-x@x-y@y,2*x@y,2*x@z,2*y@z])
 assert not (C@G%3).any();rg,rc=rank(G),rank(C);k=6*N-rg-rc
 assert k==2*N+(10 if L%3==0 else 4)
 if L>=3:
  h=np.zeros(6*N,int);h[3*N:4*N]=z[:,0];h[4*N:5*N]=-y[:,0]
  assert np.count_nonzero(h)==4 and not (C@h%3).any()
  assert rank(np.column_stack([G,h]))==rg+1
 records.append(dict(L=L,sites=N,k=k,rank_G=rg,rank_C=rc,kernel_G=3*N-rg,cokernel_C=N-rc))
# Concrete lattice Leibniz and Jacobi counterexamples for forward derivative.
L=5;I0=np.eye(L,dtype=int);D=np.roll(I0,-1,axis=0)-I0
u,v,z=I0[:,0],I0[:,1],I0[:,2]
assert np.any(D@(u*v)-(D@u)*v-u*(D@v))
br=lambda a,b:a*(D@b)-b*(D@a)
jac=[]
for u,v,z in it.product(I0.T,repeat=3):
 J=br(u,br(v,z))+br(v,br(z,u))+br(z,br(u,v))
 if J.any():jac.append(J.tolist())
assert jac
out['tensor_gauge']=dict(ranks=records,logical_dimension='2 L^3 + 4 + 6*[3 divides L]',local_X_logical_weight=4,forward_bracket_nonzero_basis_jacobi_count=len(jac),scope='exact finite-field CSS gauge redundancy, extensive local logicals, not massless gravitational Hamiltonian')
# 4. Higher ternary cyclic holonomies. Use polynomial coefficients of (1+J)^t.
def val(a):
 return next((i for i,c in enumerate(a) if c%3),len(a))
def polys(r):
 return [np.array([math.comb(i,j)%3 if j<=i else 0 for j in range(r)],int) for i in range(r)]
def vp(t,r):
 if t==0:return r
 p=1
 while t%3==0:p*=3;t//=3
 return p
def sector(r,t,P):
 a,b,c=t;one=P[0];F=one+P[a]+P[b];G=one+P[(2*a)%r]+P[c];U=P[a]-one
 # (1+J)^r=1
 m=min(val(F),val(G));g=min(m,val(U))
 q0=min(vp(x,r) for x in t)
 special=q0<r and (a//q0+b//q0)%3==0 and (2*(a//q0)+c//q0)%3==0
 assert g==q0 and m==(2*q0 if special else q0)
 return m,g
def burnside(r,L,m,g):
 return sum(3**(2*L*min(m,vp(t,r))+3*min(g,vp(t,r))) for t in range(r))//r
hol=[]
for r in [3,9,27]:
 P=polys(r);cnt=Counter(sector(r,t,P) for t in it.product(range(r),repeat=3))
 assert sum(cnt.values())==r**3
 if r==3:assert cnt=={(3,3):1,(2,1):2,(1,1):24}
 for g in [3**i for i in range(round(math.log(r,3)))]:
  assert cnt[g,g]==24*(r//(3*g))**3 and cnt[2*g,g]==2*(r//(3*g))**3
 vals={str(L):str(sum(n*burnside(r,L,m,g) for (m,g),n in cnt.items())) for L in [3,9]}
 hol.append(dict(layers=r,sectors=[dict(m=m,g=g,count=n) for (m,g),n in sorted(cnt.items())],GSD=vals))
# Independent matrix rank and fixed-space checks of 9-layer reduced complexes and L=3 full chain.
r=9;P=np.roll(np.eye(r,dtype=int),1,axis=0);I0=np.eye(r,dtype=int);O=0*I0
def dims(H1,H2,P0,j):
 r1,r2=rank(H1),rank(H2);k=H1.shape[1]-r1-r2
 B=(np.linalg.matrix_power(P0,j)-np.eye(P0.shape[0],dtype=int))@null(H1)%3
 return k,k-rank(np.column_stack([H2,B]))+r2
Pcoef=polys(r)
for t in [(0,0,0),(1,0,0),(1,2,1),(3,0,0),(3,6,3)]:
 x,y,z=[np.linalg.matrix_power(P,i) for i in t];F=I0+x+y;G=I0+x@x+z;U=x-I0
 Q1=np.column_stack([G,F]);Q2=np.vstack([-F,G])
 T1=np.column_stack([G,U,F]);T2=np.block([[-U,-F,O],[G,O,-F],[O,G,U]])
 m,g=sector(r,t,Pcoef)
 for j in [1,3,0]:
  v=vp(j,r)
  assert dims(Q1,Q2,np.kron(np.eye(2,dtype=int),P),j)==(2*m,2*min(m,v))
  assert dims(T1,T2,np.kron(np.eye(3,dtype=int),P),j)==(3*g,3*min(g,v))
direct=[];L=3;N=r*L**3;I0=np.eye(N,dtype=int);O=0*I0;idx=np.arange(N).reshape(L,L,L,r)
def shift(i,a):
 M=O.copy()
 for p in it.product(range(L),range(L),range(L),range(r)):
  q=list(p);q[i]=(q[i]+1)%L
  if p[i]==L-1:q[3]=(q[3]+a)%r
  M[idx[tuple(q)],idx[p]]=1
 return M
for t in [(1,0,0),(1,2,1),(3,6,3)]:
 x,y,z=[shift(i,a) for i,a in enumerate(t)];u=x-I0;F=I0+x+y;G=I0+x@x+z
 H1=np.column_stack([G,u@F,F@F]);H2=np.block([[-u@F,-F@F,O],[G,O,-F],[O,G,u]])
 assert not (H1@H2%3).any()
 m,g=sector(r,t,Pcoef);k,f=dims(H1,H2,np.kron(np.eye(3*L**3,dtype=int),P),1)
 assert (k,f)==(2*L*m+3*g,2*L+3)
 direct.append(dict(t=t,k=k,fixed=f))
# Quotient mobile electric group nilpotence and linked flux transport on orbit representation.
groups=[]
for r in [3,9,27]:
 P=np.roll(np.eye(r,dtype=int),1,axis=0);J=P-np.eye(r,dtype=int);powers=[rank(np.linalg.matrix_power(J,i)) for i in range(r)] # int64 fine for <=27
 assert powers==list(range(r,0,-1))
 # diagonal quotient removes one dimension of each nonzero image
 groups.append(dict(layers=r,quotient_order=str(3**(r-1)*r),nilpotency_class=r-1,lower_central_log3=[r-i-1 for i in range(1,r)]))
 # Orbit of e0-e1 has size r, annihilates invariant diagonal subgroup.
 q=np.eye(r,dtype=int)[0]-np.eye(r,dtype=int)[1];orbit=[tuple(np.roll(q,j)%3) for j in range(r)]
 assert len(set(orbit))==r and all(sum(v)%3==0 for v in orbit)
 assert np.trace(P)==0
 # Basis-dependent orbit label clock and shift, Wilson trace invariant.
 Zr=np.diag(np.exp(2j*np.pi*np.arange(r)/r))
 assert np.max(abs(Zr@P-np.exp(2j*np.pi/r)*P@Zr))<1e-12
out['higher_holonomy']=dict(sectors=hol,direct_L3_r9=direct,mobile_quotients=groups,scope='equivariant prior RG plus reduced complexes; flat electric orbit monodromy under linked cyclic symmetry flux, no full nonflat braiding/energy barrier')
# 5. Explicit known-erasure recovery circuit and exact ideal mixed-noise recursion.
W=np.zeros((27,3),complex)
for a,t in it.product(range(3),repeat=2):W[np.ravel_multi_index((t,(t+a)%3,(t-a)%3),(3,)*3),a]=1/math.sqrt(3)
for lost in range(3):
 i,j=(lost+1)%3,(lost+2)%3
 # two SUM^-1, order c<-c-b then b<-b-c (new c)
 U=np.zeros((9,9))
 for b,c in it.product(range(3),repeat=2):
  aa=(c-b)%3;rr=(b-aa)%3;U[3*rr+aa,3*b+c]=1
 for a,r in it.product(range(3),repeat=2):
  v=np.take(W[:,a].reshape(3,3,3),r,axis=lost)
  if i>j:v=v.T
  target=np.eye(9)[3*r+a]/math.sqrt(3)
  assert np.max(abs(U@v.ravel()-target))<1e-12
 # Any surviving single-site X or Z acts nontrivially on decoded logical.
 for which,x,z in it.product(range(2),range(3),range(3)):
  if not(x or z):continue
  E=np.linalg.matrix_power(XM,x)@np.linalg.matrix_power(ZM,z)
  O=U@np.kron(E,np.eye(3))@U.T if which==0 else U@np.kron(np.eye(3),E)@U.T
  # gauge factor and logical Weyl factor, exactly one nonzero logical exponent pair.
  score=[]
  for xx,zz in it.product(range(3),repeat=2):
   D0=np.linalg.matrix_power(XM,xx)@np.linalg.matrix_power(ZM,zz)
   O2=O.reshape(3,3,3,3);red=np.einsum('ab,iajb->ij',D0.conj(),O2)/3
   score.append(np.linalg.norm(red))
  assert np.argmax(score)!=0 and abs(max(score)-math.sqrt(3))<1e-12
# For no erasure, independent uniform nonidentity Pauli at conditional rate p.
p=s.symbols('p');e=s.symbols('e');A0=s.Integer(0);H=s.Integer(0);counts=Counter()
for a,b,c in it.product(list(it.product(range(3),repeat=2)),repeat=3):
 v=np.array([a,b,c]);wt=sum(bool(x or z) for x,z in v)
 if (v.sum(0)%3).any():continue
 prob=(p/8)**wt*(1-p)**(3-wt);A0+=prob
 if (v[1]-v[0])@np.array([1,0])%3==0 and (v[1]-v[2])@np.array([0,1])%3==0:H+=prob;counts[wt,'harmless']+=1
 else:counts[wt,'bad']+=1
A0=s.expand(A0);H=s.expand(H);B0=s.expand(A0-H)
assert s.expand(A0-(1+8*(1-9*p/8)**3)/9)==0 and s.expand(H-((1-p)**3+8*(p/8)**3))==0
# With one erased share the two survivors carry a logical Pauli composition.
single_loss=2*p-s.Rational(9,8)*p*p
E=s.expand(3*e**2-2*e**3+(1-e)**3*(1-A0))
U=s.expand((1-e)**3*B0+3*e*(1-e)**2*single_loss)
ef=s.lambdify((e,p),E,'numpy');uf=s.lambdify((e,p),U,'numpy')
def iterate(e,p,n=40):
 for _ in range(n):
  u=uf(e,p);e=ef(e,p)
  if e>=1-1e-12:return 1.,0.
  e=max(0.,float(e));p=max(0.,float(u/(1-e)))
  if e+4*(1-e)*p<1e-13:return e,p
 return e,p
from scipy.optimize import bisect
lo,hi=0.,.4
for _ in range(50):
 m=(lo+hi)/2;ee,pp=iterate(0,m,60)
 if ee<.1:lo=m
 else:hi=m
# Numerical separatrix along e=0, not certified threshold for noisy gadgets.
assert .05<lo<.4
# Rigorous elementary contraction D'=e'+4u' <= .75D+3D^2 (u=(1-e)p).
for ee,pp in rng.uniform(0,.2,size=(1000,2)):
 u=(1-ee)*pp;D=ee+4*u
 assert ef(ee,pp)+4*uf(ee,pp)<=.75*D+3*D*D+1e-12
out['erasure']=dict(decode_SUM_gates=2,reencode_SUM_gates=3,fresh_ancillas=2,acceptance=str(A0),harmless=str(H),accepted_error=str(B0),single_erasure_logical_error=str(single_loss),weight_counts={str(k):v for k,v in counts.items()},pure_erasure_threshold=.5,pure_unlocated_initial_separatrix_numeric=lo,contraction='D_next <= 3D/4+3D^2',scope='ideal decoder, independent known erasures and conditional uniform Pauli, no noisy recursive recovery threshold')

# 6. Incoming-data extended fault rectangle and actual noisy terminal-check acceptance.
import runpy, contextlib, io
from fractions import Fraction
oldargv=sys.argv;prior=Path(__file__).with_name('toe_20261214_native_frame_temporal_h27_constraints.py')
try:
 sys.argv=[str(prior)]
 with contextlib.redirect_stdout(io.StringIO()):pr=runpy.run_path(str(prior))
finally:sys.argv=oldargv
loc=pr['locations'];evaluate=pr['evaluate'];quad=pr['quad'];c0=pr['c0']
def input_sig(i,x,z):
 v=np.zeros(27,int);v[i]=-x;v[3+i]=x;v[6+i]=z
 return v%3
def res_sig(i,x,z):
 v=np.zeros(27,int);v[i]=x;v[6+i]=z
 return v
ins=[np.array([input_sig(i,x,z) for x,z in it.product(range(3),repeat=2) if x or z]) for i in range(3)]
mem=[np.array([res_sig(i,x,z) for x,z in it.product(range(3),repeat=2) if x or z]) for i in range(3)]
def pairsum(A,B):
 v=(A[:,None,:]+B[None,:,:]).reshape(-1,27)%3
 n=0
 for m in range(3):
  ok,bad=evaluate(v,m);n+=int((ok*bad).sum())
 return Fraction(n,9*len(v))
ii=sum(pairsum(A,B) for i,A in enumerate(ins) for B in ins[:i])
io0=sum(pairsum(A,B) for A in ins for B in loc)
im=sum(pairsum(A,B) for A in ins for B in mem)
ic=sum(Fraction(w,80)*pairsum(A,res_sig(*q)[None,:]) for A in ins for q,w in c0.items())
for A in ins:
 for m in range(3):
  ok,bad=evaluate(A,m);assert not ok.any()
# Real noisy check accepts some residuals. Do not silently treat those as clean logical states.
def key(x,z):
 return tuple(np.r_[x.sum()%3,z.sum()%3,(x[1]-x[0])%3,(z[1]-z[2])%3])
allowed={key(np.zeros(3,int),np.zeros(3,int))}
for i,a0,b0 in it.product(range(3),range(3),range(3)):
 x,z=np.zeros(3,int),np.zeros(3,int);x[i]=a0;z[i]=b0;allowed.add(key(x,z))
def actual(v,m):
 delta=v[:,:3];dm=(delta[:,1]-delta[:,0])%3
 ok=delta.sum(1)%3==0;x=v[:,3:6];z=(v[:,6:9]+quad[(m+dm)%3,None]*x)%3
 ix=(x+v[:,21:24])%3;iz=(z+v[:,24:27])%3
 f=v[:,15:21].copy();f[:,2]=(f[:,2]-iz.sum(1))%3;f[:,5]=(f[:,5]+ix.sum(1))%3;ok&=~f.any(1)
 x=(x+v[:,9:12])%3;z=(z+v[:,12:15])%3
 return ok,dm,x,z
accepted_local=Fraction(0);accepted_clean=Fraction(0);rejected=Fraction(0)
for A in loc+ins+mem:
 for m in range(3):
  ok,dm,x,z=actual(A,m)
  for j in range(len(A)):
   if ok[j]:
    k=key(x[j],z[j]);assert dm[j]==0 and k in allowed
    if any(k):accepted_local+=Fraction(1,3*len(A))
    else:accepted_clean+=Fraction(1,3*len(A))
   else:rejected+=Fraction(1,3*len(A))
assert accepted_local+accepted_clean+rejected==53
# Input/circuit malignant pairs at actual boundary: accepted residual outside single-site
# equivalence class, or wrong Clifford, not an exact logical channel on the code.
def actual_bad(A,B):
 v=(A[:,None,:]+B[None,:,:]).reshape(-1,27)%3;n=0
 for m in range(3):
  ok,dm,x,z=actual(v,m)
  n+=sum(dm[j]!=0 or key(x[j],z[j]) not in allowed for j in np.flatnonzero(ok))
 return Fraction(int(n),3*len(v))
bad_io=sum(actual_bad(A,B) for A in ins for B in loc)
bad_ii=sum(actual_bad(A,B) for i,A in enumerate(ins) for B in ins[:i])
# Independent state-vector check of ideal noisy-input/magic injection with all local Pauli pairs.
# Construct Kraus map for each physical Bell word, then ideal output code projection.
# Pauli errors BEFORE SUM, correction actual observed logical m; no cat faults.
zeta=np.exp(2j*np.pi/9);Tlog=np.diag([1,zeta,zeta**-1]);M0=W@(np.diag(Tlog)/math.sqrt(3))
digits=np.array(list(it.product(range(3),repeat=3)));flat=lambda d:9*d[:,0]+3*d[:,1]+d[:,2]
ell=lambda a:(a+1)%3-1
def pauli_local_vec(i,x,z,A):
 shifted=digits.copy();shifted[:,i]=(shifted[:,i]+x)%3
 out=np.zeros_like(A,dtype=complex);phase=omega**(z*digits[:,i])
 out[flat(shifted)]=phase.reshape((-1,)+(1,)*(A.ndim-1))*A
 return out
allp=[(i,x,z) for i,x,z in it.product(range(3),repeat=3) if x or z]
count=0
for a0,b0 in it.product(allp,repeat=2):
 D=pauli_local_vec(*a0,W);M=pauli_local_vec(*b0,M0)
 v=(input_sig(*a0)+res_sig(*b0))%3
 f=0.
 for raw in digits:
  if raw.sum()%3:continue
  m=(raw[1]-raw[0])%3
  coeff=np.array([zeta**((ell(a)-ell((a+m)%3))%9) for a in range(3)])
  # physical Clifford correction on each site: quadratic coefficient 2*q_m,
  # choose linear coefficients to realize logical linear term via Zlogical.
  ex=[(ell(a)-ell((a+m)%3))%9 for a in range(3)]
  qm,bm=next((q,b) for q,b in it.product(range(3),repeat=2) if all((ex[a]-ex[0]-3*(q*a*a+b*a))%9==0 for a in range(3)))
  assert qm==quad[m]
  phases=omega**((2*qm*(digits*digits).sum(1)+bm*(digits[:,1]-digits[:,0]))%3)
  # logical product yields same correction up to global phase
  assert np.max(abs(W.conj().T@(phases[:,None]*W)-np.diag(coeff/coeff[0])))<1e-12
  amp=M[flat((digits+raw)%3)]
  K=W.conj().T@(phases[:,None]*amp[:,None]*D)
  R=Tlog.conj().T@K
  f+=np.trace(R.conj().T@R).real/3-abs(np.trace(R))**2/9
 expected=0.
 for mm in range(3):
  ok,bad=evaluate(v[None,:],mm);expected+=float(ok[0])*int(bad[0])/9
 assert abs(f-expected)<1e-12
 count+=1
out['input_rectangle']=dict(input_input=str(ii),input_online=str(io0),input_converter=str(ic),input_storage=str(im),input_gate_mixed=str(io0+ic),actual_boundary_single_fault_rejection=str(rejected),actual_boundary_single_fault_clean=str(accepted_clean),actual_boundary_single_fault_local=str(accepted_local),actual_boundary_input_online_nonlocal_or_wrong_clifford=str(bad_io),actual_boundary_input_input_nonlocal_or_wrong_clifford=str(bad_ii),independent_statevector_pairs=count,scope='specified incoming independent physical Pauli locations; actual noisy checks leave local residual; ideal final diagnostic required for exact infidelity coefficients; no full concatenated exRec')

def enc(x):return x.item() if isinstance(x,np.generic) else str(x)
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=enc)+'\n')
for k,v in out.items():
 if k=='higher_holonomy':print(k,[(a['layers'],a['sectors']) for a in v['sectors']],v['direct_L3_r9'])
 elif k=='clock':print(k,v['approximants'][-5:],v['irrational_phase_mean_negativity'],v['maximum_grid'])
 else:print(k,v)
