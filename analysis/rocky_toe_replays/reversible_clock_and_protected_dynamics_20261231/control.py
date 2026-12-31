"""Noisy transversal Golay encoded T-injection and exact leading fault orders."""
from itertools import product,combinations
from collections import Counter
from math import comb
from fractions import Fraction
import numpy as np,json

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
 g=sum(1<<i for i in (0,1,5,6,7,9,11));C=span([g<<i for i in range(12)]);G={c for c in C if c.bit_count()%2==0}
 basis=[]
 for c in sorted(G,key=lambda x:(x.bit_count(),x)):
  if rank(basis+[c])>len(basis):basis.append(c)
  if len(basis)==11:break
 assert span(basis)==G and len(G)==2048
 def syndrome(e):return sum(((e&r).bit_count()%2)<<i for i,r in enumerate(basis))
 dec={}
 for k in range(4):
  for S in combinations(range(23),k):
   e=sum(1<<j for j in S);s=syndrome(e);assert s not in dec;dec[s]=e
 assert len(dec)==2048
 # Every weight-four error produces nonzero odd logical codeword on correction.
 # Higher orders expose code-distance vs deterministic decoding distinction.
 hist={};examples={}
 for k in range(4,8):
  cnt=Counter()
  for S in combinations(range(23),k):
   e=sum(1<<j for j in S);r=e^dec[syndrome(e)]
   assert r in C
   cnt[r.bit_count()]+=1
   if r.bit_count()%2 and k not in examples:examples[k]=[e,dec[syndrome(e)],r]
  hist[k]=dict(cnt)
 assert hist[4]=={7:comb(23,4)}
 return C,G,basis,dec,hist,examples

# A=0 (data), M=1 (magic), B=2 (Bell input), C=3 (Bell output).
 # M measured before Bell gates; can commute its readout to end because no
# subsequent gate touches M. Fault after measurement is a report-bit flip.
GATES=[('C',0,1),('M',1,-1),('C',0,2),('H',0,-1),('M',0,-1),('M',2,-1)]
def propagate(x,z,g):
 op,i,j=g
 if op=='C':
  if x>>i&1:x^=1<<j
  if z>>j&1:z^=1<<i
 elif op=='H':
  if (x^z)>>i&1:x^=1<<i;z^=1<<i
 return x,z

def local_signatures():
 L=[]
 for t,(op,i,j) in enumerate(GATES):
  ids=[i,j]if op=='C'else[i];C=Counter()
  options=[(1,)]if op=='M'else [p for p in product(range(4),repeat=len(ids))if any(p)]
  for p in options:
   x=sum(1<<k for k,v in zip(ids,p)if v&1);z=sum(1<<k for k,v in zip(ids,p)if v&2)
   for g in GATES[t+1:]:x,z=propagate(x,z,g)
   # bit0=u (Bell X read), bit1=v (Bell Z read), bit2=b (magic Z read)
   delta=((x>>0)&1)|(((x>>2)&1)<<1)|(((x>>1)&1)<<2)
   C[delta]+=1
  L.append(C)
 return L

def gate_matrix():
 X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2);S=np.diag([1,1j]);T=np.diag([1,np.exp(1j*np.pi/4)])
 P=np.zeros((16,2),complex)
 # basis convention index = 8*A+4*M+2*B+C
 for a,m,b in product(range(2),repeat=3):P[8*a+4*m+2*b+b,a]=T[m,m]/2
 def cnot(a,b):
  U=np.zeros((16,16),complex)
  for i in range(16):
   bits=(i>>np.arange(3,-1,-1))&1;new=bits.copy();new[b]^=new[a];U[int(new@2**np.arange(3,-1,-1)),i]=1
  return U
 Q=np.kron(H,np.eye(8))@cnot(0,2)@cnot(0,1)@P;Q=Q.reshape(2,2,2,2,2)
 res=0.;bad_min=1e9;count=0
 for u,b,v in product(range(2),repeat=3):
  K=Q[u,b,v];corr=np.linalg.matrix_power(S,b)@np.linalg.matrix_power(Z,u)@np.linalg.matrix_power(X,v)
  W=corr@K;phase=np.vdot(T,W)/2
  res=max(res,float(np.max(abs(W-phase*T))),abs(abs(phase)-1/np.sqrt(8)))
  for du,dv,db in product(range(2),repeat=3):
   if not (du or dv or db):continue
   F=np.linalg.matrix_power(S,b^db)@np.linalg.matrix_power(Z,u^du)@np.linalg.matrix_power(X,v^dv)@K
   overlap=abs(np.vdot(T,F))/np.sqrt(2*np.vdot(F,F).real)
   bad_min=min(bad_min,float(1-overlap));count+=1
 assert res<1e-12 and bad_min>0.1
 return dict(ideal_outcomes=8,max_residual=res,wrong_frame_tests=count,min_projective_trace_overlap_deficit=bad_min)

