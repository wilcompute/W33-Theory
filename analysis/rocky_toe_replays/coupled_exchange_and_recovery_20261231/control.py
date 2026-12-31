"""Three-fault verified Golay Bell resources and independent nested magic factories."""
from itertools import product,combinations
from collections import Counter
import random,json,math
import numpy as np
T=3

def xor(xs):
 v=0
 for x in xs:v^=x
 return v

def span(rows):return {xor(r for i,r in enumerate(rows)if k>>i&1)for k in range(1<<len(rows))}
def rank(rows):
 b={}
 for r in rows:
  while r:
   p=r.bit_length()-1
   if p in b:r^=b[p]
   else:b[p]=r;break
 return len(b)

def golay():
 # Binary cyclic [23,12,7] Golay generator polynomial x^11+x^9+x^7+x^6+x^5+x+1.
 g=sum(1<<i for i in (0,1,5,6,7,9,11));C=span([g<<i for i in range(12)]);assert len(C)==4096
 weight=Counter(c.bit_count()for c in C);assert min(w for w in weight if w)==7
 G={c for c in C if c.bit_count()%2==0};assert len(G)==2048 and min(c.bit_count()for c in G if c)==8
 basis=[]
 for c in sorted(G,key=lambda x:(x.bit_count(),x)):
  if rank(basis+[c])>len(basis):basis.append(c)
  if len(basis)==11:break
 assert all(r.bit_count()==8 for r in basis) and all((a&b).bit_count()%2==0 for a in basis for b in basis)
 v=min(c for c in C if c.bit_count()==7);assert all((v&r).bit_count()%2==0 for r in basis)
 assert span(basis)==G and C==G|{c^v for c in G}
 # Perfect classical decoder: every syndrome has exactly one weight<=3 error.
 E={}
 for k in range(4):
  for S in combinations(range(23),k):
   e=sum(1<<j for j in S);sy=sum(((e&r).bit_count()%2)<<i for i,r in enumerate(basis))
   assert sy not in E;E[sy]=e
 assert len(E)==2048
 # Raw half + encoded block Bell, and encoded double Bell (two-site logical pair).
 R=[r<<1 for r in basis]+[(v<<1)|1]
 B=basis+[r<<23 for r in basis]+[v|(v<<23)]
 for rows,n in [(R,24),(B,46)]:assert len(rows)==rank(rows)==n//2 and all((a&b).bit_count()%2==0 for a in rows for b in rows)
 return dict(classical_weight_enumerator=dict(weight),quantum_stabilizer_min_weight=8,quantum_logical_min_weight=7,perfect_single_polarization_decoder_syndromes=len(E),generator_masks=basis,logical_mask=v,raw_golay_bell_masks=R,encoded_golay_bell_masks=B,raw_measurement_weights=[r.bit_count()for r in R]*2,encoded_measurement_weights=[r.bit_count()for r in B]*2)

# Cat X mask after naive fanout (pivot 0). Each location yields a weighted
# shift of this final mask. Z-only faults are counted as zero X shift.
def prep_locs(n):
 L=[]
 full=(1<<n)-1
 # initial |+> at pivot X fault acts identically on cat, others X one-site.
 for i in range(n):
  m=full if i==0 else 1<<i
  L.append(Counter({0:1,m:2}))
 for j in range(1,n):
  a=(1<<0)|sum(1<<k for k in range(j+1,n));b=1<<j
  L.append(Counter({0:3,a:4,b:4,a^b:4}))
 return L

def initial_masks(n,weighted=False):
 S=[Counter()for _ in range(T+1)];S[0][0]=1
 for L in prep_locs(n):
  for f in range(T,0,-1):
   for x,c in S[f-1].items():
    for y,d in L.items():S[f][x^y]+=c*d
 return S

def check_template():
 # shift bits (two controls i,j) and classical parity-flip bit; independent
 # target prep, two cat-control CNOT faults, final measurement bit flip.
 L=[Counter({(0,0):1,(0,1):2}),Counter({(0,0):3,(1,0):4,(0,1):4,(1,1):4}),Counter({(0,0):3,(2,0):4,(0,1):4,(2,1):4}),Counter({(0,1):1})]
 S=Counter({(0,0,0):1})
 for C in L:
  U=S.copy()
  for(f,x,p),a in S.items():
   if f==T:continue
   for(y,q),b in C.items():U[(f+1,x^y,p^q)]+=a*b
  S=U
 return S

