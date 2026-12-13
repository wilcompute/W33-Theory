"""Pascal temporal interference, exact Cartier QCA, memory comb and fractal group controls."""
import itertools as it, math, json, sys
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
import sympy as s
from sympy.combinatorics import Permutation,PermutationGroup
from scipy.linalg import eigvalsh
err=lambda a:float(np.max(np.abs(a)))
# 1. Three ordinary binomial limits and mixed-radix q-Lucas exact support.
const=[]
for n in [10,100,1000]:
 f=[1,1]
 for j in range(n):f.append(f[-1]+f[-2])
 c=math.comb(2*n,n)
 const.append(dict(n=n,e=(1+1/n)**n,pi=float(16**n/(n*c*c)),phi=f[n+1]/f[n]))
def mul3(a,b):
 # Z[omega], omega^2=-1-omega
 x,y=a;u,v=b;return (x*u-y*v,x*v+y*u-y*v)
def add3(a,b):return (a[0]+b[0],a[1]+b[1])
phase=[(1,0),(0,1),(-1,-1)]
rows=[[(1,0)]]
for n in range(1,121):
 old=rows[-1];rows.append([add3(old[k-1] if k else (0,0),mul3(phase[k%3],old[k]) if k<n else (0,0)) for k in range(n+1)])
for n,row in enumerate(rows):
 for k,c in enumerate(row):
  a,r=divmod(n,3);b,t=divmod(k,3);z=rows[r][t] if t<=r else (0,0);v=math.comb(a,b) if b<=a else 0
  assert c==(z[0]*v,z[1]*v)
qcount=[]
for p,q,d in [(3,2,2),(7,2,3),(5,2,4),(5,1,1)]:
 assert pow(q,d,p)==1 and all(pow(q,j,p)!=1 for j in range(1,d))
 old=[1];count=1;checks=[]
 for n in range(1,d*p**3):
  old=[((old[k-1] if k else 0)+(pow(q,k,p)*old[k] if k<n else 0))%p for k in range(n+1)]
  count+=sum(bool(v) for v in old)
  if n+1 in [d*p**j for j in range(4)]:
   j=next(j for j in range(4) if n+1==d*p**j);assert count==d*(d+1)//2*(p*(p+1)//2)**j;checks.append([n+1,count])
 qcount.append(dict(p=p,q=q,order=d,counts=checks))
for m in [1,2,10,40]:
 assert sum(c!=(0,0) for row in rows[:3*m] for c in row)==3*m*(m+1)
# 2. W33 ordered q-commuting frame and LCU on temporal process space.
om=np.exp(2j*np.pi/3);I=np.eye(3);X=np.roll(I,1,axis=0);Z=np.diag(om**np.arange(3))
W=lambda a,b:np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
sp=lambda a,b:sum(a[i]*b[i+1]-a[i+1]*b[i] for i in (0,2))%3
vs=[(0,0,0,1),(0,0,2,0),(0,1,2,2),(2,0,2,2),(2,2,2,2)]
P=[np.kron(W(*v[:2]),W(*v[2:])) for v in vs]
assert all(sp(a,b)==1 for a,b in it.combinations(vs,2))
assert round(np.linalg.det(np.array(vs[:4])))%3!=0
assert all(err(np.linalg.matrix_power(a,3)-np.eye(9))<1e-12 for a in P)
assert all(err(b@a-om*a@b)<1e-12 for a,b in it.combinations(P,2))
cubes=[]
for m in [2,3,4,5]:
 K=sum(P[:m])/m;res=err(np.linalg.matrix_power(K,3)-np.eye(9)/m**2);assert res<1e-12
 cubes.append(dict(branches=m,three_step_success=1/m**4,cubic_residual=res))
# Quantized phase bound and incoherent channel spectrum.
spec=Counter()
for v in it.product(range(3),repeat=4):
 c=Counter(sp(a,v) for a in vs[:4]);key=sum(x*x for x in c.values())-sum(c[i]*c[j] for i,j in it.combinations(range(3),2))
 spec[key]+=1
