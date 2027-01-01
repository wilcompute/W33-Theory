"""Response to Pass 13180. Two distinguishable six-carrier cells."""
from itertools import permutations,product
from collections import defaultdict
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'action_response_20261231'))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'orientation_index_20261231'))
from records import minors
from selector import basis,C,Q

def loss(states,i,j):
    env = defaultdict(list)
    for bit,st in enumerate(states):
        for row,a in st.items():
            lost,kept = [],[]
            for k,x in enumerate(row):
                (lost if k//2 in (i,j+3) else kept).append(x)
            env[tuple(kept)].append((bit,tuple(lost),a))
    diff = defaultdict(float)
    for rows in env.values():
        for b,u,a in rows:
            for c,v,d in rows:
                if b<=c:
                    diff[b!=c,u,v] += (-1)**b*a*d
    return max(map(abs,diff.values()))


def test():
    states = [{},{}]
    V = np.zeros((100,2))
    for n in permutations(range(3)):
        m = tuple(2-x for x in n)
        bit = int((n[1]-n[0])%3!=1)
        V[10*basis.index(n)+basis.index(m),bit] = 1/np.sqrt(3)
        for u,a in minors(n).items():
            for v,b in minors(m).items():
                states[bit][u+v]=a*b/np.sqrt(3)
    for st in states:
        assert abs(sum(x*x for x in st.values())-1)<1.e-12
        for row in st:
            assert all(sum(row[2*i:2*i+2])+sum(row[6+2*i:8+2*i])==4 for i in range(3))
    residual = np.array([[loss(states,i,j) for j in range(3)] for i in range(3)])
    assert np.max(np.diag(residual))<1e-12
    assert np.min(residual+np.eye(3))>1e-3
    # Three commuting tests in the fixed two-cell branch
    J = np.eye(100)
    U = np.kron(np.array(C,float),np.array(C,float))
    lock = np.diag([sum((x+y-2)**2 for x,y in zip(n,m)) for n,m in product(basis,repeat=2)])
    q = np.array(Q,float)
    H = lock+2*J-np.kron(q,q)-(J+U+U.T)/3
    assert np.linalg.norm(H@V)<1e-10
    e = np.linalg.eigvalsh(H)
    assert abs(e[2]-1)<1e-10
    # Restriction to the exact fixed-total sector, common arbitrary diagonal field.
    keep = np.where(np.diag(lock)==0)[0]
    assert len(keep)==7
    assert np.allclose(np.linalg.eigvalsh(H[np.ix_(keep,keep)]),[0,0,1,1,1,1,1])
    tilt = np.diag([n[0]+m[0]-n[2]-m[2] for n,m in product(basis,repeat=2)])
    for a in [-.95,-.1,.5,.95]:
        val = np.linalg.eigvalsh(H+a*tilt)
        assert max(abs(val[:2]))<1e-10 and val[2]>=min(1,2*(1-abs(a)))-1e-10
    return dict(loss=residual.tolist(),fixed_sector=len(keep),gap=float(e[2]))
if __name__=='__main__':
    print(test())
