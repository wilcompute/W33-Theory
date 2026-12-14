"""Hamiltonian W33 curvature, mixed-radix quantum Pascal, matrix relational bracket, protected clocks and distance-four recovery."""
import itertools as it, math, json, sys
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(20261214);out={}
# 1. Spatial projection of weighted W33 directions and commuting-edge loops.
V=np.array([v for v in it.product([0,1,-1],repeat=4) if any(v) and next(x for x in v if x)==1])
a=28-24*math.sqrt(2)+6*math.sqrt(35-24*math.sqrt(2));b=6*math.sqrt(2)-8
w=np.array([a,b,1,1])[np.sum(V*V,axis=1)-1];mu=a+6*b+20
sp=lambda a,b:a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]
edges=np.array([(i,j) for i,j in it.combinations(range(40),2) if sp(V[i],V[j])%3==0])
ii,jj=edges.T;we=w[ii]*w[jj]
area=np.array([[V[i,k]*V[j,l]-V[i,l]*V[j,k] for k,l in it.combinations(range(4),2)] for i,j in edges])
assert len(edges)==240 and np.max(abs(area.T@(we[:,None]*area)-180*np.eye(6)))<1e-10
assert np.max(abs(V.T@(w[:,None]*V)-mu*np.eye(4)))<1e-10
def path(v,k):
 r=np.zeros(3,int);p=np.zeros(3,complex)
 for i,n in enumerate(v):
  if n<0:r[i]-=1
  if n:p[i]+=n*np.exp(1j*r@k)
  if n>0:r[i]+=1
 return p
def gauge(k):
 P=np.array([path(v[1:],k) for v in V]);e=np.exp(1j*V[:,1:]@k);d=np.exp(1j*k)-1
 assert np.max(abs(P@d-(e-1)))<1e-12
 L=(1-e[jj,None])*P[ii]+(e[ii,None]-1)*P[jj]
 assert np.max(abs(L@d))<1e-12
 # Include spatially inverted loops with half weight each; in link-centered coordinates
 # their amplitudes are negative conjugates. This cancels odd-order polarization splitting.
 L=L*np.exp(.5j*k)
 K=(L.conj().T@(we[:,None]*L)).real/180
 assert np.max(abs(K@(2*np.sin(k/2))))<1e-11
 return K
def scalar(k):return 2*np.dot(w,1-np.cos(V[:,1:]@k))/mu
maxerr=0.;samples=[]
for k in rng.normal(size=(32,3))*1e-3:
 vals=np.linalg.eigvalsh(gauge(k));s0=scalar(k);q=k@k
 assert abs(vals[0])<1e-12
 maxerr=max(maxerr,max(abs(vals[1:]/q-1)),abs(s0/q-1))
 assert max(abs(vals[1:]/q-1))<2e-5 and abs(s0/q-1)<2e-5
# Exact lattice gauge null, two transverse modes on sampled torus; analytic no-doubler argument in report.
for k in it.product(np.arange(8)*np.pi/4,repeat=3):
 if not any(k):continue
 vals=np.linalg.eigvalsh(gauge(np.array(k)))
 assert abs(vals[0])<1e-12 and vals[1]>1e-8
for k in [[np.pi,0,0],[np.pi,np.pi,0],[np.pi,np.pi,np.pi],[1,2,3]]:
 vals=np.linalg.eigvalsh(gauge(np.array(k)));samples.append([k,scalar(k),vals.tolist()])
# Finite quantum link example: same magnetic commutator on actual six-edge projected loop.
# loop is projection of (1,0,1,0),(0,1,0,-1), symplectic pairing zero.
assert sp([1,0,1,0],[0,1,0,-1])==0
# Gauge-neutral cycle subspace in truncated rotor E=-S..S; Wilson shift acts on shared cycle flux.
for S0 in [1,2,3]:
 n=2*S0+1;E=np.arange(-S0,S0+1);U=np.roll(np.eye(n),1,axis=0);U[0,-1]=0
 assert np.array_equal(np.diag(E)@U-U@np.diag(E),U)
 H=6*np.diag(E*E)/360+b*b*(np.eye(n)-(U+U.T)/2)
 ev=np.linalg.eigvalsh(H);assert min(ev)>-1e-12
 T=expm(-.2*H);R=expm(-.2j*H)
 assert min(np.linalg.eigvalsh(T))>0 and np.max(abs(R.conj().T@R-np.eye(n)))<1e-12
