"""Fault-level syndrome stopping and ideal 15-to-1 distillation control.
Uses prior circuit propagation certificate; not a full optical factory."""
import itertools as it,math
from collections import Counter
from fractions import Fraction as F
# Repeated full syndrome: <=2 faulty rounds (all other rounds are
# fault-free and see unchanged data unless fault changes it). Abstract
# alphabet labels syndromes; faulty round may report arbitrary label
# and change true syndrome. Enumerate up to two faults, three symbols
# insufficient to encode all possible labels? 5 enough: initial plus
# up to two reported and two new true syndromes. Only equality matters.
maxround=0;count=0
def rec(true,history,faults,clean):
 global maxround,count
 if len(history)>=3 and len(set(history[-3:]))==1:
  # at least one of 3 repeated rounds was clean and had this syndrome
  assert any(clean[-3:]);maxround=max(maxround,len(history));count+=1;return
 assert len(history)<9
 rec(true,history+[true],faults,clean+[True])
 if faults<2:
  for r,t in it.product(range(5),repeat=2):rec(t,history+[r],faults+1,clean+[False])
rec(0,[],0,[])
assert maxround==9
print('adaptive three-identical syndrome rule histories',count,'worst completed rounds',maxround)
# For total initial data error weight + number of circuit faults<=2,
# the prior gadget certificate bounds residual data error modulo each
# measured stabilizer by number of faults. In clean round decoder
# returns error modulo stabilizers; subsequent faults <=2. Requires
# verification before data coupling and ideal classical Pauli frame.
print('32 checks/round,1472 Clifford gates/round, at most13248 in9 completed rounds; rejected attempts extra')
# Ideal 15-to-1 Reed-Muller error-pattern enumerator, NOT a new factory.
A=Counter();E=Counter();bad=[]
for v in range(1<<15):
 w=v.bit_count();s=0
 for i in range(15):
  if v>>i&1:s^=i+1
 if s==0:
  A[w]+=1
  if w%2:E[w]+=1;bad.append(v)
assert E[3]==35 and min(E)==3 and sum(A.values())==2048 and sum(E.values())==1024
print('15-to-1 acceptance polynomial',sorted(A.items()),'logical error polynomial',sorted(E.items()))
for p in [F(1,100),F(1,1000),F(1,10000)]:
 a=sum(n*p**w*(1-p)**(15-w) for w,n in A.items());e=sum(n*p**w*(1-p)**(15-w) for w,n in E.items())
 print('input',float(p),'accept',float(a),'conditional logical error',float(e/a),'expected raw resources',float(15/a))
# Pairwise-independent-looking marginals do not imply cubic suppression:
# correlated adversary selects one of 35 undetected triples uniformly
# with probability epsilon; each site occurs in7 triples. Marginal p=eps/5,
# output eps (acceptance1). This is an exact counterexample.
trip=[v for v in bad if v.bit_count()==3];assert all(sum(v>>i&1 for v in trip)==7 for i in range(15))
print('uniform undetected triple correlated channel: output error 5 times marginal input error, acceptance1')
# One protected magic qubit/block ->600 data qubits for15 inputs;
# packing four per block ->160 but noise independence must be justified.
print('15 resource blocks600 physical qubits (4 blocks160 if packed); excludes outer Clifford network and preparation')
print('PASS adaptive syndrome proof control and ideal distillation noise caveat')
