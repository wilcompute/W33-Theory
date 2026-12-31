"""Cross-prime resource alternative: isolated transduction, CSS Bell verification, magic distillation."""
from itertools import product, combinations
from collections import Counter,defaultdict
from math import comb,sqrt,cos,sin,pi
import json, numpy as np

def xor(xs):
 v=0
 for x in xs:v^=x
 return v

def span(rows):return {xor(r for i,r in enumerate(rows)if k>>i&1)for k in range(1<<len(rows))}
def syndrome(x,rows):return sum(((x&r).bit_count()%2)<<i for i,r in enumerate(rows))
def css_bell(bare):
 G=[sum(1<<j for j in range(7)if ((j+1)>>i)&1)for i in range(3)]
 if bare:return 8,[g<<1 for g in G]+[255]
 return 14,G+[g<<7 for g in G]+[(1<<14)-1]

def systematic(rows,n):
 a=rows[:];p=[];k=0
 for j in range(n):
  r=next((i for i in range(k,len(a))if a[i]>>j&1),None)
  if r is None:continue
  a[k],a[r]=a[r],a[k]
  for i in range(len(a)):
   if i!=k and a[i]>>j&1:a[i]^=a[k]
  p.append(j);k+=1
  if k==len(a):break
 assert span(a)==span(rows)
 return a,p

