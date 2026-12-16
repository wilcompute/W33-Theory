"""Permutation path clocks. Weighted scalar and block checks."""
from collections import Counter
import json, math
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm

def perm(n,Q):
    r=n*(n-1)//2
    start=tuple(range(n))
    V=[start]
    forward={start:1}
    height={start:0}
    # Distinct, noncommuting data labels processed on every directed edge.
    states={start:tuple((17*j+3)%240 for j in range(n))}
    edges=[]
    for x in V:
        for j in range(n-1):
            if x[j]>x[j+1]:continue
            y=x[:j]+(x[j+1],x[j])+x[j+2:]
            u=states[x]
            t=u[:j]+(int(Q[u[j],u[j+1]]),u[j])+u[j+2:]
            if y not in forward:
                forward[y]=0
                height[y]=height[x]+1
                states[y]=t
                V.append(y)
            assert height[y]==height[x]+1 and t==states[y]
            forward[y]+=forward[x]
            edges.append((x,y))
    end=V[-1]
    back=Counter({end:1})
    for x,y in reversed(edges):back[x]+=back[y]
    Z=forward[end]
    assert Z==back[start]==math.factorial(r)//math.prod((2*j-1)**(n-j) for j in range(1,n))
    assert len(V)==math.factorial(n)
    I={x:i for i,x in enumerate(V)}
    # F/sqrt(mu_x mu_y) evaluated after exact cancellation.
    rows=[];cols=[];weights=[]
    for x,y in edges:
        h=height[x]
        rows.append(I[x]);cols.append(I[y])
        weights.append(math.sqrt((h+1)*(r-h)*forward[x]*back[y]/(forward[y]*back[x])))
    H=coo_matrix((weights,(rows,cols)),shape=(len(V),)*2).tocsr()
    H=H+H.T
    v=np.zeros(len(V))
    v[0]=1
    res=expm_multiply(-.5j*np.pi*H,v)
    res[-1]-=(-1j)**r
    err=float(np.linalg.norm(res))
    assert err<1e-10
    return dict(clock_states=len(V),edges=len(edges),distance=r,paths=Z,error=err,
                labels_in=states[start],labels_out=states[end])

def loop(phi):
    # Two reduced words for reversal of three items. Unit phase on one final edge.
    H=np.zeros((6,6),complex)
    for j,k,w in [(0,1,1.5**.5),(0,2,1.5**.5),(1,3,2),(2,4,2),
                  (3,5,1.5**.5),(4,5,1.5**.5*phi)]:
        H[k,j]=w
        H[j,k]=w.conjugate()
    return float(abs(expm(-.5j*np.pi*H)[5,0])**2)

if __name__=='__main__':
    root=Path(__file__).parent
    Q=np.array(json.loads((root/'toe_20261216_switch_lift.json').read_text())['quotient'])
    count=json.loads((root/'toe_20261216_braid_phase.json').read_text())['raw'][0]
    probs=[loop(1j**j) for j in range(4)]
    result=dict(permutations={n:perm(n,Q) for n in range(3,9)},flux=probs,
                raw_average=float(np.average(probs,weights=count)))
    print(result['permutations'][8],probs,result['raw_average'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
