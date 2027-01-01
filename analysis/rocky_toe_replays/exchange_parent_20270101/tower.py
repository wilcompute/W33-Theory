"""Autonomous reversible birth/deletion on a direct sum of legal port spaces."""
import numpy as np
from scipy.sparse import block_diag,coo_matrix
from scipy.sparse.linalg import expm_multiply
from parent import model,low

def test():
    levels=[]
    ops=[]
    edges=[]
    # A small moving window graph. Add a vertex touching the previous two.
    for n in range(1,7):
        edges += [(v,n-1) for v in range(max(0,n-3),n-1)]
        if n==1:
            levels.append([(0,)])
            ops.append(coo_matrix((1,1)))
        else:
            S,H,_=model(n,edges,dict.fromkeys(edges,1.))
            levels.append(S)
            ops.append(H)
    sizes=list(map(len,levels))
    ix=np.cumsum([0]+sizes)
    rows=[]
    for j,S in enumerate(levels[:-1]):
        idx={x:i+ix[j+1] for i,x in enumerate(levels[j+1])}
        for i,x in enumerate(S):
            a,b=i+ix[j],idx[x+(j+1,)]
            rows.extend([(a,a,1),(b,b,1),(a,b,-1),(b,a,-1)])
    r,c,v=zip(*rows)
    H=block_diag(ops,format='csr')+coo_matrix((v,(r,c)),shape=(ix[-1],ix[-1]))
    assert np.max(abs(H@np.ones(ix[-1])))<1e-12
    a,b=low(H)
    bound=.25/(1+2/(1-2**(-.5))**2)
    assert abs(a)<1e-10 and b>=bound
    initial=np.zeros(ix[-1])
    initial[0]=1
    depth=np.repeat(np.arange(len(sizes)),sizes)
    classical=expm_multiply(-100*H,initial)
    assert min(classical)>-1e-10 and np.isclose(classical.sum(),1)
    quantum=expm_multiply(-2j*H,initial)
    echo=expm_multiply(2j*H,quantum)
    assert np.linalg.norm(echo-initial)<1e-10
    return dict(sizes=sizes,gap=float(b),bound=bound,last_probability=float(sizes[-1]/sum(sizes)),
                classical_mean_t100=float(depth@classical),equilibrium_mean=float(depth.mean()),
                quantum_mean_t2=float(depth@abs(quantum)**2),echo=float(abs(echo[0])**2))

def obstruction():
    # Probability of a root at the first vertex of a path.
    from fractions import Fraction
    z=[1,1,3]
    for n in range(3,25):
        z.append(3*z[-1]-z[-2])
    p=[Fraction(z[i]-z[i-1],z[i]) for i in range(2,len(z))]
    assert all(x!=y for x,y in zip(p,p[1:]))
    return [str(x) for x in (p[0],p[1],p[-2],p[-1])]
if __name__=='__main__':
    print(test(),obstruction())