def fault_census(C,G):
 L=local_signatures();W=sum(L,Counter());assert sum(W.values())==36
 # At most 7 distinct locations/physical faults per column (actual 6).
 by=Counter({(0,0):1})
 for l in L:
  out=by.copy()
  for(f,x),a in by.items():
   if f>=7:continue
   for y,b in l.items():out[(f+1,x^y)]+=a*b
  by=out
 def mul(a,b):
  c=[0]*8
  for i,x in enumerate(a):
   for j,y in enumerate(b[:8-i]):c[i+j]+=x*y
  return c
 def pow23(a):
  p=[1]+[0]*7
  for _ in range(23):p=mul(p,a)
  return p
 total=pow23([sum(by[(f,x)]for x in range(8))for f in range(8)])
 zero=pow23([by[(f,0)]for f in range(8)])
 # Leading deterministic decoder failure: at most 4 active columns for 4 faults.
 # If four distinct columns and one error word has four ones, that word
 # misdecodes to a weight7 logical. Union of 3 all-one events.
 bad4local=0
 for S in range(1,8):
  w=sum(c for x,c in W.items()if (x&S)==S)
  bad4local+=(-1)**(S.bit_count()+1)*w**4
 independent=sum(mathprod(W[x]for x in sig)for sig in product(range(8),repeat=4)if (sig[0]&sig[1]&sig[2]&sig[3]))
 assert bad4local==independent
 bad4=comb(23,4)*bad4local
 # Strict postselection: if every syndrome vanishes, each error word is in C.
 # Up to six faults, no nonzero codeword. At seven, any nonzero word must
 # be a minimum-weight heptad, necessarily same support for all nonzero words.
 heptads={c for c in C if c.bit_count()==7};assert len(heptads)==253 and not heptads&G
 bad7=len(heptads)*sum(W[x]**7 for x in range(1,8))
 # Independent exact check of Steiner 4-(23,7,1) structure.
 blocksets=Counter(S for h in heptads for S in combinations([i for i in range(23)if h>>i&1],4))
 assert len(blocksets)==comb(23,4) and set(blocksets.values())=={1}
 accepted=zero.copy();accepted[7]+=bad7
 # Decompose wrong gate signature by bits.
 det_signature=Counter()
 for sig in product(range(8),repeat=4):
  x=sig[0]&sig[1]&sig[2]&sig[3]
  if x:det_signature[x]+=comb(23,4)*mathprod(W[s]for s in sig)
 assert sum(det_signature.values())==bad4
 strict_signature={x:len(heptads)*W[x]**7 for x in range(1,8)}
 # Verify five disjoint 4-set complements partition the remaining 20 sites
 # for each triple, and use it to characterize exact syndrome ambiguity.
 triples={sum(1<<i for i in S):[]for S in combinations(range(23),3)}
 for h in heptads:
  for S in combinations([i for i in range(23)if h>>i&1],3):
   s=sum(1<<i for i in S);triples[s].append(h^s)
 for s,Q in triples.items():assert len(Q)==5 and xor(Q)==((1<<23)-1)^s and sum(q.bit_count()for q in Q)==20
 J=joint4(W,len(heptads),bad4);J['triple_complement_partitions']=len(triples);J['union3_four_fault_accepted']=total[4]-comb(23,4)*sum(W[x]for x in range(1,8))**4+J['identical_signature_unavoidable_four_faults'];J['union3_four_fault_acceptance_fraction']=J['union3_four_fault_accepted']/total[4]
 # Physical comparator: equal independent per-location fault probability p,
 # with uniform nonidentity gate Paulis (readouts simple bit flip). Scale
 # every local signature weight by common denominator 15 for exact arithmetic.
 V=Counter()
 for l in L:
  scale=15//sum(l.values());assert scale*sum(l.values())==15
  for x,c in l.items():V[x]+=c*scale
 assert sum(V.values())==90
 det=comb(23,4)*sum((-1)**(S.bit_count()+1)*sum(c for x,c in V.items()if x&S==S)**4 for S in range(1,8))
 JV=joint4(V,len(heptads),det)
 strict=len(heptads)*sum(V[x]**7 for x in range(1,8))
 coeffs={k:Fraction(v,15**power)for k,v,power in [('deterministic_p4',det,4),('joint_ml_p4',JV['joint_ml_four_fault_malignant'],4),('union3_postselected_p4',JV['identical_signature_unavoidable_four_faults'],4),('strict_postselected_p7',strict,7)]}
 comparator=dict(scaled_by_15_column_signatures=dict(V),coefficient_exact={k:str(v)for k,v in coeffs.items()},coefficient_float={k:float(v)for k,v in coeffs.items()},joint_reduction_fraction=JV['joint_ml_reduction_fraction'],uniform_location_model='independent equal p at each of 138 locations, uniform nonidentity gate Pauli')
 return dict(locations_per_column=len(L),online_locations=len(L)*23,location_types=dict(Counter(g[0]for g in GATES)),local_faults_per_column=sum(W.values()),local_single_signatures=dict(W),single_location_signatures=[dict(l)for l in L],total_distinct_location_faults_by_order=total,strict_accepted_by_order=accepted,strict_accepted_malignant=[0]*7+[bad7],deterministic_minimum_malignant_order=4,deterministic_four_fault_malignant=bad4,deterministic_four_fault_malignant_fraction=bad4/total[4],deterministic_four_fault_logical_signatures=dict(det_signature),strict_seven_fault_logical_signatures=strict_signature,heptads=len(heptads),steiner_four_subsets=len(blocksets),joint_decoder=J,equal_location_depolarizing_leading=comparator)