assert spec=={16:3,7:24,4:18,1:36}
# Four affinely independent tetrahedral branches, exact 3-step destructive interference.
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],dtype=int)
assert np.array_equal(tet.T@tet,4*np.eye(3,dtype=int)) and not tet.sum(0).any()
assert abs(round(np.linalg.det(tet[1:]-tet[0])))==16
amps=defaultdict(lambda:np.zeros((9,9),complex));cnt=Counter()
for word in it.product(range(4),repeat=3):
 pos=tuple(tet[list(word)].sum(0));M=np.eye(9,dtype=complex)
 for j in word:M=P[j]@M
 amps[pos]+=M/64;cnt[pos]+=1
surv={a for a,M in amps.items() if err(M)>1e-10}
assert len(amps)==20 and surv=={tuple(3*v) for v in tet}
assert all(err(amps[a]-np.eye(9)/64)<1e-12 for a in surv)
prob=float(sum(np.trace(M.conj().T@M).real/9 for M in amps.values()));assert abs(prob-1/1024)<1e-12
# Classical multinomial fractal for four choices at each step.
multi=[]
for j in range(7):
 n=3**j
 # Lucas no-carry via sum over digitwise compositions; direct small rows.
 val=15**j
 if j<=3:
  cnt0=0
  for t in range(n):
   for a in range(t+1):
    for b in range(t-a+1):
     for c in range(t-a-b+1):
      dd=t-a-b-c;cnt0+=int((math.comb(t,a)*math.comb(t-a,b)*math.comb(t-a-b,c))%3!=0)
  assert cnt0==val
 multi.append([j,n,val])
# 3. Reversible CQCA companion matrix, exact finite-size periods.
def matpow(A,n):
 R=np.eye(len(A),dtype=np.int64)
 while n:
  if n&1:R=R@A%3
  A=A@A%3;n//=2
 return R
