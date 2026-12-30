"""No-saturation multiphoton support theorem arithmetic checks."""
from itertools import product
from math import comb,prod
from fractions import Fraction
import json

def cap(m,r):
    return comb(m+r-1,r)**2
def count(modes,K):
    return sum(prod(cap(m,r) for m,r in zip(modes,R))
               for R in product(range(K+1),repeat=len(modes)) if sum(R)<=K)
def dense_labels(m,d,K):
    # Consecutive disjoint Pauli labels assigned to each Fock sector.
    z=[r for r in range(K+1) for _ in range(cap(m,r))]
    assert len(z)<=d*d
    return z+[None]*(d*d-len(z))
def replay(modes,ds,K):
    lists=[dense_labels(m,d,K) for m,d in zip(modes,ds)]
    words=prod(d*d for d in ds)
    good=sum(all(r is not None for r in R) and sum(R)<=K for R in product(*lists))
    assert good==count(modes,K)
    return words,good
def main():
    checks=0
    for m in range(1,9):
        for r in range(21):
            rhs=sum(comb(m-1,j)**2*comb(2*m-2+r-j,2*m-2)
                    for j in range(min(m-1,r)+1))
            assert rhs==cap(m,r)
            checks+=1
    for n in range(1,6):
        for k in range(7):
            assert count([1]*n,k)==comb(n+k,k)
            checks+=1
    rows=[]
    for modes,ds,K in [([2,2],[4,4],2),([1,1,1],[2,2,2],3),([3,2],[5,4],1),([2,2,2],[4,4,4],2),([1,2],[2,4],3)]:
        # Final case may be above saturation; skip if local dimension insufficient.
        if any(sum(cap(m,r) for r in range(K+1))>d*d for m,d in zip(modes,ds)): continue
        words,good=replay(modes,ds,K)
        rows.append(dict(modes=modes,targets=ds,K=K,words=words,successes=good,fidelity=str(Fraction(good,words))))
    print(json.dumps(dict(exact_generating_function_and_pascal_checks=checks,
                          dense_label_cases=rows),indent=2))
if __name__=='__main__': main()