def joint4(W,heptads,baseline):
 # Syndrome triples with >=4 distinct decoded sites and a bad 4-column
 # explanation determine one unique heptad. Enumerate one canonical heptad,
 # multiply by 253. Each candidate's weight is its physical fault multiplicity.
 groups={};identical=comb(23,4)*sum(W[x]**4 for x in range(1,8));all_local_bad=0
 for F in combinations(range(7),4):
  fmask=sum(1<<i for i in F);c=127^fmask
  for ds in product(range(1,8),repeat=4):
   logical=ds[0]&ds[1]&ds[2]&ds[3]
   if not logical or len(set(ds))==1:continue
   words=tuple(c if logical>>k&1 else sum(1<<i for i,d in zip(F,ds)if d>>k&1)for k in range(3))
   assert (words[0]|words[1]|words[2]).bit_count()>=4
   w=mathprod(W[d]for d in ds);all_local_bad+=w
   if words not in groups:groups[words]=Counter()
   groups[words][logical]+=w
 assert identical+heptads*all_local_bad==baseline
 # Good candidate is uniquely the three ordinary corrections if union=4.
 ml_local=good_count=unique=amb=changed=0;group_sizes=Counter()
 for words,D in groups.items():
  union=words[0]|words[1]|words[2];w=union.bit_count()
  if w==4:
   g=mathprod(W[sum(((words[k]>>i)&1)<<k for k in range(3))]for i in range(7)if union>>i&1)
   D[0]+=g;good_count+=1
  if len(D)==1:unique+=1
  else:amb+=1
  group_sizes[len(D)]+=1
  target=max(D.values());ml_local+=sum(D.values())-target
  if target>D.get(0,0):changed+=1
 ml=identical+heptads*ml_local
 # A stricter union<=3 accept rule retains every <=3 online fault and
 # rejects all mixed leading bad patterns; its accepted 4-fault failures
 # are exactly the indistinguishable identical-signature cases.
 return dict(identical_signature_unavoidable_four_faults=identical,per_heptad_mixed_syndrome_groups=len(groups),per_heptad_groups_with_good_candidate=good_count,per_heptad_uniquely_recoverable_groups=unique,per_heptad_ambiguous_groups=amb,per_heptad_group_size_histogram=dict(group_sizes),per_heptad_changed_decision_groups=changed,joint_ml_four_fault_malignant=ml,joint_ml_reduction_fraction=1-ml/baseline,union3_postselected_four_fault_malignant=identical,union3_reduction_fraction=1-identical/baseline)

def mathprod(xs):
 p=1
 for x in xs:p*=x
 return p

if __name__=='__main__':
 C,G,basis,dec,hist,examples=golay();print(json.dumps(dict(golay_decoder_residual_histogram=hist,golay_examples=examples,gate=gate_matrix(),faults=fault_census(C,G)),indent=2,sort_keys=True))