periods=[]
for n in range(5):
 L=3**n;I0=np.eye(L,dtype=np.int64);O=np.zeros_like(I0);S=np.roll(I0,1,axis=0);F=(I0+S+S.T)%3
 M=np.block([[O,-I0],[I0,F]])%3;J=np.block([[O,I0],[-I0,O]])%3
 assert np.array_equal(M.T@J@M%3,J)
 R=matpow(M,L)
 assert np.array_equal((R@R)%3,(-np.eye(2*L,dtype=np.int64))%3)
 assert np.array_equal(matpow(M,4*L),np.eye(2*L,dtype=np.int64))
 if n:assert not np.array_equal(matpow(M,4*L//3),np.eye(2*L,dtype=np.int64))
 periods.append([L,4*L])
# 4. Cartier state machines for trace and off-diagonal Pauli support.
def mul(a,b):
 c=defaultdict(int)
 for (i,j),v in a.items():
  for (k,l),w in b.items():c[i+k,j+l]=(c[i+k,j+l]+v*w)%3
 return {k:v for k,v in c.items() if v}
key=lambda P:tuple(sorted(P.items()))
Q={(0,0):1,(1,0):2,(1,1):2,(1,2):2,(2,2):1};Q2=mul(Q,Q)
def auto(P):
 keys=[key(P)];ix={keys[0]:0};edges=[]
 for K in keys:
  row=[];A=mul(dict(K),Q2)
  for a,b in it.product(range(3),repeat=2):
   k=key({(i//3,j//3):v for (i,j),v in A.items() if i%3==a and j%3==b})
   if k not in ix:ix[k]=len(keys);keys.append(k)
   row.append(ix[k])
  edges.append(row)
 M=s.zeros(len(keys))
 for i,row in enumerate(edges):
  for j in row:M[i,j]+=1
 f=s.Matrix([int(dict(K).get((0,0),0)!=0) for K in keys])
 full=s.Matrix([sum(f[edges[i][b]] for b in range(3)) for i in range(len(keys))])
 v=s.eye(len(keys))[0,:];seq=[]
 for n in range(13):seq.append(int((v*full)[0]));v=v*M
 z=s.symbols('z');gen=s.factor((s.eye(len(keys))[0,:]*(s.eye(len(keys))-z*M).inv()*full)[0])
 return len(keys),seq,str(gen),M,full,edges
tr=auto({(0,0):2,(1,0):2,(1,1):2,(1,2):2})
off=auto({(1,1):1});z=s.symbols('z')
assert tr[0]==12 and off[0]==14
assert all(35*v==26*8**n+49*3**n-40 for n,v in enumerate(tr[1]))
assert s.cancel(s.sympify(tr[2])-(s.Rational(26,35)/(1-8*z)+s.Rational(7,5)/(1-3*z)-s.Rational(8,7)/(1-z)))==0
assert s.cancel(s.sympify(off[2])-2*z*(3*z+2)/((z+1)*(3*z-1)*(9*z-1)))==0
assert s.limit((1-9*z)*s.sympify(off[2]),z,s.Rational(1,9))==s.Rational(7,10)
# Direct recurrence rows, independent of Cartier.
def plus(*terms):
 out=defaultdict(int)
 for A,k,d in terms:
  for j,v in A.items():out[j+d]=(out[j+d]+k*v)%3
 return {j:v for j,v in out.items() if v}
def step(a,b):return plus((b,1,0),(b,1,1),(b,1,2),(a,-1,2))
def direct(a,b):
 total=len(a);counts=[total]
 for t in range(1,3**6):
  total+=len(b);a,b=b,step(a,b)
  if t+1 in [3**n for n in range(1,7)]:counts.append(total)
 return counts
assert direct({0:2},{0:1,1:1,2:1})==tr[1][:7]
assert direct({},{1:1})==off[1][:7]
# 5. Autonomous Pascal memory quantum comb with two persistent qutrits.
def transition(x,m):
 m=(m+np.r_[0,m[:-1]])%3;m[0]=(m[0]+x)%3
 return int((x+m[-1])%3),m
mem=[]
for r in [1,2,3,4,5,9,10]:
 # controllability and observability matrices are triangular, check all r.
 A=(np.eye(r,dtype=np.int64)+np.eye(r,k=-1,dtype=np.int64))%3;e=np.eye(r,dtype=np.int64)[:,0];g=np.eye(r,dtype=np.int64)[-1]
 C=np.column_stack([matpow(A,j)@e%3 for j in range(r)])
 O=np.vstack([g@matpow(A,j)%3 for j in range(r)])
 assert round(np.linalg.det(C))%3!=0 and round(np.linalg.det(O))%3!=0
 order=1
 while order<r:order*=3
 assert np.array_equal(matpow(A,order),np.eye(r,dtype=np.int64))
 if order>1:assert not np.array_equal(matpow(A,order//3),np.eye(r,dtype=np.int64))
 m=np.zeros(r,dtype=int)
 for t in range(3*order+1):
  y,m=transition(int(t==0),m);assert (y-int(t==0))%3==(math.comb(t,r-1)%3 if t>=r-1 else 0)
 mem.append(dict(memory_qutrits=r,minimum_exact_classical_memory_dimension=3**r,zero_input_period=order))
# Explicit quantum comb, input/output pairs, normalized Choi.
r=2;n=3;N=3**(2*n);psi=np.zeros((N,3**r))
for xs in it.product(range(3),repeat=n):
 m=np.zeros(r,dtype=int);legs=[]
 for x in xs:
  y,m=transition(x,m);legs.extend([y,x])
 psi[np.ravel_multi_index(tuple(legs),(3,)*(2*n)),np.ravel_multi_index(tuple(m),(3,)*r)]=3**(-n/2)
J=psi@psi.T
assert abs(np.trace(J)-1)<1e-12 and np.linalg.matrix_rank(psi)==9
sr=[]
for j in [1,2]:
 a=3**(2*j);b=N//a;R=J.reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b)
 sr.append(int(np.linalg.matrix_rank(R,tol=1e-10)))
assert sr==[9,9]
causal=[]
for t in [3,2,1]:
 J=J.reshape(3**(2*t-2),3,3,3**(2*t-2),3,3);K=np.trace(J,axis1=1,axis2=4);L=np.trace(K,axis1=1,axis2=3)
 causal.append(err(K-np.einsum('ab,ij->aibj',L,np.eye(3)/3)));J=L
assert max(causal)<1e-12
# 6. Gupta-Sidki ternary group: quantum coarse-graining and nonabelian history actions.
def a(w,k=1):return ((w[0]+k)%3,*w[1:]) if w else w
def b(w):
 if not w:return w
 return (w[0],*(a(w[1:],1) if w[0]==0 else a(w[1:],-1) if w[0]==1 else b(w[1:])))
gs=[]
for n in range(1,6):
 words=list(it.product(range(3),repeat=n));ix={x:i for i,x in enumerate(words)};perms=[[ix[g(x)] for x in words] for g in [a,b]]
 assert all(p[p[p[j]]]==j for p in perms for j in range(len(words)))
 if n>1:
  for p in perms:
   for j in range(3**(n-1)):
    k=p[3*j]//3;assert sorted(p[3*j:3*j+3])==list(range(3*k,3*k+3))
 G=np.zeros((len(words),len(words)))
 for p in perms:
  M=np.eye(len(words))[p,:];G+=M+M.T
 ev=eigvalsh(G);assert abs(ev[-1]-4)<1e-10
 # Direct group order through depth4, graph spectrum through5.
 order=int(PermutationGroup([Permutation(p) for p in perms]).order()) if n<=4 else None
 gs.append(dict(depth=n,states=len(words),group_order=order,gap=float(4-ev[-2])))
# Minimal diamond graph analogue: ordinary rank3, isotropic cone, no imposed W33.
blo=[]
for k in [0.1,.05,.025,.0125]:
 vals=[]
 for v in [np.array([1.,0,0]),np.array([1,1,1])/math.sqrt(3),np.array([1,1,0])/math.sqrt(2)]:
  g=np.exp(1j*tet@(k*v)).mean();lam=1-abs(g);vals.append([float(lam/k**2),float(math.acos(abs(g))/k)])
 assert max(abs(x[0]-.5) for x in vals)<.002
 blo.append([k,vals])
out=dict(constants=const,qLucas_counts=qcount,complex_root_support='3 N(N+1) on 3N rows',qcommuting_frame=vs,LCU_cubes=cubes,incoherent_eigenvalue_abs_squared_times16={str(k):v for k,v in spec.items()},tetrahedral_three_step_endpoints=[20,4],tetrahedral_success=prob,multinomial_support=multi,multinomial_support_dimension=math.log(15,3),CQCA_periods=periods,trace_automaton_states=tr[0],trace_counts=tr[1],trace_generating_function=tr[2],trace_digit_transitions=tr[5],trace_support_dimension=math.log(8,3),offdiag_automaton_states=off[0],offdiag_counts=off[1],offdiag_generating_function=off[2],offdiag_digit_transitions=off[5],memory=mem,comb_Choi_rank=9,comb_operator_Schmidt_ranks=sr,comb_causality_residuals=causal,Gupta_Sidki=gs,diamond_Bloch=blo)
# Multitime causal Pauli support and temporal entanglement witnesses.
Jcomb=psi@psi.T
neg=[]
for j in [1,2]:
 aa=3**(2*j);bb=Jcomb.shape[0]//aa
 PT=Jcomb.reshape(aa,bb,aa,bb).transpose(2,1,0,3).reshape(Jcomb.shape)
 ix=np.flatnonzero(np.any(PT!=0,axis=1));ev=eigvalsh(PT[np.ix_(ix,ix)])
 neg.append(float(-sum(v for v in ev if v<0)))
assert err(np.array(neg)-[1,0])<1e-12
causal_dims=[]
for n in [1,2,3]:
 ct=0
 for v in it.product(range(9),repeat=2*n):
  last=next((j for j in range(n-1,-1,-1) if v[2*j] or v[2*j+1]),None)
  ct+=int(last is not None and v[2*last]!=0)
 assert ct==72*sum(81**j for j in range(n))
 causal_dims.append(dict(slots=n,affine_dimension=ct,allowed_projective_Paulis=ct//2,symplectic_stabilizer_order=24**(2*n)))
# Autonomous generalized Thue-Morse clock from Pascal digits.
clocks=[]
for n in range(1,7):
 length=3**n;r=3**(n-1)+1;m=np.zeros(r,dtype=np.int64);m[0]=1;taps=[3**j for j in range(n)]
 seq=[]
 for t in range(length):
  seq.append(int(m[taps].sum()%3))
  m=(m+np.r_[0,m[:-1]])%3
 def digits(t):
  v=0
  while t:v+=t%3;t//=3
  return v%3
 assert seq==[digits(t) for t in range(length)]
 assert not np.array_equal(seq,np.roll(seq,length//3)) and m[0]==1 and not m[1:].any()
 z=np.exp(-2j*np.pi*np.arange(length)/length);A=np.ones(length,complex)
 for j in range(n):
  u=z**(3**j);A*=(1+om*u+om**2*u*u)
 direct=np.fft.fft(om**np.array(seq));assert err(A-direct)<1e-7
 clocks.append(dict(n=n,period=length,Pascal_memory_qutrits=r,optimal_orthogonal_clock_qutrits=n,fourier_factor_error=err(A-direct)))
out.update(comb_temporal_partial_transpose_negativity=neg,causal_Pauli_hierarchy=causal_dims,autonomous_Pascal_clocks=clocks)

# Exact Gupta-Sidki spectral map from principal angles of projections.
gs_decim=[];prev=None
for n in range(1,7):
 words=list(it.product(range(3),repeat=n));ix={x:i for i,x in enumerate(words)}
 A0=np.eye(len(words))[[ix[a(x)] for x in words],:];B0=np.eye(len(words))[[ix[b(x)] for x in words],:]
 G=A0+A0.T+B0+B0.T;ev=eigvalsh(G)
 PP=(np.eye(len(words))+A0+A0.T)/3;QQ=(np.eye(len(words))+B0+B0.T)/3
 assert abs(np.trace(PP@QQ)-(len(words)+6)/9)<1e-8
 if prev is not None:
  threshold=1+math.sqrt(6)
  actual=ev[ev>threshold+1e-8]
  old=prev[(prev>1+1e-8)&(prev<4-1e-8)]
  pred=np.sort(np.r_[4,1+np.sqrt((9+np.sqrt(9+8*(old-1)**2))/2)])
  assert len(actual)==len(pred) and err(actual-pred)<1e-8
  gs_decim.append(dict(depth=n,upper_count=len(actual),full_size=len(ev),upper_map_error=err(actual-pred)))
 prev=ev
 if n==2:rr=-3
 elif n>=3:
  rr=math.sqrt(45+4*rr);gap=3-math.sqrt((9+rr)/2);assert abs((4-ev[-2])-gap)<1e-8
# Full q-commuting rank bound and minimal diamond metric response.
for m in range(2,12):
 G=s.Matrix(m,m,lambda i,j:0 if i==j else 1 if i<j else -1)
 if m%2==0:assert G.det()==1
 else:assert G[:-1,:-1].det()==1 and G.det()==0
T=s.Matrix([list(map(int,np.outer(v,v)[np.triu_indices(3)])) for v in tet])
assert (T[1:,:]-s.ones(3,1)*T[0,:]).rank()==3
out.update(Gupta_Sidki_upper_decimation=gs_decim,Gupta_Sidki_spectral_dimension=2*math.log(3)/math.log(4.5),diamond_metric_response_rank=3,qcommuting_max_W33=5,qcommuting_independent_max_W33=4)

# Static coherent branch imbalance preserves exact q-Pascal cubic echo.
rng=np.random.default_rng(20261213);echo_err=0.
for m in [2,3,4,5]:
 for _ in range(32):
  c=rng.random(m)+1j*rng.random(m);c/=sum(abs(c))
  K=sum(x*A for x,A in zip(c,P[:m]));echo_err=max(echo_err,err(np.linalg.matrix_power(K,3)-sum(c**3)*np.eye(9)))
assert echo_err<1e-12
# For nonzero A coefficients, ordered ratios r1,r2,r3 satisfy two mixed cancellations.
r1,r2,r3,w=s.symbols('r1 r2 r3 w')
C1=r1+w*r2+w*w*r3;C2=r1*r2+w*r1*r3+w*w*r2*r3
assert s.rem(s.expand(C2.subs(r1,-w*r2-w*w*r3)+(r2-r3)*(w*r2-r3)),w*w+w+1,w)==0
for ratios in [[.71]*3,[om**2*.71,.71,om*.71]]:
 U0=np.eye(9,dtype=complex)
 for r0 in ratios:U0=(P[0]+r0*P[1])@U0
 assert err(U0-(1+.71**3)*np.eye(9))<1e-12
# On actual single-qutrit data, two outcomes of the same controlled X/Z instrument.
Kplus=(X+Z)/2;Kminus=(X-Z)/2
assert err(Kplus.conj().T@Kplus+Kminus.conj().T@Kminus-np.eye(3))<1e-12
assert err(np.linalg.matrix_power(Kplus,3)-np.eye(3)/4)<1e-12
assert err(np.linalg.matrix_power(Kminus,3))<1e-12
assert np.linalg.matrix_rank(Kminus,tol=1e-10)==2
# Coherent pre/post supermap realizes left/right qutrit operations on one unitary slot.
G0=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));U0=np.linalg.qr(G0)[0]
for _ in range(3):
 U0=sum(W(*v[:2])@U0@W(*v[2:]).T for v in vs[:4])/4
assert err(U0.ravel()-np.linalg.qr(G0)[0].ravel()/16)<1e-12
out.update(static_branch_echo_max_error=echo_err,static_branch_success_lower_bound='m^-4 for nonnegative weights summing to1',two_branch_exact_ratio_families=['(r,r,r)','(omega^2*r,r,omega*r)'],single_qutrit_failed_Kraus_rank=2,temporal_supermap_cubic_identity=True)

# Pascal final-boundary repeated-root CSS: exact distances and concatenated erasure access.
def pweight(t):
 w0=1
 while t:w0*=1+t%3;t//=3
 return w0
codes=[]
for m in range(1,6):
 N=3**m;mid=(N-1)//2
 B=np.zeros((N,N),dtype=np.int64);B[0,0]=1
 for i in range(1,N):B[i]=(np.r_[0,B[i-1,:-1]]-B[i-1])%3
 assert np.array_equal(np.count_nonzero(B,axis=1),[pweight(t) for t in range(N)])
 H=B[mid+1:]
 assert not (H@H.T%3).any() and not (H@B[mid]%3).any() and B[mid]@B[mid]%3!=0
 assert pweight(mid)==2**m
 if m==2:
  words=np.array(list(it.product(range(3),repeat=N)),dtype=np.int64)
  polys=words@B%3;wt=np.count_nonzero(polys,axis=1)
  for t in range(N):
   mask=(words[:,t]!=0)&np.all(words[:,:t]==0,axis=1)
   assert int(wt[mask].min())==pweight(t)
 # Pascal boundary derivative checks, rank r via triangular initial coefficients.
 Hasse=np.array([[math.comb(t,k)%3 if t>=k else 0 for t in range(N)] for k in range(mid+1)],dtype=np.int64)
 assert not (Hasse@H.T%3).any() and Hasse[-1]@B[mid]%3==1
 codes.append(dict(depth=m,length=N,logical=1,distance=2**m,relative_distance=(2/3)**m))
# Exact flagged stochastic Pauli RG, enumerate all 9^3 unflagged errors and erasure patterns.
cnt0=Counter();cnt1=Counter()
pvec=list(it.product(range(3),repeat=2))
for triple in it.product(pvec,repeat=3):
 w0=sum(v!=(0,0) for v in triple);zero=all(sum(v[j] for v in triple)%3==0 for j in range(2))
 kind='identity' if len(set(triple))==1 else 'logical' if zero else 'flag'
 cnt0[kind,w0]+=1
for x,y in it.product(pvec,repeat=2):cnt1[x==y,int(x!=(0,0))+int(y!=(0,0))]+=1
assert [cnt0['logical',j] for j in range(4)]==[0,0,24,48]
assert [cnt0['flag',j] for j in range(4)]==[0,24,168,456]
assert [cnt1[False,j] for j in range(3)]==[0,16,56]
def noise(e,u):
 c=1-e-u
 return (3*e*e-2*e**3+3*c*c*u+21*c*u*u/8+57*u**3/64,3*c*u*u/8+3*u**3/32+6*e*c*u+21*e*u*u/8)
# Directed rational interval arithmetic, denominator 10^30; rigorous on entire input intervals.
D=10**30;den=64*D*D
def bound_step(el,eh,ul,uh):
 cl=max(0,D-eh-uh);ch=D-el-ul
 def F(e,u,c):
  return 64*(3*e*e*D-2*e**3)+192*c*c*u+168*c*u*u+57*u**3,24*c*u*u+6*u**3+384*e*c*u+168*e*u*u
 a0,b0=F(el,ul,cl);c0,d0=F(eh,uh,ch)
 return max(0,a0//den),min(D,(c0+den-1)//den),max(0,b0//den),min(D,(d0+den-1)//den)
def certify(lo,hi,steps=45):
 el=eh=0;ul=lo;uh=hi
 for j in range(steps):
  if 12*(eh+4*uh)<D:return j
  if 2*el>D:return -j-1
  if eh+uh>=D and el==ul==0:return None
  el,eh,ul,uh=bound_step(el,eh,ul,uh)
 return None
stack=[(0,174000*D//1000000)];leaves=0;deep=0
while stack:
 lo,hi=stack.pop();j=certify(lo,hi)
 if j is not None and j>=0:leaves+=1;deep=max(deep,j);continue
 assert hi-lo>10**12
 mid=(lo+hi)//2;stack.extend([(lo,mid),(mid,hi)])
assert leaves==156 and deep==32
point=[]
for p0 in [174600,174690,174700]:
 j=certify(p0*D//1000000,p0*D//1000000,100);point.append([p0/1000000,j])
assert point[0][1]>=0 and point[1][1]>=0 and point[2][1]<0
def good(p0):
 e,u=0.,p0
 for j in range(120):
  e,u=noise(e,u)
  if e+4*u<1/12:return True
  if e>.5:return False
 return False
lo,hi=.17469,.1747
for _ in range(42):
 p0=(lo+hi)/2
 if good(p0):lo=p0
 else:hi=p0
out.update(temporal_CSS_codes=codes,ternary_concatenated_erasure_threshold=.5,flagged_Pauli_RG_certified_all_p_le=.174,flagged_Pauli_RG_interval_leaves=leaves,flagged_Pauli_RG_max_cert_steps=deep,flagged_Pauli_RG_certified_points=point,flagged_Pauli_RG_numerical_transition=(lo+hi)/2)

print(json.dumps({k:v for k,v in out.items() if 'transitions' not in k},indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