TEMPLATE=check_template()
class Search:
 def __init__(self,n):
  self.n=n;self.N=1<<n;self.full=(1<<self.N)-1
  self.bits=[sum(1<<x for x in range(self.N)if x>>i&1)for i in range(n)]
  self.good=[sum(1<<x for x in range(self.N)if min(x.bit_count(),n-x.bit_count())<=f)for f in range(T+1)]
  self.start=[sum(1<<x for x in C)for C in initial_masks(n)]
  self.edges=[(i,j)for i,j in combinations(range(n),2)]
 def perm(self,a,i):
  m=self.bits[i];d=1<<i
  return ((a&m)>>d)|((a&(self.full^m))<<d)
 def test(self,seq):
  B=self.start[:]
  for i,j in seq:
   pm=self.bits[i]^self.bits[j];filters=[self.full^pm,pm];D=[0]*4
   for(f,d,p),_ in TEMPLATE.items():
    for k in range(4-f):
     x=B[k]&filters[p]
     if d&1:x=self.perm(x,i)
     if d&2:x=self.perm(x,j)
     D[k+f]|=x
   B=D
  return all(not (B[f]&(self.full^self.good[f]))for f in range(4))
 def test_idle_gaps(self,seq):
  # Adversarial extra cat X idle faults at any gap, with cost one each.
  # Allow repeated sites and arbitrarily many idle locations per gap; this
  # overapproximates their reachable masks through three total faults.
  def close(B):
   B=B[:]
   for k in range(3):
    for i in range(self.n):B[k+1]|=self.perm(B[k],i)
   return B
  B=close(self.start)
  for i,j in seq:
   pm=self.bits[i]^self.bits[j];filters=[self.full^pm,pm];D=[0]*4
   for(f,d,p),_ in TEMPLATE.items():
    for k in range(4-f):
     x=B[k]&filters[p]
     if d&1:x=self.perm(x,i)
     if d&2:x=self.perm(x,j)
     D[k+f]|=x
   B=close(D)
  return [not (B[f]&(self.full^self.good[f]))for f in range(4)]
 def census(self,seq):
  B=initial_masks(self.n);n=self.n
  for i,j in seq:
   D=[Counter()for _ in range(4)]
   for f,C in enumerate(B):
    for x,a in C.items():
     p=((x>>i)^(x>>j))&1
     for(k,d,q),b in TEMPLATE.items():
      if f+k>3 or p!=q:continue
      y=x^((1<<i)if d&1 else 0)^((1<<j)if d&2 else 0)
      D[f+k][y]+=a*b
   B=D
  acc=[sum(C.values())for C in B];bad=[sum(a for x,a in C.items()if min(x.bit_count(),n-x.bit_count())>f)for f,C in enumerate(B)]
  maxspread=[max(min(x.bit_count(),n-x.bit_count())for x in C)if C else 0 for C in B]
  # total fault tuples over prep and all 4 check locations, exact polynomial.
  totals=[1,0,0,0]
  rates=[sum(C.values())for C in prep_locs(n)]+[x for _ in seq for x in (3,15,15,1)]
  for a in rates:
   for f in range(3,0,-1):totals[f]+=a*totals[f-1]
  return dict(checks=len(seq),sequence=seq,locations=len(rates),all_faults_by_order=totals,accepted_by_order=acc,bad_by_order=bad,max_spread_by_order=maxspread)
 def optimise(self):
  path=[(i,i+1)for i in range(self.n-1)]*3
  assert self.test(path)
  rng=random.Random(1234+self.n);best=path[:]
  # Try different tree topologies and greedy deletion orders. This is an
  # upper bound, never a claim of globally minimum schedule.
  trees=[]
  trees.append([(i,i+1)for i in range(self.n-1)])
  trees.append([(0,i)for i in range(1,self.n)])
  # compare long-range parity checks across fanout order
  order=[j for i in range((self.n+1)//2)for j in (i,i+self.n//2)if j<self.n]
  if len(set(order))==self.n:trees.append([tuple(sorted((a,b)))for a,b in zip(order,order[1:])])
  for _ in range(3):
   order=list(range(self.n));rng.shuffle(order);trees.append([tuple(sorted((a,b)))for a,b in zip(order,order[1:])])
  for tree in trees:
   for rr in range(4):
    seq=tree*3;assert self.test(seq)
    idx=list(range(len(seq)));rng.shuffle(idx)
    # Delete by original identities; index shifts cannot alter ordering.
    tagged=list(enumerate(seq))
    for k in idx:
     trial=[x for x in tagged if x[0]!=k]
     if self.test([x[1]for x in trial]):tagged=trial
    seq=[x[1]for x in tagged]
    if len(seq)<len(best):best=seq
  assert self.test(best)
  # prove no single check can be deleted from final schedule (not global optimality).
  irreducible=all(not self.test(best[:i]+best[i+1:])for i in range(len(best)))
  out=self.census(best);assert out['bad_by_order']==[0]*4
  base=self.census(path);assert base['bad_by_order']==[0]*4
  return dict(optimised=out,repeated_path=base,locally_irreducible=irreducible,adversarial_idle_gap_safe_by_order=self.test_idle_gaps(best))

def independent_census(n,seq):
 # Independent full Clifford fault signature propagation; each parity
 # ancilla has its own wire. All nonidentity Pauli types enumerated.
 gates=[('I',i,-1)for i in range(n)]+[('C',0,j)for j in range(1,n)]
 for a,(i,j) in enumerate(seq,n):gates += [('I',a,-1),('C',i,a),('C',j,a),('M',a,-1)]
 L=[];mask=(1<<n)-1
 for t,(op,i,j) in enumerate(gates):
  out=Counter();ids=[i,j]if op=='C'else[i]
  pp=[(1,)]if op=='M'else [a for a in product(range(4),repeat=len(ids))if any(a)]
  for a in pp:
   x=sum(1<<k for k,v in zip(ids,a)if v&1);z=sum(1<<k for k,v in zip(ids,a)if v&2)
   for op2,k,l in gates[t+1:]:
    if op2=='C':
     if x>>k&1:x^=1<<l
     if z>>l&1:z^=1<<k
   out[(x>>n,x&mask)]+=1
  L.append(out)
 A=sum(L,Counter())
 def convolve(A,B):
  out=Counter()
  for(s,x),a in A.items():
   for(t,y),b in B.items():out[(s^t,x^y)]+=a*b
  return out
 B=convolve(A,A);C=Counter();D=Counter()
 for l in L:
  ll=convolve(l,l);C.update(ll);D.update(convolve(ll,l))
 O2=B.copy();O2.subtract(C)
 # Only evaluate zero verifier syndrome for triple; this avoids a dense
 # convolution. Inclusion-exclusion removes multiple faults at same location.
 def accept3(P,Q):
  by={}
  for(s,x),a in Q.items():by.setdefault(s,[]).append((x,a))
  out=Counter()
  for(s,x),a in P.items():
   for y,b in by.get(s,[]):out[x^y]+=a*b
  return out
 O3=accept3(B,A);Q=accept3(C,A)
 for x,a in Q.items():O3[x]-=3*a
 for(s,x),a in D.items():
  if s==0:O3[x]+=2*a
 out=[];bad=[]
 for f,d,mult in [(1,Counter({x:a for(s,x),a in A.items()if s==0}),1),(2,Counter({x:a for(s,x),a in O2.items()if s==0}),2),(3,O3,6)]:
  assert all(a>=0 and a%mult==0 for a in d.values())
  out.append(sum(d.values())//mult);bad.append(sum(a for x,a in d.items()if min(x.bit_count(),n-x.bit_count())>f)//mult)
 return dict(accepted_by_order=[1]+out,bad_by_order=[0]+bad,distinct_single_fault_signatures=len(A))

def nested():
 A=[0]*16;B=[0]*16
 for x in range(1<<15):
  w=x.bit_count();s=xor(i+1 for i in range(15)if x>>i&1)
  if s==0:(B if w%2 else A)[w]+=1
 # Coefficients of nested acceptance with inner errors all zero syndrome.
 # Use exact integer polynomial convolution; count accepted logical failures.
 def mul(a,b):
  c=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   if x:
    for j,y in enumerate(b):c[i+j]+=x*y
  return c
 def power(a,k):
  c=[1]
  for _ in range(k):c=mul(c,a)
  return c
 C=[0]*226;D=[0]*226
 powersA=[power(A,k)for k in range(16)];powersB=[power(B,k)for k in range(16)]
 for k in range(16):
  if not (A[k] or B[k]):continue
  p=mul(powersA[15-k],powersB[k])
  for i,x in enumerate(p):C[i]+=(A[k]+B[k])*x;D[i]+=B[k]*x
 assert next(i for i,c in enumerate(D)if c)==9 and D[9]==35**4
 return dict(inner_masks=2**15,outer_input_resources=225,accepted_small_weight=C[:13],malignant_small_weight=D[:13],minimum_malignant=9,number_minimum_malignant=D[9],total_weight9_masks=math.comb(225,9),random_weight9_malignant_fraction=D[9]/math.comb(225,9),all_3_raw_fault_masks=math.comb(225,3),malignant_3_raw_fault_masks=0)

if __name__=='__main__':
 G=golay();cats={str(n):Search(n).optimise()for n in (8,13,14,16)}
 for n,C in cats.items():
  C['independent_full_pauli_replay']=independent_census(int(n),C['optimised']['sequence']);assert C['independent_full_pauli_replay']['accepted_by_order']==C['optimised']['accepted_by_order'] and C['independent_full_pauli_replay']['bad_by_order']==[0]*4
 for which in ('raw','encoded'):
  W=G[which+'_measurement_weights'];G[which+'_full_verification']={'syndrome_rounds':3,'stabilizer_checks':3*len(W),'cat_pair_checks':3*sum(cats[str(w)]['optimised']['checks']for w in W),'cat_data_controlled_Paulis':3*sum(W),'cat_prep_CNOTs':3*sum(w-1 for w in W),'max_cat_width':max(W),'max_ancilla_qubits_reused':max(W)+1}
 print(json.dumps(dict(golay=G,cats=cats,nested_distillation=nested()),indent=2,sort_keys=True))
