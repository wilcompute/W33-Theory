"""Exact dyadic, unitary-failure activation RUS; concrete small orbit synthesis and mixed readout protection."""
import json,itertools as it,math,collections
import numpy as np
from fractions import Fraction as F
# order-three data permutation C on three ququarts; A=3G
def cyc(x):return ((x>>4)&3)|((x&15)<<2)
n=64; C=np.zeros((n,n),dtype=np.int64);I=np.eye(n,dtype=np.int64)
for j in range(n):C[cyc(j),j]=1
assert np.array_equal(C@C@C,I)
A=I-2*C-2*C.T
assert np.array_equal(A@A,9*I)
# 2-qubit flags (ZZ, XI,YI,ZX,ZY) mutually anti-commuting Hermitian
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]);J=np.eye(2,dtype=int)
P=[np.kron(a,b) for a,b in [(Z,Z),(X,J),(Y,J),(Z,X),(Z,Y)]]
for i,j in it.product(range(5),repeat=2):assert np.array_equal(P[i]@P[j]+P[j]@P[i],2*np.eye(4)*(i==j))
N=np.kron(P[0],A)+sum(np.kron(q,I)*v for q,v in zip(P[1:],(2,1,1,1)))
assert np.array_equal(N,N.conj().T) and np.array_equal(N@N,16*np.eye(4*n))
assert np.array_equal(N[:n,:n],A)
assert np.array_equal(N[n:2*n,:n],(1+1j)*I)
assert np.array_equal(N[2*n:3*n,:n],(2+1j)*I)
assert not np.any(N[3*n:,:n])
# General success a^2 9/2^(2k); explicit four squares by pair-sum dictionary for k=2..10
def squares4(v):
 ds={}
 for a in range(math.isqrt(v)+1):
  for b in range(a,math.isqrt(v-a*a)+1):ds[a*a+b*b]=(a,b)
 for s,ab in ds.items():
  if v-s in ds:return (*ab,*ds[v-s])
 raise AssertionError(v)
high=[]
for k in range(2,11):
 a=(1<<k)//3; rem=(1<<(2*k))-9*a*a
 vals=squares4(rem)
 assert sum(v*v for v in vals)==rem
 high.append(dict(k=k,a=a,flags_failure_coefficients=vals,success=str(F(9*a*a,1<<(2*k))),mean_attempts=str(F(1<<(2*k),9*a*a))))
# Mod7 one-binary-flag obstruction: sqrt2->±3, -1 nonsquare in F7.
# For integer coefficients a,b,c,d modulo7, if both specialized norms vanish,
# all four vanish (so numerator norm divisible49, not 7*power of2).
for a,b,c,d in it.product(range(7),repeat=4):
 if all(((a+t*b)**2+(c+t*d)**2)%7==0 for t in (3,-3)):
  assert (a,b,c,d)==(0,0,0,0)
# Orbit compression: four fixed points, 20 triples, 5-bit ID & two position bits.
orbits=[];seen=set()
for x in range(64):
 if x in seen:continue
 orbit=tuple(dict.fromkeys((x,cyc(x),cyc(cyc(x)))))
 orbits.append(orbit);seen.update(orbit)
assert collections.Counter(map(len,orbits))=={1:4,3:20}
# position 3 used for fixed orbits, with A_pos = 3G on triplet and -3 on fixed.
# C=1 gives G=-I, hence -3 on fixed.
Apos=np.zeros((4,4),dtype=np.int64)
Apos[:3,:3]=3*np.eye(3,dtype=int)-2*np.ones((3,3),dtype=int)
Apos[3,3]=-3
assert np.array_equal(Apos@Apos,9*np.eye(4))
# Explicit extended reversible permutation relabel on seven bits, input x with top bit 0.
mapping={}
for o,orb in enumerate(orbits):
 for r,x in enumerate(orb):
  mapping[x]=4*o+(r if len(orb)==3 else 3)
assert len(set(mapping.values()))==64
# Close each partial-injection path individually; any unused isolated node fixed.
mp=dict(mapping); destinations=set(mp.values())
for start in range(128):
 if start in destinations or start not in mp:continue
 end=start
 while end in mp:end=mp[end]
 mp[end]=start
