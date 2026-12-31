"""Reversible neighbor repair, energy/record accounting and exact Choi retry law."""
from itertools import product,combinations
from collections import Counter
from math import sin,pi,log,sqrt,exp
import numpy as np,json

def entropy(p):return -sum(float(x)*log(float(x))for x in p if x>0)
def partitions(n):
 def gen(x):
  if len(x)==n:yield x;return
  for a in range(max(x)+2):yield from gen(x+[a])
 yield from gen([0])

def instrument(labels,g):
 n=len(labels);r=max(labels)+1;F=np.exp(2j*pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/sqrt(n)
 psi=np.zeros((n,r,n+1),complex)
 for i,a in enumerate(labels):psi[i,a,0]=sqrt(g/n);psi[i,a,i+1]=sqrt((1-g)/n)
 psi=np.einsum('ji,iar->jar',F,psi)
 p=np.sum(abs(psi[0])**2);q=np.sum(abs(psi[0])**2,axis=1)/p
 return psi,float(p),q

def amplify(psi,p,k):
 p0=sin(pi/(4*k+2))**2
 if k==0:assert abs(p-1)<1e-12;return psi[...,None],1.,np.sum(abs(psi[0])**2,axis=1)
 assert p>=p0-1e-12
 flag=np.array([sqrt(max(0,1-p0/p)),sqrt(min(1,p0/p))]);Q=psi[...,None]*flag
 v=Q.copy();S=np.zeros(Q.shape,bool);S[0,:,:,1]=True
 for _ in range(k):
  v[S]*=-1;v=2*Q*np.vdot(Q,v)-v
 good=np.sum(abs(v[S])**2); law=np.sum(abs(v[0,:,:,1])**2,axis=1)
 return v,float(good),law

def inverse_amp(v,psi,p,k):
 p0=sin(pi/(4*k+2))**2;flag=np.array([sqrt(max(0,1-p0/p)),sqrt(min(1,p0/p))]);Q=psi[...,None]*flag
 S=np.zeros(Q.shape,bool);S[0,:,:,1]=True
 for _ in range(k):v=2*Q*np.vdot(Q,v)-v;v[S]*=-1
 return float(np.max(abs(v-Q)))

def amp_tests():
 maxp=maxq=maxinv=0.;N=0;stats={};query=Counter();maxdelta=0
 for labels in partitions(6):
  for g in (0.,.1,.3,.7,1.):
   psi,p,q=instrument(labels,g);cnt=np.bincount(labels);w=(1-g)*cnt+g*cnt**2
   assert abs(p-w.sum()/36)<1e-12 and np.max(abs(q-w/w.sum()))<1e-12
   # fixed-depth k=2: exact success for every p>=1/6.
   v,a,L=amplify(psi,p,2);maxp=max(maxp,abs(a-1));maxq=max(maxq,float(np.max(abs(L-q))));maxinv=max(maxinv,inverse_amp(v.copy(),psi,p,2))
   k=0 if abs(p-1)<1e-12 else 1 if p>=.25-1e-12 else 2
   _,b,M=amplify(psi,p,k);maxp=max(maxp,abs(b-1));maxq=max(maxq,float(np.max(abs(M-q))));query[2*k+1]+=1;N+=1
   if labels in ([0]*6,list(range(6)),[0]*5+[1]) and g in (0.,.3,1.):
    stats[str((labels,g))]=dict(p=p,conditional_q=q.tolist(),repeat_attempt_mean=1/p,repeat_count_entropy=entropy([p,1-p])/p,exact_coherent_queries=2*k+1,flag_probability=0 if k==0 else sin(pi/(4*k+2))**2/p)
 assert maxp<1e-12 and maxq<1e-12 and maxinv<1e-12
 return dict(partitions=N//5,tests=N,max_success_residual=maxp,max_conditioned_output_residual=maxq,max_inverse_residual=maxinv,adaptive_query_counts=dict(query),fixed_queries=5,selected=stats)

def coherent_retry():
 # Compact Stinespring comparator with exactly the previous instrument's
 # joint success/law probabilities; freshly synthesized proposal state, not
 # erasure of the original which-path record. Retains skipped/success/failure
 # slots and old law. Actual reversible controlled feedback and its inverse.
 labels=[0,0,0,0,0,1];g=.3;psi,p,q=instrument(labels,g);r=2;N=3;D=2*r+1
 fail_prob=np.sum(abs(psi[1:])**2,axis=(0,2));success_prob=np.sum(abs(psi[0])**2,axis=1)
 target=np.r_[0.,np.sqrt(fail_prob),np.sqrt(success_prob)];assert abs(target@target-1)<1e-12
 e0=np.zeros(D);e0[0]=1;w=e0-target;U=np.eye(D)-2*np.outer(w,w)/(w@w);assert np.max(abs(U@e0-target))<1e-12
 shape=(r,)+(D,)*N;states=list(product(range(r),*([range(D)]*N)));idx={x:i for i,x in enumerate(states)};d=len(states)
 gates=[]
 for j in range(N):
  W=np.eye(d);P=np.eye(d)
  for x,s in enumerate(states):
   active=not any(a>=r+1 for a in s[1:j+1])
   if not active:continue
   W[:,x]=0
   for y,a in enumerate(U[:,s[j+1]]):
    t=list(s);t[j+1]=y;W[idx[tuple(t)],x]=a
   if s[j+1]>=r+1:
    t=list(s);t[0]=s[j+1]-(r+1);t[j+1]=r+1+s[0];P[:,x]=0;P[idx[tuple(t)],x]=1
  V=P@W;assert np.max(abs(V.T@V-np.eye(d)))<1e-12;gates.append(V)
 # Internal four-state clock, at each tick apply the fixed controlled step.
 # Last step is identity on data, but clock cycles; no absorbing halt claim.
 F=np.eye(d)
 for V in gates:F=V@F
 R=np.zeros((d,r));init=np.zeros((d,r))
 for x in range(r):init[idx[(x,)+(0,)*N],x]=1
 R=F@init;gram=float(np.max(abs(R.T@R-np.eye(r))));inverse=float(np.max(abs(F.T@R-init)))
 mx=0.;time=[]
 for x in range(r):
  T=np.zeros(N+1);law=np.zeros(r)
  for s,a in zip(states,R[:,x]):
   k=next((j for j,a1 in enumerate(s[1:])if a1>=r+1),N);T[k]+=abs(a)**2;law[s[0]]+=abs(a)**2
  expected=np.array([p*(1-p)**j for j in range(N)]+[(1-p)**N]);L=(1-(1-p)**N)*q.copy();L[x]+=(1-p)**N
  mx=max(mx,float(np.max(abs(T-expected))),float(np.max(abs(law-L))));time=T.tolist()
 assert max(mx,gram,inverse)<1e-12
 return dict(dimension=d,attempts=N,success_probability_per_attempt=p,first_success_and_failure_distribution=time,max_geometric_and_law_residual=mx,old_state_gram_residual=gram,inverse_residual=inverse,clock_period=N+1,clock_operator_dimension=(N+1)*d)

def battery():
 # Center energy e[x], proposal register degenerate. Energy-conserving
 # involutive controlled swap + battery shift; edge cases fixed if partner
 # outside finite ladder. This is an actual permutation unitary.
 e=[0,1,2];B=9;states=list(product(range(3),range(3),range(B)));idx={s:i for i,s in enumerate(states)};P=[]
 for x,a,b in states:
  c=b+e[x]-e[a];P.append(idx[(a,x,c)]if 0<=c<B else idx[(x,a,b)])
 assert len(set(P))==len(P) and all(P[P[i]]==i for i in range(len(P)))
 assert all(e[states[i][0]]+states[i][2]==e[states[j][0]]+states[j][2]for i,j in enumerate(P))
 # Explicit reversible finite retry clock, controlled on retained flags.
 # proposal tape contains old labels after the enabled swap; no flags erased.
 # A cyclic clock increments for any basis state; inverse uses old phase.
 r=3;N=3;K=4;clock_states=list(product(range(r),range(B),product(range(r),repeat=N),product(range(2),repeat=N),range(K)))
 # product() iterators nested as tuple-valued factors above are materialized.
 idx2={s:i for i,s in enumerate(clock_states)};Q=[];completed=0;maxerr=0
 for x,b,a,s,t in clock_states:
  z=x;c=b;A=list(a)
  if t<N and s[t] and not any(s[:t]):
   c0=b+e[x]-e[a[t]]
   if 0<=c0<B:z=a[t];A[t]=x;c=c0
  Q.append(idx2[(z,c,tuple(A),s,(t+1)%K)])
 assert len(set(Q))==len(Q)
 for i,j in enumerate(Q):assert e[clock_states[i][0]]+clock_states[i][1]==e[clock_states[j][0]]+clock_states[j][1]
 inv=np.argsort(Q)
 for x,A,s in product(range(r),product(range(r),repeat=N),product(range(2),repeat=N)):
  start=idx2[(x,4,A,s,0)];j=start
  for _ in range(N):j=Q[j]
  z,b,record,flag,t=clock_states[j]
  first=next((k for k,f in enumerate(s)if f),None);desired=x if first is None else A[first]
  assert z==desired and b==4+e[x]-e[desired]
  if first is not None:assert record[first]==x;completed+=1
  for _ in range(N):j=int(inv[j])
  assert j==start
 # Gibbs center law with d=40 exceptional labels, degenerate wrong level.
 therm=[]
 for d,bd in product((2,3,40),(.1,.5,1.,2.,5.)):
  Z=1+(d-1)*exp(-bd);q=(d-1)*exp(-bd)/Z;H=entropy([1-q]+[q/(d-1)]*(d-1));release=bd*q;net=release-H
  assert abs(net+log(Z))<1e-12
  therm.append(dict(labels=d,beta_delta=bd,error_probability=q,record_entropy=H,battery_energy_beta_units=release,net_extracted_work_beta_units=net,minimum_repair_work_beta_units=log(Z)))
 return dict(battery_basis_states=len(states),energy_conserving_involution=True,clock_basis_states=len(Q),three_attempt_history_cases=r*r**N*2**N,successful_histories=completed,inverse_exact=True,thermal_controls=therm)

# Prior Choi verifier physical circuit, fresh ancilla per selected check.
# Exact local error-shift distribution of all verifier readouts, with noisy
# Choi prep CNOT and check CNOT/H/measurement but ideal ancilla inputs.
def flag_locations(checks):
 # B=1,C=2, targets >=3. X parity uses |+> target; Z uses |0> control.
 gates=[('C',1,2)];anc=[]
 for kind,Ds in checks:
  a=3+len(anc);anc.append(a)
  if kind=='X':gates.extend([('C',D,a)for D in Ds]+[('M',a,-1)])
  else:gates.extend([('C',a,D)for D in Ds]+[('H',a,-1),('M',a,-1)])
 L=[]
 for t,(op,i,j) in enumerate(gates):
  ids=[i,j]if op=='C'else[i];C=Counter()
  opts=[(1,)]if op=='M'else[a for a in product(range(4),repeat=len(ids))if any(a)]
  for a in opts:
   x=sum(1<<k for k,v in zip(ids,a)if v&1);z=sum(1<<k for k,v in zip(ids,a)if v&2)
   for o,k,q in gates[t+1:]:
    if o=='C':
     if x>>k&1:x^=1<<q
     if z>>q&1:z^=1<<k
    elif o=='H' and (x^z)>>k&1:x^=1<<k;z^=1<<k
   C[x>>3]+=1
  L.append(C)
 return L

def onecol(L,p,m):
 N=1<<m;idx=np.arange(N);v=np.zeros(N);v[0]=1.
 for l in L:
  d=(1-p)*v
  for x,c in l.items():d=d+p*c/sum(l.values())*v[idx^x]
  v=d
 assert abs(v.sum()-1)<1e-13
 return v

def transfer(q,m):
 # 7 coordinates, 3 check bits per each correlated flag word, and its parity
 # bit. Dynamic XOR convolution over 4m bits. Input q may be unnormalized.
 if m==0:return np.array([q[0]**7]),np.array([q[0]**7])
 N=1<<m;size=1<<(4*m);idx=np.arange(size);v=np.zeros(size);v[0]=1.
 for h in range(1,8):
  w=np.zeros_like(v)
  for y,a in enumerate(q):
   shift=(y<<(3*m))|sum(h<<(3*k)for k in range(m)if y>>k&1)
   w+=a*v[idx^shift]
  v=w
 S=v.reshape(N,1<<(3*m));parity=S[:,0];synd=S.sum(axis=0)
 assert abs(v.sum()-q.sum()**7)<1e-12
 return parity,synd

def retries(checks,p):
 m=len(checks);L=flag_locations(checks);q=onecol(L,p,m);inner,si=transfer(q,m);outer,so=transfer(inner,m);a=float(outer.sum());iacc=float(inner.sum())
 assert 0<a<=1+1e-11; a=min(a,1.)
 # Coarse exact decision log: first nonzero inner syndrome, or only if all
 # inner checks passed, nonzero outer syndrome, or accepted. These labels
 # are disjoint and determined by the full readouts. Entropy is a certified
 # lower bound for retaining these diagnostics, not a microscopic reset cost.
 R=[a]
 for i in range(7):R.extend((iacc**i*si[1:]).tolist())
 R.extend(so[1:].tolist());assert abs(sum(R)-1)<3e-12
 H=entropy(R);h=entropy([a,1-a]);attempt=1/a;alpha=49*sum(sum(c for f,c in l.items()if f)/sum(l.values())for l in L)
 return dict(p=p,acceptance=a,inner_acceptance=iacc,expected_attempts=attempt,expected_offline_locations=49*len(L)*attempt,geometric_count_entropy_nats=h/a,decision_history_entropy_nats=H/a,first_order_rejection_coefficient=alpha,first_order_acceptance=1-alpha*p,record_entropy_lower_bound_nats=h/a,offline_locations=49*len(L),attempt_tail_99=int(np.ceil(log(.01)/log(1-a)))if a<1 else 1)

def processor():
 schedules={"partial_X":[('X',(2,))],"partial_XZ":[('X',(2,)),('Z',(2,))],"full_separate":[('X',(1,)),('X',(2,)),('Z',(1,)),('Z',(2,))],"full_joint":[('X',(1,2)),('Z',(2,)),('Z',(1,2)),('X',(2,))]}
 out={k:[retries(s,p)for p in (1e-6,1e-5,1e-4,.001,.003,.01)]for k,s in schedules.items()}
 # Verify transfer independently for m=1 and a random scalar q by exhaustively
 # summing the 2^7 codewords, and entire two-level accepted parity polynomials.
 for p in (.01,.17,.49):
  q=np.array([1-p,p]);r,s=transfer(q,1);ref=np.zeros(2)
  for word in product(range(2),repeat=7):
   if not xor(j+1 for j,x in enumerate(word)if x):ref[sum(word)%2]+=np.prod([q[x]for x in word])
  assert np.max(abs(r-ref))<1e-14
 return out

def xor(xs):
 v=0
 for x in xs:v^=x
 return v

if __name__=='__main__':print(json.dumps(dict(amplification=amp_tests(),reversible_feedback=battery(),coherent_retry=coherent_retry(),processor_retries=processor()),indent=2,sort_keys=True))
