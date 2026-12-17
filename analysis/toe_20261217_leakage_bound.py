"""Unconditioned leakage marginals for verified cat CZs and conservative bounds."""
from pathlib import Path
import re,json
from itertools import combinations
from math import comb,asin,sqrt,sin
import numpy as np
from scipy.optimize import brentq

def transitions(q,gamma):
    # ancilla first. Ideal CZ followed by coherent 11 <-> 02 rotation.
    U=np.eye(9,dtype=complex)
    U[np.ix_([4,2],[4,2])]=[[sqrt(1-q),-sqrt(q)],[sqrt(q),sqrt(1-q)]]
    U[:,4]*=-1
    assert np.allclose(U.conj().T@U,np.eye(9))
    P=(abs(U)**2).reshape(3,3,3,3).sum(0)
    relax=np.eye(3)
    relax[:,2]=[0,gamma,1-gamma]
    I=np.eye(3)
    moves={}
    for a in range(2):
        for b in range(2):
            moves[a,b]=sum(np.kron(relax@(P[:,k,:] if a else I),
                                    relax@(P[:,k,:] if b else I)) for k in range(2))/2
    return moves

def leakage(q,gamma,groups):
    moves=transitions(q,gamma)
    initial=np.kron([.5,.5,0],[.5,.5,0])
    marg={}
    joint=0.
    excess=0.
    for i,j in combinations(range(28),2):
        v=initial
        for s in groups:v=moves[i in s,j in s]@v
        p=v.reshape(3,3)
        assert np.isclose(p.sum(),1)
        for k,x in [(i,p[2].sum()),(j,p[:,2].sum())]:
            assert abs(marg.setdefault(k,x)-x)<1e-12
        joint+=p[2,2]
        excess+=p[2,2]-marg[i]*marg[j]
    total=sum(marg.values())
    return dict(q=q,gamma=gamma,union_lower=max(0,total-joint),union_upper=min(1,total),
                pair_sum=joint,excess=excess)
def bound(p,q,burst=0.):
    # 5070 independent Pauli slots, additional arbitrary bad run probability burst.
    # Strict decoder, full pair loss rounded up. Coherent hybrid norm error.
    err=152*sin(asin(sqrt(q))/2)
    bad=16.945*p*p*(1-p)**5068+comb(5070,3)*p**3+burst
    good=max(0,(1-p)**5070-burst)
    if sqrt(good)<=err:return 1.
    return min(1.,((sqrt(bad)+err)/(sqrt(good)-err))**2)
def run():
    lines=Path(__file__).with_name('toe_20261217_checked_factory.qasm').read_text().splitlines()
    targets=[int(re.findall(r'q\[(\d+)\]',r)[1])-112 for r in lines if r.startswith('cz ')]
    groups=[set(targets[i:i+4]) for i in range(0,76,4)]
    assert len(targets)==76 and all(len(s)==4 for s in groups)
    B=json.loads(Path(__file__).with_name('toe_20261216_encoded_batch.json').read_text())['basis']
    cols={sum(((x>>i)&1)<<j for j,x in enumerate(B[:7])) for i in range(28)}
    assert len(cols)==28 and 0 not in cols
    samples=[leakage(q,g,groups) for q in (1e-5,.001,.01) for g in (0,.05)]
    p0=brentq(lambda p:bound(p,0)-p,1e-7,1e-4)
    p=1e-6
    tests=[dict(p=p,q=q,burst=b,upper=bound(p,q,b))
           for q,b in [(0,0),(1e-11,1e-7),(1e-10,1e-7)]]
    return dict(samples=samples,pauli_crossing=p0,bounds=tests)
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