for x in range(128):mp.setdefault(x,x)
perm=[mp[x] for x in range(128)]
assert sorted(perm)==list(range(128))
# Verify orbit embedding A acts exactly via position register Apos on all 4096 entries.
for i,j in it.product(range(64),repeat=2):
 a,b=mapping[i],mapping[j]
 assert A[i,j]==(Apos[a%4,b%4] if a//4==b//4 else 0)
# Exact dyadic synthesis of 32-dimensional realification of small (16D complex) flag+position unitary.
Np=np.kron(P[0],Apos)+sum(np.kron(q,np.eye(4,dtype=int))*v for q,v in zip(P[1:],(2,1,1,1)))
Re=Np.real.astype(np.int64);Im=Np.imag.astype(np.int64)
M0=np.block([[Re,-Im],[Im,Re]]).astype(object)
assert np.array_equal(M0.T@M0,16*np.eye(32,dtype=int))
H4=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],dtype=object)
M=M0.copy();k=2;ops=[];peak=k
def normalize():
 global M,k
 while k>0 and all(v%2==0 for v in M.ravel()):M//=2;k-=1
def sign(i):
 M[i,:]*=-1;ops.append(('sign',(i,)))
def swap(i,j):
 if i!=j:
  M[[i,j],:]=M[[j,i],:];ops.append(('swap',(i,j)))
def h4(ids):
 global M,k,peak
 v=H4@M[list(ids),:]
 M*=2
 M[list(ids),:]=v
 k+=1;peak=max(peak,k);normalize()
 ops.append(('h4',tuple(ids)))
# Reduce one column at a time. Odd entries occur in multiples of four because sum of squares =4^c.
for col in range(32):
 while True:
  # local denominator for current column
  row=M[:,col].copy();c=k
  while c and all(v%2==0 for v in row):row//=2;c-=1
  if c==0:break
  inds=[i for i in range(col,32) if row[i]%2]
  assert len(inds)%4==0 and inds
  for ii in range(0,len(inds),4):
   group=inds[ii:ii+4]
   for i in group:
    if row[i]%4==3:sign(i)
   h4(group)
 # current column ± one basis vector
 row=[i for i in range(32) if M[i,col]]
 assert len(row)==1 and abs(M[row[0],col])==1<<k
 if M[row[0],col]<0:sign(row[0])
 swap(row[0],col)
normalize()
assert k==0 and np.array_equal(M,np.eye(32,dtype=int))
# Reverse synthesis sequence exactly reconstitutes target dyadic realification.
for op,ids in ops[::-1]:
 if op=='sign':M[ids[0],:]*=-1
 elif op=='swap':i,j=ids;M[[i,j],:]=M[[j,i],:]
 else:
  v=H4@M[list(ids),:];M*=2;M[list(ids),:]=v;k+=1
 normalize()
assert k==2 and np.array_equal(M,M0)
counts=collections.Counter(op for op,_ in ops)
# reversible orbit permutation decomposition into arbitrary swaps (cycle length minus one).
done=set();orbit_swaps=0
for x in range(128):
 if x in done:continue
 c=0;y=x
 while y not in done:
  done.add(y);c+=1;y=perm[y]
 orbit_swaps+=max(0,c-1)
# Crude explicit T upper count using arbitrary row swap via Gray path on q bits (2q-1)
# C^(q-1)X with clean work <=2(q-1)-3 Toffolis, 7 T each.
def swap_T(q):return (2*q-1)*(2*(q-1)-3)*7
def sign_T(q):return (2*(q-1)-3)*7
# H4 conjugate four selected rows to a subcube using <=4 arbitrary transpositions
# then apply two H gates each controlled by 3 other bits (2 T for Ry conjugation + 3 Toffolis).
Tbound=counts['swap']*swap_T(5)+counts['sign']*sign_T(5)+counts['h4']*(8*swap_T(5)+2*(2+21))+2*orbit_swaps*swap_T(7)
# Mixed syndrome: true RUS flag is ordinary binary logical measurement, Steane bit readout corrects one incorrect physical bit in each lane.
# For all 4 possible flag outcomes incl invalid 11, all encoded readouts and one bad bit per lane.
rows=[sum(((i>>j)&1)<<(i-1) for i in range(1,8)) for j in range(3)]
D={0}
for r in rows:D|={x^r for x in tuple(D)}
def synd(x):
 s=0
 for i in range(7):
  if x>>i&1:s^=i+1
 return s
