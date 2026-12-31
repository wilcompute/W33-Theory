"""Direct encoded T-Choi assembly, four-word fault census, verified zero resource."""
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
from math import comb
from fractions import Fraction
import random,json,sys,numpy as np

T=4

def xor(xs):
 y=0
 for x in xs:y^=x
 return y

def rank(rows):
 b={}
 for r in rows:
  while r:
   p=r.bit_length()-1
   if p in b:r^=b[p]
   else:b[p]=r;break
 return len(b)

def span(rows):return {xor(r for i,r in enumerate(rows)if k>>i&1)for k in range(1<<len(rows))}

def code():
 H=[sum(1<<j for j in range(7)if ((j+1)>>i)&1)for i in range(3)]
 S=span(H);v=7;assert all(not ((v&r).bit_count()%2)for r in H) and v not in S
 # Logical weight-three lines of Fano plane. All inner logical words odd.
 L={s^v for s in S};assert Counter(x.bit_count()for x in L)=={3:7,7:1}
 def lift(x):return sum(v<<(7*j)for j in range(7)if x>>j&1)
 G=[r<<(7*j)for j in range(7)for r in H]+[lift(r)for r in H];V=lift(v);n=49
 assert rank(G)==24 and all(not ((a&b).bit_count()%2)for a in G+[V] for b in G)and V.bit_count()==9
 # Enumerate all <=4 syndrome representatives; permit stabilizer degeneracy,
 # but parity must be well defined (distance >=9 by concatenation argument).
 col=[sum(((r>>j)&1)<<i for i,r in enumerate(G))for j in range(n)]
 dec={};cnt=Counter();deg=0
 for k in range(5):
  for js in combinations(range(n),k):
   s=xor(col[j]for j in js);p=k%2
   if s in dec:assert dec[s]==p;deg+=1
   else:dec[s]=p;cnt[k]+=1
 bad5=0;known_even=known_odd=unknown=0;witness=None;supports=[]
 for js in combinations(range(n),5):
  s=xor(col[j]for j in js)
  if s not in dec:unknown+=1
  elif dec[s]==1:known_odd+=1
  else:
   bad5+=1;known_even+=1
   if witness is None:witness=list(js)
   supports.append(sum(1<<j for j in js))
 assert bad5+known_odd+unknown==comb(n,5)
 # Enumerate every minimum logical support and independently derive bad5 as
 # a five-subset of one of these. Distances force 3 outer logical shares,
 # each with one of seven inner weight3 logical words, exactly 7^4 supports.
 L3=sorted(s for s in L if s.bit_count()==3);logicals=[]
 subset_count=Counter()
 for outer in L3:
  blocks=[j for j in range(7)if outer>>j&1]
  for inners in product(L3,repeat=3):
   w=sum(s<<(7*j)for j,s in zip(blocks,inners));assert w.bit_count()==9 and not any((w&r).bit_count()%2 for r in G)
   logicals.append(w)
   for J in combinations([i for i in range(n)if w>>i&1],5):subset_count[sum(1<<i for i in J)]+=1
 assert len(set(logicals))==2401 and set(supports)==set(subset_count)
 # A minimum logical support contains no nonzero stabilizer. Verify via
 # rank of restricted parity-check columns: nine sites, kernel dim one.
 for w in logicals:assert rank([col[j]for j in range(n)if w>>j&1])==8
 raw=[r<<1 for r in G]+[(V<<1)|1];full=G+[r<<49 for r in G]+[V|(V<<49)]
 for rows,m in [(raw,50),(full,98)]:assert rank(rows)==len(rows)==m//2 and all(not ((a&b).bit_count()%2)for a in rows for b in rows)
 # Projective automorphisms of each inner block and the outer Fano line
 # are transitive on each of the three bad-five partition types. Freeze
 # one support per type; all candidate shared <=4 corrections to its
 # all-five word are exactly complements in the minimum logical supports.
 types=Counter();canonical={}
 for F in supports:
  typ=tuple(sorted(((F>>(7*j))&127).bit_count()for j in range(7)if ((F>>(7*j))&127)))
  types[typ]+=1;canonical.setdefault(typ,F)
 orbit=[]
 for typ,F in sorted(canonical.items()):
  ids=[j for j in range(n)if F>>j&1];fsy=[xor(col[j]for i,j in enumerate(ids)if x>>i&1)for x in range(32)]
  allowed=[]
  for Lw in logicals:
   if F&Lw!=F:continue
   Q=Lw^F;qids=[j for j in range(n)if Q>>j&1];qsy={xor(col[j]for i,j in enumerate(qids)if x>>i&1)for x in range(16)}
   allowed.append([x for x,s in enumerate(fsy)if s in qsy])
  assert len(allowed)==subset_count[F]
  orbit.append(dict(type=typ,multiplicity=types[typ],canonical=ids,complement_subword_masks=allowed))
 assert types=={(2,3):6174,(1,1,3):7203,(1,2,2):64827}
 return dict(n=n,k=1,d=9,bad5_orbit_shared_support=orbit,generator_masks=G,logical_mask=V,syndrome_table_size=len(dec),new_syndromes_by_weight=dict(cnt),degenerate_low_weight_patterns=deg,total_weight5=comb(n,5),weight5_known_odd=known_odd,weight5_new_syndrome=unknown,weight5_malignant=bad5,weight5_witness=witness,weight9_logical_supports=len(logicals),weight5_logical_cover_multiplicity=dict(Counter(subset_count.values())),raw_bell_masks=raw,full_bell_masks=full,raw_bell_weights=[r.bit_count()for r in raw]*2,full_bell_weights=[r.bit_count()for r in full]*2)

