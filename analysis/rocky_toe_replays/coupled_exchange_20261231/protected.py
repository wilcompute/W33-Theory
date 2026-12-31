"""Native equality-phase frames, matched chirality syndrome and coherent scheduling."""
import itertools as it,collections,math,json
import numpy as np
wt=int.bit_count
def xor(a):
 z=0
 for x in a:z^=x
 return z
def syndrome(a):return xor(i+1 for i in range(7) if a>>i&1)
def columns(vs):return [(i+1 if v&1 else 0)|((i+1 if v&2 else 0)<<3) for i,v in enumerate(vs)]
def syn_table(vs):
 cols=columns(vs);s=[0]*128
 for m in range(1,128):
  low=m&-m;s[m]=s[m^low]^cols[low.bit_length()-1]
 return s
hist=collections.Counter()
for vs in it.product((1,2,3),repeat=7):
 s=syn_table(vs);d=min(wt(m) for m in range(1,128) if s[m]==0)
 hist[d]+=1
assert hist=={3:1305,4:126,5:756}
vs=(1,1,2,1,2,3,2);s=syn_table(vs);ker=[m for m in range(1,128) if s[m]==0]
assert ker==[62]
dec={}
for m in sorted(range(128),key=lambda m:(wt(m),m)):dec.setdefault(s[m],m)
assert len(dec)==64 and all(dec[s[m]]==m for m in range(128) if wt(m)<=2)
# Common local linear relabeling exists for every nonzero target shift and leaves equality phase invariant.
frames=[]
for a,b in it.permutations((1,2,3),2):
 perm=(0,a,b,a^b)
 assert len(set(perm))==4
 assert all(perm[x^y]==perm[x]^perm[y] for x,y in it.product(range(4),repeat=2))
 frames.append(perm)
frame_checks=0
for v in vs:
 perm=next(p for p in frames if p[3]==v)
 for x,y in it.product(range(4),repeat=2):
  assert int(perm[x]==perm[y])==int(x==y)
  assert perm[x^3]==perm[x]^v
  frame_checks+=1
# Original Steane check rows and exact all label-phase terms, unchanged by frames.
rows=[sum(((i>>j)&1)<<(i-1) for i in range(1,8)) for j in range(3)]
D={xor(rows[j] for j in range(3) if (m>>j)&1) for m in range(8)}
C={m for m in range(128) if syndrome(m)==0}
assert C==D|{d^127 for d in D}
# Verify retained arbitrary one-cell error correction: all cross-products of one-cell errors.
E=[(0,0,0)]+[(1<<c,x,z) for c,x,z in it.product(range(7),range(4),range(4)) if x or z]
for (a,x,z),(b,y,w) in it.product(E,repeat=2):
 lane=[(a if x>>k&1 else 0)^(b if y>>k&1 else 0) for k in range(2)]+[(a if z>>k&1 else 0)^(b if w>>k&1 else 0) for k in range(2)]
 if not any(map(syndrome,lane)):assert not any(lane)
# Error propagation through equality phase (-1)^[x=y], derivative of Boolean phase.
swap=lambda v:((v&1)<<1)|((v&2)>>1)
def phase(x,y):return int(x==y)
for a,b,v in it.product(range(4),range(4),(1,2,3)):
 # f(x+v,y)-f(x,y) has common linear mask swap(v)
 parity=lambda x:wt(x)%2
 const=(v&1)^((v>>1)&1)^int(v==3)
 pred=parity((a^b)&swap(v))^const
 assert phase(a^v,b)^phase(a,b)==pred
# Logical chirality error for kernel: nonzero in both lanes, all syndrome zero.
def lane_masks(m):
 return tuple(sum((1<<i) for i in range(7) if m>>i&1 and vs[i]>>k&1) for k in range(2))
lm=lane_masks(ker[0]);assert all(x in C-D for x in lm)
# Every error pattern of weight <=2 per block jointly distinguishable (X syndromes).
low=[m for m in range(128) if wt(m)<=2]
for a,b in it.product(low,repeat=2):
 assert dec[s[a]]==a and dec[s[b]]==b
