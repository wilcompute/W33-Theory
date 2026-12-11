"""Bonus: optimal coherent discrimination in restricted lens phase oracle model.
Each query acts on C3 x C4 by quadratic phase; three queries suffice
and are necessary for perfect identification of all twelve p.
"""
import numpy as np,itertools as it
from collections import Counter
# residue pair for one query, two distinct quadratic residues per factor.
one=list(it.product(range(3),range(4)))
def res(x):
 return (sum(a*a for a,b in x)%3,sum(b*b for a,b in x)%4)
for m in [1,2,3]:
 d={}
 for x in it.product(one,repeat=m):d.setdefault(res(x),x)
 print('queries',m,'distinct characters',len(d))
 assert len(d)==[4,9,12][m-1]
 if m==3:reps=d
# Oracle on a selected coherent superposition of one tuple per character.
# Distinct tuples are orthogonal and can be labeled reversibly.
keys=list(it.product(range(3),range(4)))
states=np.array([[np.exp(2j*np.pi*p*(a/3+b/4))/np.sqrt(12) for a,b in keys] for p in range(12)])
assert np.allclose(states@states.conj().T,np.eye(12))
# Verify actual three-copy diagonal oracle phases for chosen representatives.
for p in range(12):
 actual=[np.prod([np.exp(2j*np.pi*p*(a*a/3+b*b/4)) for a,b in reps[k]])/np.sqrt(12) for k in keys]
 assert np.allclose(actual,states[p])
 # decode using character Fourier transform (CRT ordering).
 assert np.allclose(states.conj()@actual,np.eye(12)[:,p])
print('PASS 3-query entangled probe exact orthogonal fingerprint; two queries rank<=9')
# Lower bound applies also to adaptive unitary interleaving with fixed
# p-independent operations: state vector expands in products of query
# characters, hence lies in span of at most 9 p-independent vectors
# after two queries. No inverse/controlled variants supplied; different
# oracle access could change the count.
for k in keys:print(k,reps[k])