# Cat fanout pivot0 plus parity checks with fresh ancilla, same model as prior
# packet, extended to four faults. X-mask reachability plus independent exact
# full Pauli propagation and location-constrained XOR convolution.
def prep_locs(n):
 L=[]
 for i in range(n):L.append(Counter({0:1,((1<<n)-1 if i==0 else 1<<i):2}))
 for j in range(1,n):
  a=1|sum(1<<k for k in range(j+1,n));b=1<<j;L.append(Counter({0:3,a:4,b:4,a^b:4}))
 return L

def check_template():
 L=[Counter({(0,0):1,(0,1):2}),Counter({(0,0):3,(1,0):4,(0,1):4,(1,1):4}),Counter({(0,0):3,(2,0):4,(0,1):4,(2,1):4}),Counter({(0,1):1})]
 S=Counter({(0,0,0):1})
 for C in L:
  U=S.copy()
  for (f,x,p),a in S.items():
   if f==T:continue
   for(y,q),b in C.items():U[(f+1,x^y,p^q)]+=a*b
  S=U
 return S
TEMPLATE=check_template()
class Search:
 def __init__(self,n):
  self.n=n;N=1<<n;self.N=N;self.full=(1<<N)-1
  self.bits=[(self.full//((1<<(1<<i))+1))<<(1<<i)for i in range(n)]
  self.good=[]
  for f in range(T+1):
   good=set()
   for k in range(f+1):
    for S in combinations(range(n),k):
     x=sum(1<<i for i in S);good.add(x);good.add((N-1)^x)
   self.good.append(sum(1<<x for x in good))
  B=[{0}]+[set()for _ in range(T)]
  for L in prep_locs(n):
   for f in range(T,0,-1):B[f].update(x^y for x in B[f-1]for y in L)
  self.start=[sum(1<<x for x in C)for C in B]
 def perm(self,a,i):
  m=self.bits[i];d=1<<i;return ((a&m)>>d)|((a&(self.full^m))<<d)
 def test(self,seq,idles=True):
  def close(B):
   if not idles:return B
   B=B[:]
   for k in range(T):
    for i in range(self.n):B[k+1]|=self.perm(B[k],i)
   return B
  B=close(self.start)
  for i,j in seq:
   pm=self.bits[i]^self.bits[j];D=[0]*(T+1)
   for(f,d,p),_ in TEMPLATE.items():
    filter=pm if p else self.full^pm
    for k in range(T+1-f):
     x=B[k]&filter
     if d&1:x=self.perm(x,i)
     if d&2:x=self.perm(x,j)
     D[k+f]|=x
   B=close(D)
  return all(not (B[f]&(self.full^self.good[f]))for f in range(T+1))
 def optimise(self):
  n=self.n;rng=random.Random(731+n);tree=[(0,i)for i in range(1,n)];base=[(i,i+1)for i in range(n-1)]*T
  assert self.test(base)
  best=base
  # Greedy deletions from fanout-star repeated checks, seeded. For width18,
  # only one attempt to cap runtime, still exact certification.
  for tr in [tree,[(i,i+1)for i in range(n-1)]] if n<18 else [tree]:
   seq=tr*T;assert self.test(seq);idx=list(range(len(seq)));rng.shuffle(idx);tag=list(enumerate(seq))
   for k in idx:
    trial=[a for a in tag if a[0]!=k]
    if self.test([a[1]for a in trial]):tag=trial
   out=[a[1]for a in tag]
   if len(out)<len(best):best=out
  assert self.test(best)
  return best,base

def cat_census(n,seq):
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
 A=sum(L,Counter());B=Counter();C=Counter();D=Counter()
 def conv(P,Q):
  out=Counter()
  for(s,x),a in P.items():
   for(t,y),b in Q.items():out[(s^t,x^y)]+=a*b
  return out
 def accept(P,Q):
  by=defaultdict(list)
  for(s,x),a in Q.items():by[s].append((x,a))
  out=Counter()
  for(s,x),a in P.items():
   for y,b in by[s]:out[x^y]+=a*b
  return out
 def add(P,Q,k):
  for x,a in Q.items():P[x]+=k*a
 for l in L:
  ll=conv(l,l);lll=conv(ll,l);B.update(ll);C.update(lll);D.update(conv(lll,l))
 AA=conv(A,A)
 S=[Counter({0:1}),Counter({x:a for(s,x),a in A.items()if s==0}),Counter({x:a for(s,x),a in AA.items()if s==0}),accept(AA,A),accept(AA,AA)]
 add(S[2],Counter({x:a for(s,x),a in B.items()if s==0}),-1)
 add(S[3],accept(B,A),-3);add(S[3],Counter({x:a for(s,x),a in C.items()if s==0}),2)
 # Distinct-location fourth ordered: A^4-6A²B+3B²+8AC-6D.
 add(S[4],accept(AA,B),-6);add(S[4],accept(B,B),3);add(S[4],accept(A,C),8);add(S[4],Counter({x:a for(s,x),a in D.items()if s==0}),-6)
 fact=[1,1,2,6,24];acc=[];bad=[];mx=[]
 for f,Q in enumerate(S):
  assert all(a>=0 and a%fact[f]==0 for a in Q.values())
  acc.append(sum(Q.values())//fact[f]);bad.append(sum(a for x,a in Q.items()if min(x.bit_count(),n-x.bit_count())>f)//fact[f]);mx.append(max(min(x.bit_count(),n-x.bit_count())for x,a in Q.items()if a))
 assert bad==[0]*5
 total=[1,0,0,0,0]
 for l in L:
  a=sum(l.values())
  for f in range(T,0,-1):total[f]+=a*total[f-1]
 return dict(width=n,checks=len(seq),sequence=seq,locations=len(L),all_fault_cases=total,accepted=acc,bad=bad,max_spread=mx,distinct_single_signatures=len(A))


# Actual direct Choi assembly B(magic)->C(zero), then runtime Bell on A,B.
# Outcome columns u,v and actual output Pauli x,z retained jointly.
GATES=[('C',1,2),('C',0,1),('H',0,-1),('M',0,-1),('M',1,-1)]
def signatures():
 L=[]
 for t,(op,i,j) in enumerate(GATES):
  ids=[i,j]if op=='C'else[i];out=Counter()
  opts=[(1,)]if op=='M'else [a for a in product(range(4),repeat=len(ids))if any(a)]
  for a in opts:
   x=sum(1<<k for k,v in zip(ids,a)if v&1);z=sum(1<<k for k,v in zip(ids,a)if v&2)
   for o,k,q in GATES[t+1:]:
    if o=='C':
     if x>>k&1:x^=1<<q
     if z>>q&1:z^=1<<k
    elif o=='H' and (x^z)>>k&1:x^=1<<k;z^=1<<k
   d=(x&1)|(((x>>1)&1)<<1)|(((x>>2)&1)<<2)|(((z>>2)&1)<<3)
   out[d]+=1
  L.append(out)
 return L

def gate_matrix():
 X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Tg=np.diag([1,np.exp(1j*np.pi/4)]);H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
 CNOT=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
 magic=np.array([1,np.exp(1j*np.pi/4)])/np.sqrt(2);P=np.kron(np.eye(2),np.kron(magic,np.array([1,0]))[:,None]);K=(np.kron(H,np.eye(4))@np.kron(CNOT,np.eye(2))@np.kron(np.eye(2),CNOT)@P).reshape(2,2,2,2)
 res=0.;good=[];bad=[];gaps=[]
 for u,v in product(range(2),repeat=2):
  Pa=np.linalg.matrix_power(X,v)@np.linalg.matrix_power(Z,u);corr=Tg@Pa.conj().T@Tg.conj().T
  res=max(res,float(np.max(abs(corr@K[u,v]-Tg/2))))
  g=[]
  for d in range(16):
   du,dv,qx,qz=[(d>>k)&1 for k in range(4)]
   Pb=np.linalg.matrix_power(X,v^dv)@np.linalg.matrix_power(Z,u^du);C=Tg@Pb.conj().T@Tg.conj().T;Q=np.linalg.matrix_power(X,qx)@np.linalg.matrix_power(Z,qz)
   F=C@Q@K[u,v];overlap=abs(np.vdot(Tg,F))/np.sqrt(2*np.vdot(F,F).real)
   if abs(overlap-1)<1e-12:g.append(d)
   else:gaps.append(float(1-overlap))
  assert g==[0,9];good.append(g)
 assert res<1e-12
 return dict(branches=4,all_logical_fault_signatures_checked=64,max_gate_residual=res,harmless_logical_signatures=good[0],minimum_wrong_trace_overlap_deficit=min(gaps))

def mathprod(xs):
 p=1
 for x in xs:p*=x
 return p

def circuit_count(C):
 L=signatures();W=sum(L,Counter());assert sum(W.values())==35
 n=C['n'];bad=C['weight5_malignant'];logical=C['weight9_logical_supports']
 # Exact AND distribution for 5 active columns via zeta transform inversion.
 def and_hist(W,k):
  h=[0]*16
  for s in sorted(range(16),key=lambda s:-s.bit_count()):
   h[s]=sum(c for x,c in W.items()if x&s==s)**k-sum(h[t]for t in range(16)if t!=s and t&s==s)
  assert all(v>=0 for v in h) and sum(h)==sum(W.values())**k
  return h
 def result(W):
  A=and_hist(W,5)
  det=bad*sum(A[s]for s in range(16)if s not in (0,9));naive=bad*sum(A[1:]);cancel=bad*A[9]
  # Shared <=4 support heralding: min logical support restriction dimension
  # one, verified in previous code; only identical signatures can survive.
  joint=bad*sum(W[s]**5 for s in range(1,16)if s!=9)
  strict=logical*sum(W[s]**9 for s in range(1,16)if s!=9)
  return dict(det=det,naive=naive,cancellation=cancel,joint=joint,strict=strict,five_fault_logical_signature_counts={s:bad*A[s]for s in range(1,16)})
 R=result(W)
 # independent 16^5 AND enumeration (1,048,576 patterns) validates inversion.
 A=Counter()
 for ds in product(range(16),repeat=5):
  d=ds[0]&ds[1]&ds[2]&ds[3]&ds[4];A[d]+=mathprod(W[x]for x in ds)
 assert {s:bad*A[s]for s in range(1,16)}==R['five_fault_logical_signature_counts']
 V=Counter()
 for l in L:
  scale=15//sum(l.values());assert scale*sum(l.values())==15
  for s,c in l.items():V[s]+=scale*c
 Z=result(V);cs={k:Fraction(Z[k],15**(9 if k=='strict'else 5))for k in ['det','naive','cancellation','joint','strict']}
 # All distinct location assignments via per-column local polynomial.
 P=[1]+[0]*9
 for l in L:
  for k in range(9,0,-1):P[k]+=sum(l.values())*P[k-1]
 pol=[1]+[0]*9
 for _ in range(n):
  q=[0]*10
  for i,x in enumerate(pol):
   for j,y in enumerate(P[:10-i]):q[i+j]+=x*y
  pol=q
 return dict(locations=n*len(L),offline_CNOT_locations=n,online_locations=4*n,local_signatures=dict(W),location_signature_tables=[dict(l)for l in L],assignment_totals=pol,minimum_deterministic_malignant=5,minimum_strict_malignant=9,**R,equal_location_coefficients_exact={k:str(v)for k,v in cs.items()},equal_location_coefficients_float={k:float(v)for k,v in cs.items()},joint_shared_support_reduction=1-R['joint']/R['det'],logical_Z_cancellation_fraction=R['cancellation']/R['naive'])

def verified_choreography(C):
 # Offline code-syndrome extraction with fresh logical |+> target (X-error
 # check) and |0> control (Z-error check). Ideal ancilla preparations.
 # Physical faults inside the checks included. Accept four verifier words
 # per round iff their code syndrome is zero.
 def local(checks,rounds):
  gates=[('C',1,2)];anc=[]
  for _ in range(rounds):
   for kind,Ds in checks:
    a=3+len(anc);anc.append(a)
    if kind=='X':gates.extend([('C',D,a)for D in Ds]+[('M',a,-1)])
    else:gates.extend([('C',a,D)for D in Ds]+[('H',a,-1),('M',a,-1)])
  gates.extend([('C',0,1),('H',0,-1),('M',0,-1),('M',1,-1)])
  L=[]
  for t,(op,i,j) in enumerate(gates):
   ids=[i,j]if op=='C'else[i];out=Counter()
   opts=[(1,)]if op=='M'else[a for a in product(range(4),repeat=len(ids))if any(a)]
   for a in opts:
    x=sum(1<<k for k,v in zip(ids,a)if v&1);z=sum(1<<k for k,v in zip(ids,a)if v&2)
    for o,k,q in gates[t+1:]:
     if o=='C':
      if x>>k&1:x^=1<<q
      if z>>q&1:z^=1<<k
     elif o=='H' and (x^z)>>k&1:x^=1<<k;z^=1<<k
    d=(x&1)|(((x>>1)&1)<<1)|(((x>>2)&1)<<2)|(((z>>2)&1)<<3)
    flag=x>>3 # ancillary measurement shifts
    out[(flag,d)]+=1
   L.append(out)
  # On a five-column malignant F, all verifier words supported on F;
  # F lies within minimum logical support, so syndrome zero forces literal
  # zero shift word. Hence each single fault must have zero flag locally.
  W=Counter();V=Counter();rejected_scaled=0
  for l in L:
   scale=15//sum(l.values());assert scale*sum(l.values())==15
   for(f,x),a in l.items():
    if not f:W[x]+=a;V[x]+=scale*a
    else:rejected_scaled+=scale*a
  def coeff(W):
   A=[0]*16
   for s in sorted(range(16),key=lambda s:-s.bit_count()):A[s]=sum(c for x,c in W.items()if x&s==s)**5-sum(A[t]for t in range(16)if t!=s and t&s==s)
   return C['weight5_malignant']*sum(A[s]for s in range(16)if s not in (0,9))
  a=coeff(W);b=Fraction(coeff(V),15**5)
  return dict(checks=[[kind,list(Ds)]for kind,Ds in checks],rounds=rounds,total_locations=49*len(L),offline_resource_locations=49*(len(L)-4),ancilla_blocks=len(anc),first_order_offline_rejection_exact=str(Fraction(49*rejected_scaled,15)),first_order_offline_rejection_float=float(Fraction(49*rejected_scaled,15)),first_Choi_CNOT_zero_flag_faults=sum(a for(f,x),a in L[0].items()if not f),accepted_single_column_signatures=dict(W),leading_malignant_assignment_count=a,leading_equal_location_p5=str(b),leading_equal_location_p5_float=float(b))
 # If no faults, |+> as CNOT target and |0> as control are fixed, so logical
 # verifier readouts do not distinguish Choi logical branch. Check matrix.
 X=np.array([[0,1],[1,0]]);CNOT=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
 plus=np.array([1,1])/np.sqrt(2);zero=np.array([1,0]);assert np.max(abs(CNOT@np.kron(np.eye(2),plus[:,None])-np.kron(np.eye(2),plus[:,None])))<1e-14
 assert np.max(abs(CNOT@np.kron(zero[:,None],np.eye(2))-np.kron(zero[:,None],np.eye(2))))<1e-14
 cases=[local([(kind,(D,))for D,seq in zip((1,2),(b,c))for kind in seq],r)for r in (1,2)for b,c in product(('XZ','ZX'),repeat=2)]
 # all preparation CNOT Pauli faults are detected by complete checks
 assert all(x['first_Choi_CNOT_zero_flag_faults']==0 for x in cases)
 # Ideal code checks only: at leading 9, one constant nonzero two-block
 # Pauli signature on minimal support. Choi Pauli stabilizer ZB ZC only.
 ideal=14*C['weight9_logical_supports']
 # Search single/paired parity checks over the two Choi halves; shared target
 # |+> or control |0> does not reveal logical data even when coupled to both.
 # Full rank requires two independent block masks for each polarization.
 alphabet=[(k,d)for k in ('X','Z')for d in ((1,),(2,),(1,2))]
 allcases=[];full=[]
 for k in range(5):
  for checks in permutations(alphabet,k):
   R=local(checks,1);allcases.append(R)
   ranks=[rank([sum(1<<(D-1)for D in Ds)for kind,Ds in checks if kind==typ])for typ in ('X','Z')]
   R['polarization_ranks']=ranks
   if ranks==[2,2]:assert R['first_Choi_CNOT_zero_flag_faults']==0;full.append(R)
 def pareto(rows):
  ordered=sorted(rows,key=lambda r:(r['total_locations'],Fraction(r['leading_equal_location_p5'])));P=[];b=None
  for r in ordered:
   a=Fraction(r['leading_equal_location_p5'])
   if b is None or a<b:P.append(r);b=a
  return P
 return dict(pareto_all_checks=pareto(allcases),pareto_full_syndrome_checks=pareto(full),searched_partial_and_joint_schedules=len(allcases),searched_full_syndrome_schedules=len(full),perfect_check_offline_minimum_malignant_order=9,perfect_check_offline_nine_fault_malignant=ideal,perfect_check_equal_location_p9_coefficient=str(Fraction(ideal,15**9)),perfect_check_equal_location_p9_float=float(Fraction(ideal,15**9)),noisy_check_cases=cases)

if __name__=='__main__':
 C=code();cats={};frozen={4:[(0,1)],12:[(0,2),(0,3),(0,6),(0,10),(0,5),(0,8),(0,11),(0,4),(0,5)]}
 for n in (4,9,12):
  S=Search(n);s=frozen[n]if n in frozen else S.optimise()[0];assert S.test(s)
  cats[str(n)]=cat_census(n,s);cats[str(n)]['repeated_path_checks']=4*(n-1)
 W=[r.bit_count()for r in C['generator_masks']]*2+[C['logical_mask'].bit_count()]
 zero=dict(qubits=49,check_weights=dict(Counter(W)),syndrome_rounds=4,stabilizer_measurements=4*len(W),cat_pair_checks=4*sum(cats[str(w)]['checks']for w in W),cat_data_controlled_Paulis=4*sum(W),cat_prep_CNOTs=4*sum(w-1 for w in W),max_cat_width=max(W))
 print(json.dumps(dict(code=C,cats=cats,zero_resource=zero,gadget=circuit_count(C),gate=gate_matrix(),offline_verification=verified_choreography(C)),indent=2,sort_keys=True))
