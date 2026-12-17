"""What a ternary orientation of the memory frame selects."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import numpy as np
import json
import toe_20261216_adjoint_switch as e

def run():
    F=json.loads(Path(__file__).with_name('toe_20261216_marked_frames.json').read_text())['reference']
    def pair(t):
        i,j,_=t
        return [i,j if e.dot[i,j]==-1 else e.opp[j]]
    D=np.array([e.dot[:,pair(t)] for t in F],dtype=int).transpose(1,0,2)
    U=(D[:,:,0]-D[:,:,1])%3
    C=Counter(map(tuple,U.tolist()))
    assert sorted(C.values())==[24]+[27]*8
    assert all(sum(bool(x) for x in u)==3 for u in C if any(u))
    assert all(np.dot(x,y)%3==0 for x,y in product(C,repeat=2))
    # Orient the first three factors to get (3,3*,1),(3*,1,3),(1,3,3*).
    desired={(1,2,0),(2,0,1),(0,1,2)}
    sign,=[s for s in product([1,-1],repeat=3)
        if set(map(tuple,((U[U[:,3]==1,:3]*s)%3).tolist()))==desired]
    D[:,:3]*=np.array(sign)[None,:,None]
    V=D[U[:,3]==1]
    assert len(V)==81
    assert set(map(tuple,D[U[:,3]==2].reshape(81,-1).tolist()))==set(map(tuple,(-V).reshape(81,-1).tolist()))
    def anomalies(A):
        A=A.reshape(len(A),-1)
        assert not A.sum(axis=0).any()
        return np.einsum('ia,ib,ic->abc',A,A,A)
    assert not anomalies(V[:,:3]).any()
    assert abs(anomalies(V)[6,6,7])==27
    # Symmetric subgroup SO(3) has SU(2) weights 2,0,-2.
    def restrict(f):
        B=np.column_stack((V[:,:3].reshape(81,-1),V[:,3]@f))
        assert not anomalies(B).any()
        return int(B[:,-1]@B[:,-1]//2)
    index=[restrict([1,0]),restrict([2,2])]
    assert index==[27,108]
    families=[]
    for factor in range(4):
        for g in (1,2):
            W=D[U[:,factor]==g]
            A=anomalies(W)
            assert all(i//2==factor for t in zip(*np.nonzero(A)) for i in t)
            assert abs(A[2*factor,2*factor,2*factor+1])==27
            families.append(len(W))
    # Standard hypercharge embedding. In the fundamental diag(1,1,-2)
    # evaluates to d1+2d2. Right 2*T3 evaluates to d1.
    R=V[:,2]
    L=V[:,1]
    Y6=-L@[1,2]-R@[1,2]+3*R[:,0]
    gen=V[:,3,0]==1
    hist=Counter(map(int,Y6[gen]))
    assert gen.sum()==27 and sum(Y6[gen]**3)==sum(Y6[gen])==0
    assert hist=={1:6,-2:3,2:6,-4:3,-3:4,3:2,0:2,6:1}
    return dict(orientation=sign,glue={''.join(map(str,k)):v for k,v in C.items()},
        sector_sizes=families,anomaly_magnitude=27,twice_indices=index,Y6_multiplicity=hist)

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
