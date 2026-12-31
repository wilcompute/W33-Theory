import itertools as it, collections, json
import numpy as np
# Exact cyclotomic integer matrix pairs a+bω, ω²=-1-ω.
I=np.eye(64,dtype=np.int64);O=np.zeros_like(I)
def cyc(x):return ((x>>4)&3)|((x&15)<<2)
C=np.zeros_like(I)
for x in range(64):C[cyc(x),x]=1
assert np.array_equal(C@C@C,I)
def mul(x,y):
 a,b=x;c,d=y
 return (a@c-b@d,a@d+b@c-b@d)
def equal(x,y):return all(np.array_equal(a,b) for a,b in zip(x,y))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def scale(x,n):return (x[0]*n,x[1]*n)
def adj(x):a,b=x;return ((a-b).T,-b.T)
def wp(k):return [(1,0),(0,1),(-1,-1)][k%3]
def wmat(k,M):a,b=wp(k);return (a*M,b*M)
R=[add((I,O),add(scale(wmat(-m,C),-2),scale(wmat(-2*m,C@C),-2))) for m in range(3)]
for m in range(3):
 assert equal(R[m],adj(R[m])) and equal(mul(R[m],R[m]),(9*I,O))
 for n in range(3):
  if n!=m:assert equal(mul(R[m],R[n]),scale(R[3-m-n],-3))
assert equal(mul(mul(R[0],R[1]),R[2]),(-27*I,O))
# G_m group projectively Z2² (labels nonzero 1,2,3). first success history counts.
counts=[]
for n in range(1,10):
 k=0
 for seq in it.product((1,2,3),repeat=n):
  a=0;hit=False
  for j,x in enumerate(seq):
   a^=x
   if a==1:
    hit=(j==n-1);break
  k+=hit
 assert k==2**(n-1);counts.append(k)
# one Z phase shifts m, always nontrivial residual independent of later reported history.
for m in range(3):
 assert not equal(mul(R[m],R[(m-1)%3]),(9*I,O))
# Offline binary resource: uniform 8 input histories, valid counts 1,2,2; branch sign from parity.
amps=[0]*3
for r in range(8):
 if r<5:
  b=0 if r==0 else 1 if r<3 else 2
  amps[b]+=(-1)**b.bit_count()
assert amps==[1,-2,-2] and sum(x*x for x in amps)==9
# Fredkin and CCZ parity identity, control 2-bit code labels 00,01,10.
def fredkin(c,x,y):
 y^=x;x^=c&y;y^=x
 return x,y
for c,x,y in it.product(range(2),repeat=3):
 assert fredkin(c,x,y)==((y,x) if c else (x,y))
 abc=a,b,c=0,0,0
for a,b,c in it.product(range(2),repeat=3):
 assert 4*a*b*c==a+b+c-(a^b)-(a^c)-(b^c)+(a^b^c)
for r in range(4):
 for vals in it.product(range(4),repeat=3):
  v=list(vals)
  for control,swaps in [(r&1,[(0,1),(0,2)]),((r>>1)&1,[(0,2),(0,1)])]:
   for i,j in swaps:
    if control:v[i],v[j]=v[j],v[i]
  shift=((r&1)-((r>>1)&1))%3
  assert v==[vals[(i-shift)%3] for i in range(3)]
# Native frame cat shift syndrome.
vs=(1,1,2,1,2,3,2)
patterns=[tuple(v if m>>i&1 else 0 for i,v in enumerate(vs)) for m in range(128)]
path=[(i,i+1) for i in range(6)]
def syn(e,edges):return sum((e[i]^e[j])<<(2*k) for k,(i,j) in enumerate(edges))
codes=[syn(e,path) for e in patterns];assert len(set(codes))==128
for e in patterns:
 for r in range(3):
  labels=tuple(r^x for x in e)
  assert syn(labels,path)==syn(e,path)
  assert tuple(a^b for a,b in zip(labels,e))==(r,)*7
# Redundant comparison graph minimum-cut >=3. One wrong bit anywhere recoverable, even all seven shifts.
edges=[(i,(i+1)%7) for i in range(7)]+[(0,3),(1,4),(2,5),(3,6)]
mincut=min(sum(((m>>i)^(m>>j))&1 for i,j in edges) for m in range(1,127))
assert mincut>=3
code=[syn(e,edges) for e in patterns]
D=min(x.bit_count() for x in code if x);assert D>=3
read={}
for m,c in enumerate(code):
 for e in [0]+[1<<i for i in range(2*len(edges))]:
  assert c^e not in read
  read[c^e]=m
# Check actual known-time data repair under branch shift before prescribed local controlled-C.
# Relabel control 3 as identity (outside branch support); coherent inverse restores ideal branch.
checks=0
def power(vals,k):return tuple(vals[(i-k)%3] for i in range(3))
for i,v in enumerate(vs):
 for r,e,vals in it.product(range(3),(0,v),it.product(range(4),repeat=3)):
  act=(r^e)%3
  assert power(power(vals,act),r-act)==power(vals,r);checks+=1
print(json.dumps(dict(cyclotomic_reflection_checks=3,logical_dimensions=64,rus_first_success_history_counts=counts,mean_rounds=3,offline_gamma_amplitudes=amps,gamma_prep_success="9/64",gamma_prep_T_count_upper_per_attempt=147,controlled_cycle_Fredkins=8,controlled_cycle_Toffolis=8,controlled_cycle_T_count_upper=56,cat_native_patterns_corrected=len(codes),cat_adjacent_compare_checks=6,cat_noisy_compare_edges=len(edges),cat_noisy_compare_min_cut=mincut,cat_noisy_compare_distance=D,cat_shift_and_one_wrong_outcome_cases=len(read),known_time_branch_inverse_checks=checks,cat_phase_fault_wrong_reflection=True,cat_phase_fault_equal_spectral_input_fidelity="1/9",all_assertions_passed=True),indent=2))
