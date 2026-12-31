"""Concatenated distance-nine magic transmission, fourth-fault Bell verification."""
from itertools import combinations,product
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

# Actual 294-location T injection same online schedule as previous Golay
# packet. Offline strict injection can be used as Choi prep; online gate
# transmission uses just a Bell readout and a Clifford frame.
def signatures(magic):
 # A data, M magic, B Bell half. For online Choi transmission only A/B used.
 gates=([('C',0,1),('M',1,-1)]if magic else [])+[('C',0,2),('H',0,-1),('M',0,-1),('M',2,-1)]
 L=[]
 for t,(op,i,j) in enumerate(gates):
  ids=[i,j]if op=='C'else[i];l=Counter()
  opts=[(1,)]if op=='M'else [a for a in product(range(4),repeat=len(ids))if any(a)]
  for a in opts:
   x=sum(1<<k for k,v in zip(ids,a)if v&1);z=sum(1<<k for k,v in zip(ids,a)if v&2)
   for o,k,q in gates[t+1:]:
    if o=='C':
     if x>>k&1:x^=1<<q
     if z>>q&1:z^=1<<k
    elif o=='H' and (x^z)>>k&1:x^=1<<k;z^=1<<k
   d=(x&1)|(((x>>2)&1)<<1)|(((x>>1)&1)<<2);l[d]+=1
  L.append(l)
 return L

def circuit_count(C,magic):
 L=signatures(magic);W=sum(L,Counter());bits=3 if magic else 2;N=1<<bits;n=C['n'];bad=C['weight5_malignant'];logical=C['weight9_logical_supports']
 def det(W):return bad*sum((-1)**(s.bit_count()+1)*sum(c for x,c in W.items()if x&s==s)**5 for s in range(1,N))
 def strict(W):return logical*sum(W[x]**9 for x in range(1,N))
 def joint_herald(W):
  result=0;breakdown=[]
  for O in C['bad5_orbit_shared_support']:
   accepted=0;patterns=0
   for ds in product(range(1,N),repeat=5):
    if not (ds[0]&ds[1]&ds[2]&ds[3]&ds[4]):continue
    words=[sum(1<<i for i,x in enumerate(ds)if x>>k&1)for k in range(bits)]
    if any(all(w in A for w in words)for A in O['complement_subword_masks']):
     accepted+=mathprod(W[x]for x in ds);patterns+=1
   result+=O['multiplicity']*accepted;breakdown.append(dict(type=O['type'],accepted_signature_patterns=patterns,weighted_per_support=accepted))
  return result,breakdown
 V=Counter()
 for l in L:
  k=15//sum(l.values());assert k*sum(l.values())==15
  for x,c in l.items():V[x]+=k*c
 P=Counter({(0,0):1})
 for l in L:
  U=P.copy()
  for(f,x),a in P.items():
   for y,b in l.items():U[(f+1,x^y)]+=a*b
  P=U
 def power(a):
  c=[1]+[0]*9
  for _ in range(n):
   d=[0]*10
   for i,x in enumerate(c):
    for j,y in enumerate(a[:10-i]):d[i+j]+=x*y
   c=d
  return c
 total=power([sum(P[f,x]for x in range(N))for f in range(10)])
 # Strict syndrome accepts even stabilizer errors of lower weight; computing
 # all accepted masks would require additional enumerator. Only exact
 # leading malignant coefficient asserted here.
 joint,jointbreak=joint_herald(W);jointV,_=joint_herald(V)
 return dict(online_locations=n*len(L),joint_shared_support_heralded_five_fault_malignant=joint,joint_shared_support_breakdown=jointbreak,joint_shared_support_reduction=1-joint/det(W),equal_location_joint_shared_support_p5_float=float(Fraction(jointV,15**5)),equal_location_joint_shared_support_p5_coefficient=str(Fraction(jointV,15**5)),local_signature_weights=dict(W),total_fault_assignments_by_order=total,deterministic_minimum_malignant_order=5,deterministic_five_fault_malignant=det(W),strict_minimum_malignant_order=9,strict_nine_fault_malignant=strict(W),equal_location_det_p5_coefficient=str(Fraction(det(V),15**5)),equal_location_det_p5_float=float(Fraction(det(V),15**5)),equal_location_strict_p9_coefficient=str(Fraction(strict(V),15**9)),equal_location_strict_p9_float=float(Fraction(strict(V),15**9)))

def mathprod(xs):
 p=1
 for x in xs:p*=x
 return p

def choi_matrix():
 X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Tg=np.diag([1,np.exp(1j*np.pi/4)]);H=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
 B=np.eye(2).reshape(-1)/np.sqrt(2);R=np.kron(np.eye(2),Tg)@B
 CNOT=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
 K=(np.kron(H,np.eye(4))@np.kron(CNOT,np.eye(2))@np.kron(np.eye(2),R[:,None])).reshape(2,2,2,2);res=0.;corrs=[]
 for u,v in product(range(2),repeat=2):
  P=np.linalg.matrix_power(X,v)@np.linalg.matrix_power(Z,u);C=Tg@P.conj().T@Tg.conj().T
  res=max(res,float(np.max(abs(C@K[u,v]-Tg/2))))
  # All corrected matrix maps preserve Pauli under conjugation, hence Clifford.
  for Q in (X,Z):assert any(abs(np.vdot(Pa,C@Q@C.conj().T))/2>1-1e-12 for Pa in (X,Z,1j*X@Z))
  corrs.append([u,v])
 assert res<1e-12
 return dict(branches=4,residual=res,clifford_corrections_verified=4)

if __name__=='__main__':
 C=code();cats={}
 frozen={4:[(0,1)],10:[(0,2),(0,4),(0,7),(0,3),(0,6),(0,9),(0,3)],12:[(0,2),(0,3),(0,6),(0,10),(0,5),(0,8),(0,11),(0,4),(0,5)],18:[(0,2),(0,3),(0,5),(0,17),(0,4),(0,13),(0,10),(0,15),(0,5),(0,7),(0,8),(0,12),(0,17)]}
 for n in (4,10,12,18):
  S=Search(n);s=frozen[n];b=[(i,i+1)for i in range(n-1)]*T
  if '--search' in sys.argv:assert S.optimise()[0]==s
  assert S.test(s) and S.test(b)
  cats[str(n)]=cat_census(n,s);cats[str(n)]['repeated_path_checks']=len(b);cats[str(n)]['idle_gap_reachability_safe']=True
 # width8 is not required: concatenated stabilizers weight4/12, cross 10/18.
 for k in ('raw','full'):
  W=C[k+'_bell_weights'];C[k+'_verification']={'syndrome_rounds':4,'stabilizer_measurements':4*len(W),'cat_pair_checks':4*sum(cats[str(w)]['checks']for w in W),'cat_data_controlled_Paulis':4*sum(W),'cat_prep_CNOTs':4*sum(w-1 for w in W),'max_cat_width':max(W)}
 print(json.dumps(dict(code=C,cats=cats,offline_T_choi_preparation=circuit_count(C,True),online_choi_transmission=circuit_count(C,False),choi_gate=choi_matrix()),indent=2,sort_keys=True))
