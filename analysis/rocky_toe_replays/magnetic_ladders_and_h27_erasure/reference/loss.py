"""Exact flagged reference-loss weights and extremal same-marginal exchange models."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
import json

def check(p,rec):
    assert sum(rec)==1 and sum(i*r for i,r in enumerate(rec))==3*p
    return rec[2]+rec[3]
def experiments(p):
    z=F(0);u=F(1);mu=3*p
    cases=Counter()
    for bits in product((0,1),repeat=3):
        r=p**sum(bits)*(1-p)**(3-sum(bits))
        cases[sum(bits)]+=r
    q_ind=check(p,[cases[i] for i in range(4)])
    assert q_ind==3*p*p-2*p**3
    q_com=check(p,[1-p,z,z,p])
    if mu<=1: lo=check(p,[1-mu,mu,z,z])
    else: lo=check(p,[z,(3-mu)/2,z,(mu-1)/2])
    if mu<=2: hi=check(p,[1-mu/2,z,mu/2,z])
    else: hi=check(p,[z,z,3-mu,mu-2])
    assert lo==max(0,(3*p-1)/2) and hi==min(1,3*p/2)
    assert lo<=q_ind<=hi and lo<=q_com<=hi
    return dict(p=str(p),independent=str(q_ind),all_or_none=str(q_com),min=str(lo),max=str(hi))
print(json.dumps([experiments(p) for p in [F(1,10),F(1,3),F(1,2),F(2,3),F(9,10)]],indent=2))