def decode(x):
 sy=synd(x); y=x^(1<<(sy-1) if sy else 0)
 assert y in D or (y^127) in D
 return int(y not in D)
readout=0
for a,b,u,v,e,f in it.product(range(2),range(2),D,D,range(8),range(8)):
 assert decode(u^(127 if a else 0)^(0 if e==7 else 1<<e))==a
 assert decode(v^(127 if b else 0)^(0 if f==7 else 1<<f))==b
 readout+=1
# Three flag bits separate success from the incoming |000> state.
Q=[np.kron(np.kron(a,b),c) for a,b,c in [(X,J,J),(Z,X,J),(Z,Y,J),(Z,Z,X),(Z,Z,Y)]]
for i,j in it.product(range(5),repeat=2):
 assert np.array_equal(Q[i]@Q[j]+Q[j]@Q[i],2*np.eye(8)*(i==j))
N3=np.kron(Q[0],A)+sum(np.kron(q,I)*v for q,v in zip(Q[1:],(2,1,1,1)))
assert np.array_equal(N3,N3.conj().T) and np.array_equal(N3@N3,16*np.eye(8*n))
assert np.array_equal(N3[4*n:5*n,:n],A)
assert np.array_equal(N3[2*n:3*n,:n],(2+1j)*I)
assert np.array_equal(N3[n:2*n,:n],(1+1j)*I)
assert not np.any(N3[:n,:n])
# Rational sin/cos controls and coherent two-branch timing: success/failure operators exactly factor.
timing=[]
for c,s in [(1,0),(0,1),(3,4),(-3,4),(4,-3),(5,12),(8,15)]:
 d=math.isqrt(c*c+s*s);assert d*d==c*c+s*s
 # Global e^-iθ omitted. Integer numerator 4c I+i s N3 with denominator 4d.
 Mtime=4*c*np.eye(8*n,dtype=int)+1j*s*N3
 assert np.array_equal(Mtime.conj().T@Mtime,16*d*d*np.eye(8*n))
 assert np.array_equal(Mtime[4*n:5*n,:n],1j*s*A)
 assert np.array_equal(Mtime[:n,:n],4*c*I)
 assert np.array_equal(Mtime[2*n:3*n,:n],1j*s*(2+1j)*I)
 assert np.array_equal(Mtime[n:2*n,:n],1j*s*(1+1j)*I)
 timing.append(dict(cos=str(F(c,d)),sin=str(F(s,d)),success=str(F(9*s*s,16*d*d))))
# A mixed X/Z flag fault after nominal U: phase is invisible, shifts are not.
# Exact single physical cell fault on a Steane flag has at most one bit flip on readout.
# Verify every four-Pauli basis choice per measured lane (X,Y flip, I,Z no flip).
mixedcount=0
for flag in range(8):
 for words in it.product(D,repeat=3):
  for col in range(7):
   for pa in it.product(range(4),repeat=3):
    bits=[]
    for q,d,p in zip(range(3),words,pa):
     b=(flag>>q)&1;v=d^(127 if b else 0)^((1<<col) if p in (1,2) else 0)
     bits.append(decode(v))
    assert sum(v<<q for q,v in enumerate(bits))==flag
    mixedcount+=1
print(json.dumps(dict(activation_success="9/16",identity_failure_probabilities=["5/16","2/16"],mean_attempts="16/9",high_success_family=high,mod7_cases=7**4,orbits=collections.Counter(map(len,orbits)),compressed_position_flag_dimension=16,realification_dimension=32,exact_synthesis_ops=counts,peak_denominator_exponent=peak,orbit_permutation_swaps=orbit_swaps,conservative_T_bound_per_attempt=Tbound,decoded_both_flag_readout_cases=readout,timing_dilation_flag_bits=3,timing_success_formula="9/16 sin(theta)^2",exact_timing_samples=timing,mixed_three_flag_single_column_pauli_readout_cases=mixedcount,all_assertions_passed=True),indent=2))
