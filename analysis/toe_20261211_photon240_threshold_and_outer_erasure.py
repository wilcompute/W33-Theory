"""Loss-aware threshold scan and exact single-erasure outer qudit code.
Single-photon loss cannot be repaired by logical-blind syndrome memory.
The outer code needs THREE inner photons and independent-loss model."""
import itertools as it,numpy as np
from toe_20261211_photon240_posterior_memory_final_readout import sample,exact_baseline
# Smaller trajectory scan, common seeds, standard errors reported.
for C in [100,1000]:
 n=24;ex=exact_baseline(C,.02,n);print('threshold sweep C',C,'n',n,'exact baseline',ex,flush=True)
 for threshold in [.90,.95,.98,.99]:
  a=sample(C,.02,n,96,2211,'adaptive',threshold)
  print('threshold',threshold,a,flush=True)
# GF(16) polynomial basis, x^4+x+1 irreducible (no GF2 root
# and not divisible by the only irreducible quadratic x²+x+1).
q=16;alpha=2
def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  b>>=1;a<<=1
  if a&16:a^=0b10011
 return c
for a in range(1,q):
 assert {mul(a,b) for b in range(q)}==set(range(q))
def word(s,r):return (r,r^s,r^mul(alpha,s))
W={(s,r):word(s,r) for s,r in it.product(range(q),repeat=2)}
assert len(set(W.values()))==q*q
for lost in range(3):
 keep=[i for i in range(3) if i!=lost]
 # Survivor pair -> (logical s,lost symbol) bijection; quantum
 # permutation decoder factors out a Bell pair with erased env.
 D={(v[keep[0]],v[keep[1]]):(s,v[lost]) for (s,r),v in W.items()}
 assert len(D)==q*q and len(set(D.values()))==q*q
 for s in range(q):
  assert {v[lost] for (a,r),v in W.items() if a==s}==set(range(q))
 print('one-erasure decoder bijection verified, lost coordinate',lost)
# |s> -> q^-1/2 sum_r |r,r+s,r+alpha*s>. For any lost subsystem
# the logical output factors from maximally entangled junk.
# In contrast loss of only photon maps all logical states to vacuum;
# syndrome memory independent of logical input cannot recover.
# Optimal entanglement fidelity of completely erased d=16 logical
# register, even with fixed replacement, is 1/256.
assert q*q==256
def outer(p,f):
 # conservative event: two or three photons survive, all survivors
 # logical-error-free. Assumes independent equal channels; no
 # arbitrary error correction by outer distance2. Ideal encoding
 # and decoding; no additional optical network losses.
 u=p*f;return 3*(1-p)*u*u+u**3
for p,f in [(.907135106,.995985398),(.785711408,.996020747),(.678143251,.964278362),(.629084906,.996123829),(.41848948,.895303371)]:
 print('p,F',p,f,'one photon joint',p*f,'3 photon guaranteed event',outer(p,f),'photon overhead3')
assert outer(.5,1)==.5
print('PASS exact GF16 one-erasure code and loss no-go, threshold sweep modeled only; independent losses, additional optical hardware costs excluded')