out['spacetime']=dict(mu=mu,edge_count=len(edges),curvature=180,low_momentum_max_relative_error=maxerr,momenta_checked=511,samples=samples,scalar_frequency_bound=math.sqrt(4*w.sum()/mu),transfer='exp(-tau H)',scope='new Hamiltonian construction; classical weak-field common cone, U(1) gauge invariance exact, no claim finite truncation photon phase or interacting renormalized Lorentz invariance')
# 2. Mixed root-of-unity/characteristic-p quantum Pascal. Exact prime fields + GF(4),GF(9).
def field(p,f):
 if f==1:return p,lambda a,b:(a+b)%p,lambda a,b:a*b%p
 # GF(p^2), t^2+t+1 for p=2, t^2+1 for p=3.
 def add(a,b):return (a%p+b%p)%p+p*((a//p+b//p)%p)
 def mul(a,b):
  a0,a1=a%p,a//p;b0,b1=b%p,b//p
  c=a1*b1
  return (a0*b0-c)%p+p*((a0*b1+a1*b0-(c if p==2 else 0))%p)
 return p*p,add,mul
def order(q,mul):
 a=1
 for n in range(1,100):
  a=mul(a,q)
  if a==1:return n
 raise AssertionError
def digitsprod(n,p):
 a=1
 while n:a*=n%p+1;n//=p
 return a
qp=[]
for p,f,d0 in [(2,2,3),(3,1,2),(3,2,4),(3,2,8),(5,1,4),(7,1,3),(11,1,5)]:
 size,add,mul=field(p,f);q=next(i for i in range(1,size) if order(i,mul)==d0)
 qpow=[1]
 for i in range(1,d0):qpow.append(mul(qpow[-1],q))
 # Gaussian recurrence [n+1,k]q=[n,k]q+q^(n+1-k)[n,k-1]q
 row=[1];base=[row];depth=3 if p<=5 else 2;limit=d0*p**depth;support=0
 for n in range(limit):
  a0,b0=divmod(n,d0);cnt=sum(x!=0 for x in row);assert cnt==(b0+1)*digitsprod(a0,p)
  if n<d0 and n:base.append(row)
  for k,c in enumerate(row):
   j,l=divmod(k,d0)
   expected=mul(math.comb(a0,j)%p,base[b0][l]) if l<=b0 else 0
   assert c==expected
  support+=cnt
  row=[add(row[k] if k<=n else 0,mul(qpow[(n+1-k)%d0],row[k-1]) if k else 0) for k in range(n+2)]
 assert support==d0*(d0+1)//2*(p*(p+1)//2)**depth
 # Mixed radix identity at exact special row n=d p^3
 assert [i for i,c in enumerate(row) if c]==[0,limit]
 qp.append(dict(p=p,extension_degree=f,root_order=d0,root=q,rows=limit,support=support,dimension=math.log(p*(p+1)/2,p)))
# General odd-prime tangent sectors in truncated cyclic group algebra, p=2 counterexample.
hol=[]
for p,r in [(2,4),(3,9),(5,25),(7,7),(11,11)]:
 P=np.array([[math.comb(i,j)%p if j<=i else 0 for j in range(r)] for i in range(r)])
 val=lambda x:next((i for i,c in enumerate(x%p) if c),r)
 cnt=Counter()
 for a0,b0,c0 in it.product(range(r),repeat=3):
  F=P[a0]+P[b0]-2*P[0];G=P[2*a0%r]+P[c0]-2*P[0]
  m=min(val(F),val(G));g=min(m,val(P[a0]-P[0]))
  if p>2 and g<r:
   tangent=(a0//g+b0//g)%p==0 and (2*(a0//g)+c0//g)%p==0
   assert m==(2*g if tangent else g)
  cnt[m,g]+=1
 if p>2:
  for g in [p**i for i in range(round(math.log(r,p)))]:
   assert cnt[g,g]==(p**3-p)*(r//(p*g))**3 and cnt[2*g,g]==(p-1)*(r//(p*g))**3
 hol.append(dict(p=p,r=r,counts=[dict(m=m,g=g,count=n) for (m,g),n in sorted(cnt.items())]))
out['pascal']=dict(quantum_pascal=qp,holonomy=hol,scope='exact finite-field Gaussian binomial; root order and characteristic are independent; no physical QCA implementation claimed')
# 3. Exact matrix relational algebra with a controlled continuum vector-field sector.
# Symmetrized Fourier half-density generators L(k,i)=1/2(T_k P_i + P_i T_k).
# Use sparse monomial representation: operator maps p to wrap(p+k) with amplitude (p_i+wrap(p+k)_i)/2.
rel=[]
for n in [5,9,15,27,45]:
 p=np.array(list(it.product(range(-(n//2),n//2+1),repeat=3)));h=n//2
 wrap=lambda x:(x+h)%n-h
 k=np.array([1,0,0]);l=np.array([1,1,0]);i=0;j=0
 q=wrap(p+k);r=wrap(p+l);z=wrap(p+k+l)
 amp=lambda a,b,i:(a[:,i]+b[:,i])/2
 actual=amp(p,r,j)*amp(r,z,i)-amp(p,q,i)*amp(q,z,j)
 ideal=l[i]*amp(p,z,j)-k[j]*amp(p,z,i)
 # choose nonzero continuum bracket i=0,j=1 instead
 j=1;actual=amp(p,r,j)*amp(r,z,i)-amp(p,q,i)*amp(q,z,j)
 ideal=l[i]*amp(p,z,j)-k[j]*amp(p,z,i)
 interior=(np.max(abs(p+k),axis=1)<=h)&(np.max(abs(p+l),axis=1)<=h)&(np.max(abs(p+k+l),axis=1)<=h)
 assert np.max(abs(actual[interior]-ideal[interior]))<1e-12
 defects=np.count_nonzero(abs(actual-ideal)>1e-12)
 rel.append(dict(N=n,dimension=n**3,defect_rank=defects,interior_count=int(interior.sum()),fraction=defects/n**3))
# Weyl sine algebra on two phase-space pairs: exact W33 commutator support and continuum coefficients.
weyl=[]
for n in [3,9,27,81]:
 u=np.exp(2j*np.pi/n);X=np.roll(np.eye(n),1,axis=0);Z=np.diag(u**np.arange(n))
 def W1(a,b):return np.exp(1j*np.pi*a*b/n)*np.linalg.matrix_power(X,int(a))@np.linalg.matrix_power(Z,int(b))
 # factor product verification avoids constructing n^2 dense matrices.
 err=0.
 for _ in range(30):
  a0,b0,c0,d0=rng.integers(-2,3,4)
  M=W1(a0,b0)@W1(c0,d0);phase=np.exp(1j*np.pi*(b0*c0-a0*d0)/n)
  assert np.max(abs(M-phase*W1(a0+c0,b0+d0)))<1e-10
  t=int(b0*c0-a0*d0);err=max(err,abs(n/np.pi*np.sin(np.pi*t/n)-t))
 weyl.append(dict(n=n,one_pair_sample_max_error=err))
assert sum(sp(a,b)%3==0 for a,b in it.combinations(V,2))==240
# Exact nonlinear matrix gauge relation through U(N) reference frames.
def unitary(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q
U=unitary(9);R=unitary(9);psi=rng.normal(size=9)+1j*rng.normal(size=9)
assert np.max(abs((R@U).conj().T@(R@psi)-U.conj().T@psi))<1e-12
out['relational']=dict(fourier=rel,weyl=weyl,scope='matrix Lie algebra exact Jacobi and nonlinear reference-frame invariance; spectral vector fields exact away from wrap, nonlocal in site basis; not ADM Hamiltonian constraint or graviton')
# 4/5. Concatenated [[9,1,4]] code, exact distance and error-transparent clock.
Xc=np.zeros((4,9),int);Zc=Xc.copy()
for i in range(3):Xc[i,3*i:3*i+3]=Zc[i,3*i:3*i+3]=1
Xc[3]=np.tile([0,1,2],3);Zc[3]=np.tile([2,1,0],3)
lx=np.kron([0,1,2],[0,1,2]);lz=np.kron([2,1,0],[2,1,0])
assert not (Xc@Zc.T%3).any() and lx@lz%3==1
assert not (Xc@lz%3).any() and not (Zc@lx%3).any()
S=np.array(list(it.product(range(3),repeat=8)));sx=S[:,:4]@Xc%3;sz=S[:,4:]@Zc%3
dist={};hist={}
for x,z in it.product(range(3),repeat=2):
 wt=np.count_nonzero(((sx+x*lx)%3!=0)|((sz+z*lz)%3!=0),axis=1)
 hist[str((x,z))]={int(k):int(v) for k,v in Counter(wt).items()}
 if x or z:dist[str((x,z))]=int(wt.min())
assert min(dist.values())==4
# Key = syndrome (-Z error dot X checks, X error dot Z checks), logical labels.
def key(x,z):
 return np.r_[-Xc@z,Zc@x,lz@x,lx@z]%3
def pauli(i,x,z):
 a,b=np.zeros(9,int),np.zeros(9,int);a[i]=x;b[i]=z;return key(a,b)
local=np.array([np.zeros(10,int)]+[pauli(i,x,z) for i,x,z in it.product(range(9),range(3),range(3)) if x or z])
assert len(set(map(tuple,local[:,:8])))==73
pow3=3**np.arange(8);pow10=3**np.arange(10)
synd=lambda a:a[...,:8]@pow3
kcode=lambda a:a@pow10
allowed=set(kcode(local))
# Fourier coefficients of error transparent clock H_ET=sum_s E_s H_log P E_s^dag.
# P_s stabilizer character is determined by signed commutator; use actual X/Z exponents.
# coefficient for Z_log*S_g equals sum_s omega^(-comm(g,Z_log,E_s))/3^8.
omega=np.exp(2j*np.pi/3)
# syndrome vector stores (-Xc z, Zc x); conjugation E S E^dag phase = -syndrome
# for X stabilizer, E=X^x Z^z, E X^a E^dag=omega^(z.a), negative of syndrome; for Z idem negative.
# E Zlog E^dag=omega^(-lz.x).
exponents=(-local[:,:8]@S.T-local[:,8,None])%3
coeffs=np.array([(exponents==k).sum(axis=0) for k in range(3)]).T
nonzero=np.any(coeffs!=coeffs[:,0,None],axis=1)
weights=np.count_nonzero((sx!=0)|((sz+lz)%3!=0),axis=1)
clock_hist={int(k):int(v) for k,v in Counter(weights[nonzero]).items()}
# Fourier character sum evaluates exactly as indicator for corrected syndrome, times phase.
coef=(coeffs@np.array([1,omega,omega**2]))/3**8
for q in local:
 # S eigenvalue on error sector is omega^syndrome (check sign from E dagger S E).
 amp=coef@omega**(S@q[:8]%3)
 assert abs(amp-omega**(-q[8]))<1e-10
# Bare H timing failure: X fault on Z_L support, after ideal correction logical phase shift.
H=np.array([0.,1.,-1.]);timing=[]
for t in [.01,.1,.3,1.]:
 errs=[]
 for s0 in np.linspace(0,t,10001):
  r=np.exp(-1j*s0*(np.roll(H,-1)-H));errs.append(1-abs(r.mean())**2)
 exact=4/9*(1-np.sin(3*t)/(3*t))
 assert abs(np.trapezoid(errs,dx=t/10000)/t-exact)<1e-8
 timing.append(dict(interval=t,average_infidelity=exact))
out['clock']=dict(distance=4,logical_coset_distances=dist,correctable_sectors=73,error_transparent_positive_Z_coset_terms=int(nonzero.sum()),Pauli_weight_histogram=clock_hist,bare_clock_fault_time=timing,scope='error-transparent Hamiltonian on codespace and correctable one-error sectors, requires high-weight terms, no noisy Hamiltonian synthesis')
# 5. Exact lookup for one erasure plus one unknown Pauli, and noisy 2-round verified syndrome circuit.
def decoder(erased):
 D=np.full((3**8,10),-1,int)
 A=local if erased is None else np.array([(pauli(erased,x,z)+q)%3 for x,z in it.product(range(3),repeat=2) for q in local if True])
 for a in A:
  j=synd(a)
  if D[j,0]>=0:assert np.array_equal(D[j],a)
  else:D[j]=a
 return D
dec=[decoder(None)]+[decoder(i) for i in range(9)]
erasure_syndromes=[int(np.count_nonzero(D[:,0]>=0)) for D in dec[1:]]
assert len(set(erasure_syndromes))==1 and erasure_syndromes[0]<=585
# two rounds: cats with all root-versus-other flags. Physical corrections as Pauli frame, no correction gates.
N=9+2*sum(2*int(np.count_nonzero(row))-1 for row in np.r_[Xc,Zc])
preps=[];gates=[];meas=[];flags=[];syndrome=[];nxt=9
for rnd in range(2):
 for chk,row in enumerate(np.r_[Xc,Zc]):
  sites=np.flatnonzero(row);m=len(sites);cat=list(range(nxt,nxt+m));fl=list(range(nxt+m,nxt+2*m-1));nxt+=2*m-1
  preps+=cat+fl
  gates += [('SUM',cat[0],j,1) for j in cat[1:]]
  for j,f0 in zip(cat[1:],fl):gates += [('SUM',cat[0],f0,2),('SUM',j,f0,1)]
  gates += [('SUM' if chk<4 else 'CZ',j,int(i),int(row[i])) for i,j in zip(sites,cat)]
  meas += [(f0,0) for f0 in fl]+[(j,1) for j in cat]
  flags+=fl;syndrome.append(cat)
assert nxt==N
nf=len(flags);M=np.zeros((nf+16+18,2*N),int)
for i,f0 in enumerate(flags):M[i,f0]=1
for i,c in enumerate(syndrome):M[nf+i,np.array(c)+N]=1
for i in range(9):M[nf+16+i,i]=1;M[nf+25+i,i+N]=1
last=M.copy();back=[None]*(len(gates)+1);back[-1]=M.copy()
for j in reversed(range(len(gates))):
 typ,c,t,aa=gates[j];M=M.copy()
 if typ=='SUM':M[:,c]=(M[:,c]+aa*M[:,t])%3;M[:,N+t]=(M[:,N+t]-aa*M[:,N+c])%3
 else:M[:,c]=(M[:,c]+aa*M[:,N+t])%3;M[:,t]=(M[:,t]+aa*M[:,N+c])%3
 back[j]=M
def keys(v):
 x,z=v[...,:9],v[...,9:]
 return np.concatenate([-z@Xc.T,x@Zc.T,(x@lz)[...,None],(z@lx)[...,None]],axis=-1)%3
loc=[]
def rec(A,cols,choices):
 v=np.array([A[:,cols]@q%3 for q in choices if any(q)])
 loc.append(v)
for i in preps:rec(back[0],[i,i+N],it.product(range(3),repeat=2))
for j,(_,c,t,aa) in enumerate(gates):rec(back[j+1],[c,c+N,t,t+N],it.product(range(3),repeat=4))
for i,bas in meas:rec(last,[i+bas*N],[(1,),(2,)])
assert len(loc)==400
# Incoming Pauli translates both round syndromes and final key; flags unaffected.
inputsig=back[0][:,list(range(9))+list(range(N,N+9))]
assert not inputsig[:nf].any()
for i,x,z in it.product(range(9),range(3),range(3)):
 v=(inputsig[:,i]*x+inputsig[:,9+i]*z)%3
 k=pauli(i,x,z);assert np.array_equal(v[nf:nf+8],k[:8]) and np.array_equal(v[nf+8:nf+16],k[:8])
# Aggregate exact fault weights, count all accepted local residuals (actual noisy boundary).
sig=np.concatenate(loc);opts=len(sig)
# Direct output key; clean input/no erasure, one incoming error, one erased arbitrary Pauli.
def check(v,D):
 s0=v[:,nf:nf+8];s1=v[:,nf+8:nf+16]
 idx=synd(s0);ok=(~v[:,:nf].any(1))&np.all(s0==s1,axis=1)&(D[idx,0]>=0)
 k=keys(v[:,nf+16:]);res=(k-D[idx])%3;rid=kcode(res)
 bad=ok&~np.isin(rid,list(allowed));local0=ok&(rid!=0)&~bad
 return int(ok.sum()),int(local0.sum()),int(bad.sum())
# For one erasure plus one unknown input error, noiseless decoder exactly recovers all.
for er in range(9):
 for x,z in it.product(range(3),repeat=2):
  for q in local:
   k=(pauli(er,x,z)+q)%3
   assert np.array_equal(dec[er+1][synd(k)],k)
clean=check(sig,dec[0]);assert clean[2]==0
incoming=np.zeros(3,dtype=np.int64)
for i,x,z in it.product(range(9),range(3),range(3)):
 if not(x or z):continue
 v=(inputsig[:,i]*x+inputsig[:,9+i]*z)%3
 incoming+=check((sig+v)%3,dec[0])
assert incoming[2]==0
erasure=np.zeros(3,dtype=np.int64)
for er,x,z in it.product(range(9),range(3),range(3)):
 v=(inputsig[:,er]*x+inputsig[:,9+er]*z)%3
 erasure+=check((sig+v)%3,dec[er+1])
assert erasure[2]==0
# One erasure + one incoming unknown + one circuit fault is beyond distance guarantee.
counterexample=None
for er in range(9):
 for i in range(9):
  if i==er:continue
  v=(inputsig[:,i]+inputsig[:,er])%3
  trial=check((sig+v)%3,dec[er+1])
  if trial[2]:counterexample=dict(erased_site=er,incoming_X_site=i,bad=trial[2]);break
 if counterexample:break
out['recovery']=dict(code='[[9,1,4]]_3',distance=4,logical_weight_histograms=hist,one_error_syndromes=73,known_erasure_plus_one_unknown_syndromes=erasure_syndromes[0],checks_per_round=8,locations=len(loc),fault_options=opts,clean_input=list(clean),one_input_error_and_fault=incoming.tolist(),one_erasure_and_fault=erasure.tolist(),one_erasure_one_unknown_noiseless_verified=9*9*73,beyond_guarantee_counterexample=counterexample,scope='two noisy rounds, ideal Pauli frame, accepted residual equivalent to <=1 site, unweighted fault-option counts; no full recursive threshold')

# 6. A genuine local reversible qutrit Clifford QCA and exact past/present/future operator identity.
# A shifts x, B shifts y with (-1)^x, so BA=-AB on even x torus.
# M=[[A+B,I],[I,0]], M^-1=[[0,I],[I,-A-B]], M-M^-1=diag(F,F).
records=[]
for s in range(5):
 t=2*3**s;L=2*t+2;sign=(1-2*(np.arange(L)%2))[:,None]
 def A(u):return np.roll(u,1,axis=0)
 def B(u):return sign*np.roll(u,1,axis=1)%3
 def F(u):return (A(u)+B(u))%3
 def forward(v):return np.stack([(F(v[0])+v[1])%3,v[0]])
 def inverse(v):return np.stack([v[1],(v[0]-F(v[1]))%3])
 v=np.zeros((2,L,L),dtype=np.int8);v[0,0,0]=1
 assert np.array_equal(inverse(forward(v)),v) and not ((A(B(v[0]))+B(A(v[0])))%3).any()
 f0=v.copy();b0=v.copy()
 for _ in range(t):f0=forward(f0);b0=inverse(b0)
 target=(np.roll(v,t,axis=1)+np.roll(v,t,axis=2))%3
 assert np.array_equal((f0+b0+v)%3,target)
 records.append(dict(scale=s,t=t,lattice_side=L,forward_support=int(np.count_nonzero(f0)),backward_support=int(np.count_nonzero(b0)),combined_support=int(np.count_nonzero(target))))
# Actual quantum update on a small 2x2 torus: linear computational-basis permutation.
# Test conjugation of Pauli shifts on all 3^8 basis labels, and preserve symplectic pairing.
L=2;n=2*L*L;sign=(1-2*(np.arange(L)%2))[:,None]
basis=np.array(list(it.product(range(3),repeat=n)),dtype=np.int8)
def mapv(v):return forward(v.reshape(2,L,L)).ravel()
images=np.array([mapv(v) for v in basis]);assert len(set(map(tuple,images)))==3**n
for v in np.eye(n,dtype=np.int8):
 assert np.array_equal(np.array([mapv((u+v)%3) for u in basis]),(images+mapv(v))%3)
M=np.column_stack([mapv(v) for v in np.eye(n,dtype=np.int8)])
Mi=np.column_stack([inverse(v.reshape(2,L,L)).ravel() for v in np.eye(n,dtype=np.int8)])
assert np.array_equal(M@Mi%3,np.eye(n,dtype=int))
# If U|v>=|Mv>, then U X(a) U^-1=X(Ma), U Z(b) U^-1=Z(M^-T b).
assert np.array_equal(M.T@Mi.T%3,np.eye(n,dtype=int))
# Explicit noncommuting local gates: two SUM matchings between distinct rails then on-site SWAP.
for v in rng.integers(0,3,size=(16,2,L,L)):
 a0,b0=v.copy()
 b0=(b0+A(a0))%3;b0=(b0+B(a0))%3
 assert np.array_equal(np.stack([b0,a0]),forward(v))
out['temporal_QCA']=dict(identity='M^(2*3^s)+M^(-2*3^s)+I=diag(A^(2*3^s)+B^(2*3^s),same)',scales=records,small_torus_basis_states=3**n,local_layers=3,scope='exact Heisenberg Pauli history product in a supplied reversible Clifford QCA, not retrocausation or spontaneous time crystal')


# 7. Exact error-transparent clock locality optimization and algebraic obstruction.
# In the stabilizer-diagonal logical Z coset, interpolation target omega^(-x_log).
# All other Pauli cosets vanish in this logical Fourier component.
E=local[:,:8]@S.T%3;y=omega**(-local[:,8])
rr=np.array([1,0,-1]);ss=np.array([0,1,-1]);YR=rr[(-local[:,8])%3];YI=ss[(-local[:,8])%3]
mask=weights<=6;A6=omega**E[:,mask];r=y-A6@np.linalg.lstsq(A6,y,rcond=1e-10)[0]
rb=np.rint(21*r.imag/(math.sqrt(3)/2)).astype(int);ra=np.rint(21*r.real+rb/2).astype(int)
assert np.max(abs((ra+rb*omega)/21-r))<1e-10
ar,ai=rr[E[:,mask]],ss[E[:,mask]]
# Exact cyclotomic witness conjugate(r)*A6=0, conjugate(r)*y!=0.
assert not (((ra-rb)@ar+rb@ai)).any()
assert not ((ra@ai-rb@ar)).any()
dual=[int((ra-rb)@YR+rb@YI),int(ra@YI-rb@YR)]
assert dual!=[0,0]
mask7=weights<=7;A7=omega**E[:,mask7];coef7=np.linalg.lstsq(A7,y,rcond=1e-10)[0]
num=np.rint(23733*coef7.real).astype(int)
assert np.max(abs(num/23733-coef7))<1e-10
assert np.array_equal(rr[E[:,mask7]]@num,23733*YR)
assert np.array_equal(ss[E[:,mask7]]@num,23733*YI)
out['clock'].update(minimum_exact_ET_Pauli_weight=7,weight6_dual_witness_denominator=21,weight6_dual_witness_a=ra.tolist(),weight6_dual_witness_b=rb.tolist(),weight6_witness_target_inner_product=dual,weight7_coefficient_denominator=23733,weight7_numerators=num.tolist(),weight7_stabilizer_indices=np.flatnonzero(mask7).tolist(),weight7_term_count=int(np.count_nonzero(num)))
# 8. Closed-form fractal support at symmetric history scales (no periodic wrap).
# Cayley-Hamilton: N_s+N_s^-1=(A^t+B^t-1)I; N_s^3=(X^2+2XY+Y^2+X+Y)N_s-(X+Y-1)I.
corners=Counter({(0,0):1,(1,0):-1,(0,1):-1})
for (i,j),c in { (2,0):1,(1,1):2,(0,2):1,(1,0):1,(0,1):1}.items():
 for k,l in [(0,0),(1,0),(0,1)]:corners[i+k,j+l]+=c
assert len([v for v in corners.values() if v%3])==6
for rec in records:
 s0=rec['scale'];assert rec['forward_support']==(11*5**s0+9)//4 and rec['backward_support']==(11*5**s0+1)//4
out['temporal_QCA'].update(forward_support_formula='(11*5^s+9)/4',backward_support_formula='(11*5^s+1)/4',support_exponent=math.log(5,3),corner_census={str(k):int(v%3) for k,v in corners.items() if v%3})
# 9. Explicit finite-dimensional interacting matter/link comparator, exact Gauss law.
e0=np.diag([-1.,0.,1.]);U0=np.roll(np.eye(3),1,axis=0);U0[0,-1]=0;I0=np.eye(3)
kr=lambda a,b,c:np.kron(np.kron(a,b),c)
Gx=kr(I0,e0,I0)-kr(e0,I0,I0);Gy=-kr(I0,e0,I0)-kr(I0,I0,e0)
hop=kr(U0,U0,U0.T)
H=(kr(e0@e0,I0,I0)+kr(I0,I0,e0@e0))/(2*mu)+kr(I0,e0@e0,I0)/360+b*(np.eye(27)-(hop+hop.T)/2)
assert not (Gx@H-H@Gx).any() and not (Gy@H-H@Gy).any()
ev=np.linalg.eigvalsh(H);T=expm(-.2*H);R=expm(-.2j*H)
assert ev.min()>0 and np.linalg.eigvalsh(T).min()>0 and np.max(abs(R.conj().T@R-np.eye(27)))<1e-12
ix=np.flatnonzero((np.diag(Gx)==0)&(np.diag(Gy)==0));assert len(ix)==3
assert np.max(abs(R[np.ix_(np.setdiff1d(np.arange(27),ix),ix)]))<1e-12
out['spacetime'].update(finite_link_matter_hilbert_dimension=27,gauss_neutral_dimension=3,finite_matter_transfer_min=float(np.linalg.eigvalsh(T).min()),finite_matter_gauge_commutator_residual=0.)


# 10. Protected temporal QCA: transversal SUM/SWAP on the distance-four code.
# All gates connect equal physical coordinate j in two distinct logical blocks.
# Each physical fault therefore remains in a single coordinate slice of the whole QCA,
# even as its support spreads across many blocks.
L=2;sites=L*L;nb=2*sites
site=lambda x,y:((x%L)*L+(y%L))
step=[]
for x,y in it.product(range(L),repeat=2):
 step.append(('SUM',site(x,y),sites+site(x+1,y),1))
for x,y in it.product(range(L),repeat=2):
 step.append(('SUM',site(x,y),sites+site(x,y+1),1 if x%2==0 else 2))
for x,y in it.product(range(L),repeat=2):
 step.append(('SWAP',site(x,y),sites+site(x,y),1))
def prop(v,g):
 typ,c,t,aa=g;v=v.copy()
 if typ=='SUM':v[...,t]=(v[...,t]+aa*v[...,c])%3;v[...,nb+c]=(v[...,nb+c]-aa*v[...,nb+t])%3
 else:v[...,[c,t]]=v[...,[t,c]];v[...,[nb+c,nb+t]]=v[...,[nb+t,nb+c]]
 return v
# logical operation equals direct update on all basis states.
test=np.column_stack([basis,np.zeros_like(basis)])
for g in step:test=prop(test,g)
assert np.array_equal(test[:,:nb],images)
# With identical CSS blocks transversal SUM preserves stabilizers and logical labels.
# Explicit full Pauli fault census across three updates; one fault at any physical coordinate.
glist=step*3;cnt=0;maxblocks=0;distrib=Counter()
for gi,(_,c,t,aa) in enumerate(glist):
 faults=np.array([v for v in it.product(range(3),repeat=4) if any(v)])
 v=np.zeros((80,2*nb),int);v[:,[c,nb+c,t,nb+t]]=faults
 for g in glist[gi+1:]:v=prop(v,g)
 occupied=np.count_nonzero((v[:,:nb]!=0)|(v[:,nb:]!=0),axis=1)
 maxblocks=max(maxblocks,int(occupied.max()))
 for j in range(9):
  for x,z in set(zip(v[:,:nb].ravel(),v[:,nb:].ravel())):
   k=pauli(j,x,z);assert np.array_equal(dec[0][synd(k)],k)
  cnt+=80;distrib.update(occupied.tolist())
assert cnt==25920
out['temporal_QCA'].update(encoded_code='[[9,1,4]]_3',encoded_test_blocks=nb,encoded_test_physical_qutrits=9*nb,encoded_updates=3,encoded_gate_locations=len(glist)*9,encoded_single_fault_options=cnt,encoded_fault_max_affected_blocks=maxblocks,encoded_fault_affected_block_counts={int(k):int(v) for k,v in distrib.items()},encoded_scope='one physical gate fault globally, each affected block has <=1 site error and ideal recovery succeeds; noisy recovery separately audited; correlated multi-fault threshold and simultaneous non-Clifford clock not established')

def enc(x):return x.item() if isinstance(x,np.generic) else str(x)
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=enc)+'\n')
for k,v in out.items():
 if k=='recovery':v={k:x for k,x in v.items() if k!='logical_weight_histograms'}
 print(k,json.dumps(v,default=enc))