def resource(bare):
 n,rows=css_bell(bare);C=span(rows);m=len(rows);mask=(1<<n)-1
 assert all(syndrome(c,rows)==0 for c in C) and len(C)==1<<m and n==2*m
 a,p=systematic(rows,n)
 # Four copies: R(candidate), V(X verifier), W(Z verifier), T(X pre-verifier of W).
 # Prep from 0 and H pivots; sequence CNOT pivot to each systematic target.
 circuit=[]
 for b in range(4):
  for j in range(n):circuit.append(('I',b*n+j,-1)) # preparation faults after ideal |0>
  for j in p:circuit.append(('H',b*n+j,-1))
  for r,j in zip(a,p):
   for k in range(n):
    if k not in p and r>>k&1:circuit.append(('C',b*n+j,b*n+k))
 # X check R->V; pre-X check W->T; final Z check W->R.
 for c,t in [(0,1),(2,3),(2,0)]:
  for j in range(n):circuit.append(('C',c*n+j,t*n+j))
  read=(t if (c,t)!=(2,0) else c)
  typ='MZ'if(c,t)!=(2,0)else'MX'
  for j in range(n):circuit.append((typ,read*n+j,-1))

 def propagate(x,z,gate):
  op,j,k=gate
  if op=='H':
   if ((x^z)>>j)&1:x^=1<<j;z^=1<<j
  elif op=='C':
   if x>>j&1:x^=1<<k
   if z>>k&1:z^=1<<j
  return x,z
 def sig(x,z,t):
  for g in circuit[t+1:]:x,z=propagate(x,z,g)
  # Measurement fault simply flips its classical record. No later operations
  # touch that measured block, so represent by a terminal Pauli mask.
  check=syndrome((x>>n)&mask,rows)|(syndrome((x>>(3*n))&mask,rows)<<m)|(syndrome((z>>(2*n))&mask,rows)<<(2*m))
  residual=syndrome(x&mask,rows)|(syndrome(z&mask,rows)<<m)
  return check,residual
 L=[]
 for t,g in enumerate(circuit):
  op,i,j=g;out=Counter()
  if op.startswith('M'):
   out[sig((1<<i)if op=='MZ'else 0,(1<<i)if op=='MX'else 0,t)]+=1
  else:
   ids=[i,j]if op=='C'else[i]
   for pp in product(range(4),repeat=len(ids)):
    if not any(pp):continue
    x=sum((1<<k)for k,v in zip(ids,pp)if v&1);z=sum((1<<k)for k,v in zip(ids,pp)if v&2)
    out[sig(x,z,t)]+=1
  L.append(out)
 correct={0}
 for j in range(n):
  for x,z in [(1<<j,0),(0,1<<j),(1<<j,1<<j)]:correct.add(syndrome(x,rows)|(syndrome(z,rows)<<m))
 total=sum(L,Counter());N=sum(total.values());singleacc=sum(w for (s,r),w in total.items()if s==0);singlebad=sum(w for(s,r),w in total.items()if s==0 and r not in correct)
 assert singlebad==0
 bare_uncorrectable=0
 if bare:
  bare_set={syndrome(x,rows)|(syndrome(z,rows)<<m)for x,z in [(1,0),(0,1),(1,1)]}
  bare_uncorrectable=sum(w for(s,r),w in total.items()if s==0 and r in bare_set)
 # Pair acceptance requires equal verifier syndrome, and XOR residual.
 by=defaultdict(Counter)
 for (s,r),w in total.items():by[s][r]+=w
 orda=ordb=0
 for Cnt in by.values():
  orda+=sum(Cnt.values())**2
  ordb+=sum(a*b for r,a in Cnt.items()for t,b in Cnt.items()if r^t not in correct)
 for d in L:
  for (s,r),a in d.items():
   for (t,u),b in d.items():
    if s==t:orda-=a*b;ordb-=a*b*(r^u not in correct)
 npair=(N*N-sum(sum(d.values())**2 for d in L))//2
 assert orda%2==ordb%2==0
 # Three-fault acceptance via XOR convolution of aggregate signatures.
 # Remove all repeated locations using inclusion-exclusion. For full triples
 # this is A^3 -3*A*sum_i L_i^2 +2*sum_i L_i^3, exact integer convolution.
 def evalthird(s,r):
  Cnt=by.get(s,{})
  return sum(Cnt.values()),sum(a for t,a in Cnt.items()if r^t not in correct)
 # Compress ordered pair signatures to reduce lookup overhead.
 pair=Counter()
 items=list(total.items())
 for (s,r),a in items:
  for (t,u),b in items:pair[(s^t,r^u)]+=a*b
 ta=tb=0
 for (s,r),w in pair.items():
  x,y=evalthird(s,r);ta+=w*x;tb+=w*y
 for d in L:
  dp=Counter()
  for (s,r),a in d.items():
   for (t,u),b in d.items():dp[(s^t,r^u)]+=a*b
  for (s,r),w in dp.items():
   x,y=evalthird(s,r);ta-=3*w*x;tb-=3*w*y
   x=sum(a for (t,u),a in d.items()if t==s);y=sum(a for(t,u),a in d.items()if t==s and r^u not in correct);ta+=2*w*x;tb+=2*w*y
 assert ta%6==tb%6==0
 n3=(N**3-3*N*sum(sum(d.values())**2 for d in L)+2*sum(sum(d.values())**3 for d in L))//6
 return dict(n=n,resource_qubits=4*n,stabilizer_min_weight=min(c.bit_count()for c in C if c),locations=len(L),gate_counts=dict(Counter(g[0]for g in circuit)),single_faults=N,single_accepted=singleacc,single_accepted_not_single_site=singlebad,single_accepted_bare_interface_errors=bare_uncorrectable,pair_cases=npair,pair_accepted=orda//2,pair_accepted_not_single_site=ordb//2,triple_cases=n3,triple_accepted=ta//6,triple_accepted_not_single_site=tb//6,distinct_fault_signatures=len(total),correctable_resource_state_cosets=len(correct))

def distill():
 # Relative angle of |A_7>=diag(w,w^-1)|+>. Clifford align x,y signs
 # and twirl by the Clifford (X+Y)/sqrt(2) to standard |T> axis.
 angles=[dict(exponent=m,bloch=[cos(4*pi*m/7),-sin(4*pi*m/7),0.],twirled_error=(1-(abs(cos(4*pi*m/7))+abs(sin(4*pi*m/7)))/sqrt(2))/2)for m in range(1,4)]
 bloch=angles[2]['bloch'];contrast=(abs(bloch[0])+abs(bloch[1]))/sqrt(2);p=(1-contrast)/2
 assert abs(p-(1-cos(pi/28))/2)<1e-15
 # Actual 14-dimensional one-gate phase kickback, ancilla remains separable.
 omega=np.exp(2j*pi/7);X=np.roll(np.eye(7),1,axis=0);S=np.zeros((14,14),complex);S[:7,:7]=X;S[7:,7:]=X.T
 M=omega**(-3*np.arange(7))/np.sqrt(7);binary=np.array([1,1])/sqrt(2)
 expected=np.kron(np.array([omega**3,omega**-3])/sqrt(2),M)
 kickback_res=float(np.max(abs(S@np.kron(binary,M)-expected)));assert kickback_res<1e-14
 # Actual local Pauli fault maps after the single cross-species gate: marker
 # Pauli discarded, exactly qubit Pauli marginal. Independent prep channels
 # uniform nonidentity Weyls give attenuation factors below.
 pauli_counts=Counter((a,b)for a,b,c,d in product(range(2),range(2),range(7),range(7))if a or b or c or d)
 assert pauli_counts[(0,0)]==48 and all(pauli_counts[k]==49 for k in ((0,1),(1,0),(1,1)))
 # 15-to-1 classical acceptance: xor of labels of phase fault sites=0,
 # odd parity => logical output Z; exact complete mask enumerations.
 acc=Counter();bad=Counter();trip=[]
 for x in range(1<<15):
  ids=[i+1 for i in range(15)if x>>i&1];w=len(ids);s=xor(ids)
  if not s:
   acc[w]+=1
   if w%2:bad[w]+=1
   if w==3:trip.append(ids)
 assert bad[3]==35 and not bad[1] and not bad[2]
 def d(p):
  A=sum(c*p**w*(1-p)**(15-w)for w,c in acc.items());B=sum(c*p**w*(1-p)**(15-w)for w,c in bad.items());return A,B/A
 # nontrivial fixed point p_threshold between contraction and expansion.
 a,b=.05,.25
 for _ in range(80):
  t=(a+b)/2
  if d(t)[1]<t:a=t
  else:b=t
 threshold=(a+b)/2
 seq=[];cost=1.;e=p
 for level in range(4):
  A,out=d(e);cost*=15/A;seq.append(dict(level=level+1,input=e,acceptance=A,output=out,expected_raw_inputs=cost));e=out
  # equal probability e of an independent uniform nonidentity Pauli in each
 # ideal binary prep, septit prep, and joint gate; not a hardware threshold.
 a,b=0.,.2
 for _ in range(70):
  t=(a+b)/2;cp=contrast*(1-4*t/3)*(1-49*t/48)*(1-196*t/195)
  if (1-cp)/2<threshold:a=t
  else:b=t
 return dict(phase_exponent_candidates=angles,kickback_residual=kickback_res,hybrid_pauli_faults=sum(pauli_counts.values()),hybrid_fault_qubit_identity=pauli_counts[(0,0)],hybrid_fault_each_qubit_nonidentity=49,equal_three_location_raw_channel_threshold=(a+b)/2,bloch=bloch,twirled_phase_error=p,contrast=contrast,logical_threshold=threshold,extra_depolarization_threshold=1-(1-2*threshold)/contrast,accepted_masks_by_weight=dict(acc),malignant_masks_by_weight=dict(bad),all_masks=1<<15,triple_malignant=len(trip),triple_witness=trip[0],rounds=seq)

def odd_no_go():
 # Small exhaustive test of Fourier reasoning: all local support columns in
 # binary row-coordinate systems; invariance under nonzero X-stabilizer
 # coordinate implies all its Walsh coefficients vanish mod7.
 checked=0
 for n in range(1):
  # one logical bit and one stabilizer row; coefficient per column type
  # (stabilizer bit, logical bit) can take any residue mod 7. Enumerate all
  # types rather than redundant sites. Distance>=2 excludes type (0,1).
  for c in product(range(7),repeat=3):
   # sites with columns 00,10,11; 01 absent due distance.
   f=lambda s,l:(c[1]*s+c[2]*(s^l))%7
   if all(f(0,l)==f(1,l)for l in (0,1)):
    assert f(0,0)==f(0,1);checked+=1
 return dict(aggregate_coefficient_cases=7**3,invariant_cases=checked,exact_angle_field='Q(zeta_8) cannot contain zeta_7: phi(56)=24=phi(8)*phi(7)')

if __name__=='__main__':print(json.dumps(dict(raw_to_encoded_bell=resource(True),encoded_bell=resource(False),distillation=distill(),odd_transversal=odd_no_go()),indent=2,sort_keys=True))
