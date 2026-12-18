"""Exact normal-cone multipliers and double-sixes for the quartic action."""
from toe_20261218_schlafli_transport import W,H,E,D,P
from toe_20261217_cone20 import O
import numpy as np,json
from pathlib import Path
vs=np.array([[1-4*int(i in o) for i in range(40)] for o in O])
assert np.array_equal((H@vs.T==0).all(1),W.astype(bool))
doubles=[[] for i in O]
# With s=k/3 and X=((3-k)H_i+k H_j)/216,
# the unconstrained residual has denominator 216^3.
def check(i,j):
    A,B=H[i],H[j]
    delta=B-A
    I=np.eye(40,dtype=np.int64)
    if E[i,j]:
        S=A+B
        # 5184 times common kernel projector within the 15-space
        K=216*P-4*S@(144*I-S)//3
        assert np.array_equal(K@K,5184*K) and np.trace(K)==5*5184
        assert not np.any(K@S)
        # N=(3/8) kernel + (15/16) vv^T/120.
        # 41472 N = 3 K + 324 vv^T.
        ids=np.where(W[i]*W[j])[0]
        candidates=[3*K+324*np.outer(vs[o],vs[o]) for o in ids]
        rate=3
    else:
        ids=[-1]
        candidates=[np.zeros_like(A)]
        rate=4
    for k in (1,2):
        X=(3-k)*A+k*B
        F=(2*X-216*I)@(X@X-216*X)
        accel=rate*k*(3-k)*(3-2*k)*(216**3//(4*27*72))*delta
        rhs=F-accel
        # Compare after projection to all 20 allowed directions.
        factor=216**3*k*(3-k)//(9*41472)
        assert factor*9*41472==216**3*k*(3-k)
        ids2=[a for a,N in enumerate(candidates) if not np.any(D@(rhs-factor*N).ravel())]
        assert len(ids2)==1
        if k==1:chosen=ids2[0]
        assert chosen==ids2[0]
    if E[i,j]:doubles[ids[chosen]].append([int(i),int(j)])
for i in range(27):
    for j in range(i):check(i,j)
for o,edges in enumerate(doubles):
    assert len(edges)==6 and sorted(sum(edges,[]))==list(np.where(W[:,o])[0])
    # Two disjoint K6s of skew lines, plus six opposite pairs.
    i,j=edges[0]
    a,b=[i],[j]
    for k,l in edges[1:]:
        if not E[i,k]:k,l=l,k
        a.append(k);b.append(l)
    assert np.array_equal(E[np.ix_(a,a)],~np.eye(6,dtype=bool))
    assert np.array_equal(E[np.ix_(b,b)],~np.eye(6,dtype=bool))
    assert np.array_equal(E[np.ix_(a,b)],np.eye(6,dtype=bool))
print('certified',len(doubles))
Path(__file__).with_suffix('.json').write_text(json.dumps(doubles,separators=(',',':'))+'\n')