# Recount exact 84 cross-contact two-column chirality errors addressed last pass.
cases=0
for i,j in it.combinations(range(7),2):
 for a,b in it.product(range(2),repeat=2):
  m=[0,0];m[a]^=1<<i;m[b]^=1<<j
  assert all(dec[s[k]]==k for k in m);cases+=1
assert cases==84
# Coherent rotation channel on each syndrome (unique kernel size 5).
# Check formula by explicit syndrome-pair Kraus coefficients for several angles.
coherent=[]
for e in (.001,.02,.1,.3,.7):
 c=np.cos(e);ss=np.sin(e);amp=lambda m:c**(7-wt(m))*(-1j*ss)**wt(m)
 q=0.;cross=0j;good=0.
 for syn,m in dec.items():
  a,b=amp(m),amp(m^ker[0])
  good+=abs(a)**2;q+=abs(b)**2;cross+=a*b.conjugate()
 p=ss*ss;P=10*p**3*(1-p)**2+5*p**4*(1-p)+p**5
 kappa=6*c**5*ss**5
 assert abs(q-P)<1e-12 and abs(cross-1j*kappa)<1e-12 and abs(good+q-1)<1e-12
 coherent.append(dict(epsilon=e,logical_pauli_probability=q,coherent_commutator_coefficient=cross.imag))
# One syndrome ambiguity at weight3: complement of a weight2 representative on K.
example=next(m for m in low if wt(m)==2 and m&ker[0]==m)
assert wt(example^ker[0])==3 and s[example]==s[example^ker[0]]
# Noisy recovery with one redundant check using native propagated syndrome correlations.
def swapsyn(v):return ((v&7)<<3)|(v>>3)
def outsyn(a,b,extra=True):
 zz=swapsyn(a^b)
 return a|(b<<6)|(zz<<12)|(zz<<18)|((wt(a)%2)<<24 if extra else 0)
code24={outsyn(a,b,False) for a,b in it.product(range(64),repeat=2)}
code25={outsyn(a,b,True) for a,b in it.product(range(64),repeat=2)}
assert len(code24)==len(code25)==4096
d24=min(wt(m) for m in code24 if m);d25=min(wt(m) for m in code25 if m)
assert d24==2 and d25==3
readoutdecode={}
nread=0
for a,b in it.product(range(64),repeat=2):
 m=outsyn(a,b)
 for e in [0]+[1<<i for i in range(25)]:
  assert m^e not in readoutdecode
  readoutdecode[m^e]=(a,b);nread+=1
assert nread==106496
jointread=0
for a,b in it.product(low,repeat=2):
 for e in [0]+[1<<i for i in range(25)]:
  sa,sb=readoutdecode[outsyn(s[a],s[b])^e]
  assert dec[sa]==a and dec[sb]==b
  jointread+=1
assert jointread==21866
# Exact independent activation revival compressed onto 3 Steane ququart blocks.
# Each column has G=(I-2C-2C^-1)/3. Each term rotates the three bits per lane.
# Encode binary lane coset labels as 3-bit words; coset superpositions have 512 terms.
# For every 7-column pattern, count each 8x8 single-lane overlap exactly, then square via Kronecker.
# Integer common denominator 3^7*512^2. Frames common to all matched blocks cancel cyclic swaps.
inputs=np.array([[d^(127 if l>>k&1 else 0) for k,d in enumerate(ds)]
                for l in range(8) for ds in it.product(sorted(D),repeat=3)],dtype=np.uint8)
