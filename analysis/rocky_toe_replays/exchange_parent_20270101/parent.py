"""Local port exchanges. Legal state x_v=v (root) or x_v=u (claim uv)."""
from itertools import combinations,product
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

def legal(n,E):
    options=[[v]+[a+b-v for a,b in E if v in (a,b)] for v in range(n)]
    return [x for x in product(*options) if all(x[a]!=b or x[b]!=a for a,b in E)]

def model(n,E,t):
    states=legal(n,E)
    idx={x:i for i,x in enumerate(states)}
    trip=[]
    amp=[]
    for j,x in enumerate(states):
        g=1.
        for v,u in enumerate(x):
            if v==u:
                continue
            a=t[tuple(sorted((u,v)))]
            g*=a
            i=idx[x[:v]+(v,)+x[v+1:]]
            trip.extend([(i,i,a*a),(i,j,-a),(j,i,-a),(j,j,1.)])
        amp.append(g)
    i,j,a=zip(*trip)
    H=coo_matrix((a,(i,j)),shape=(len(states),)*2).tocsr()
    psi=np.array(amp)/np.linalg.norm(amp)
    assert np.linalg.norm(H@psi)<1e-10
    return states,H,psi

def low(H):
    return np.sort(eigsh(H,k=2,which='SA',return_eigenvectors=False,v0=np.random.default_rng(123).normal(size=H.shape[0])))

def test():
    out=[]
    for n in [3,4,5]:
        E=list(combinations(range(n),2))
        for r in [0.,.25,.8,1.]:
            S,H,x=model(n,E,{e:(r if n-1 in e else 1.) for e in E})
            a,b=low(H)
            assert abs(a)<1e-9 and b>=.25-1e-9
            out.append([n,r,len(S),float(b)])
    # Four-spoke and five-spoke births on a path seed. Compare distinct older flags.
    E=[(0,1),(1,2),(2,3)]+[(i,j) for j in (4,5) for i in range(j)]
    S,H,x=model(6,E,dict.fromkeys(E,1.))
    penalty=np.array([int(s[4] in (1,2) and s[5] in (1,3)) for s in S])
    risk=float((x*x)@penalty)
    gap=float(low(H+diags(penalty.astype(float)))[0])
    assert gap>=risk/5
    return dict(ramps=out,flags=[len(S),risk,gap])
if __name__=='__main__':
    print(test())