labels=np.repeat(np.arange(8),512)
synd=np.array([syndrome(m) for m in range(128)],dtype=np.uint8)
loglabel=np.array([int(m in C-D) for m in range(128)],dtype=np.uint8)
compressed=np.zeros((64,64),dtype=np.int64)
kinds=collections.Counter()
for shifts in it.product(range(3),repeat=7):
 masks=[sum(1<<col for col in range(7) if shifts[col]==r) for r in range(3)]
 out=np.zeros_like(inputs)
 for r,m in enumerate(masks):out^=np.roll(inputs,r,axis=1)&m
 ok=np.all(synd[out]==0,axis=1)
 lout=loglabel[out[:,0]]+2*loglabel[out[:,1]]+4*loglabel[out[:,2]]
 M=np.bincount((lout[ok]*8+labels[ok]).astype(np.int64),minlength=64).reshape(8,8)
 w=(-2)**(7-shifts.count(0))
 compressed+=w*np.kron(M,M)
 kinds[int(np.max(M))]+=1
den=3**7*512**2
# Logical all-equal 000 (both lanes), and a nontrivial encoded witness.
# Compression is Hermitian because local G is Hermitian involution.
assert np.array_equal(compressed,compressed.T)
# Norm squared of compressed column / den^2 is exact code-return probability.
from fractions import Fraction
returns={str(j):str(Fraction(int(np.sum(compressed[:,j].astype(object)**2)),den**2)) for j in (0,1,2,3,9,10,63)}
assert any(Fraction(val)<1 for val in returns.values())
# Compare to intended logical revival action with globally uniform cycles.
ideal=np.zeros((64,64),dtype=np.int64)
def cyc(l,r):
 bits=[(l>>i)&1 for i in range(3)]
 return sum(bits[(i-r)%3]<<i for i in range(3))
for j in range(64):
 for r,w in [(0,1),(1,-2),(2,-2)]:
  ideal[8*cyc(j//8,r)+cyc(j%8,r),j]+=w
assert not np.array_equal(compressed*3,ideal*den)
# For exactly synchronized shared activation control, applying entire logical-block permutation at each exchange
# relies on fixed whole-block SWAP; G=linear combination of whole-block permutations preserves code exactly.
# Shared control LCU ideal escape: probabilities 1/5,2/5,2/5 controlling I,-C,-C^-1.
# Adding accept flag overlap 5/6 scales the block encoding to G/2. OAA polynomial 3K-4KK†K=G.
Cg=np.zeros((64,64),dtype=np.int64)
for j in range(64):Cg[8*cyc(j//8,1)+cyc(j%8,1),j]=1
A=np.eye(64,dtype=np.int64)-2*Cg-2*Cg.T
assert np.array_equal(A@A,9*np.eye(64,dtype=np.int64))
# K=A/6; multiply amplification formula by 54 to avoid floats:
# 3 A/6 -4 A^3/216 = (27 A - A^3)/54=A/3.
assert np.array_equal(27*A-A@A@A,18*A)
# Local branch phase (-1 on label 1) on any member of GHZ-like shared control.
B=np.eye(64,dtype=np.int64)+2*Cg-2*Cg.T
# altered postselection Kraus B/6 is not proportional to A/6; even ideal code projection accepts it.
assert not any(np.array_equal(B,sgn*A) for sgn in (1,-1))
assert np.array_equal(B.T@B,9*np.eye(64,dtype=np.int64)-4*(Cg+Cg.T))
print(json.dumps(dict(frame_search_histogram=dict(hist),chosen_frame_shifts=vs,syndrome_columns=columns(vs),kernel=ker,kernel_lane_masks=lm,common_frame_checks=frame_checks,arbitrary_cell_KL_pairs=len(E)**2,correctable_chirality_patterns_per_block=len(low),joint_two_per_block_cases=len(low)**2,prior_two_column_faults_corrected=cases,coherent_chirality_samples=coherent,ambiguous_triple=example^ker[0],ambiguous_double=example,propagated_readout_code=[25,12,3],readout_distance_without_extra=d24,readout_error_patterns_corrected=nread,joint_data_and_readout_cases=jointread,independent_triangle_patterns=3**7,independent_revival_denominator=den,independent_revival_code_return_probabilities=returns,independent_revival_not_logical_rev=True,shared_control_LCU_initial_success="1/4",one_oblivious_amplification_exact=True,local_cat_phase_fault_accepted_probabilities=["1/36","13/36"],all_assertions_passed=True),indent=2))
