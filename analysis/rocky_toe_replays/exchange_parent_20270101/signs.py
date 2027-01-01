"""Reversible comparison that sends the domain wall into a growth record."""
import numpy as np
from itertools import product
from math import prod

def test():
    # Three sites. One extra trit per bond, initialized in the unused symbol 2.
    # Time-independent Hamiltonian on the reachable clock path, perfect transfer.
    from scipy.linalg import expm
    n=3
    def step(s,r,j):
        u=list(s)
        v=list(r)
        delta=u[j]^u[j+1]
        if v[j]==2:
            v[j]=delta
            u[j+1]=u[j]
        elif delta==0:
            u[j+1]^=v[j]
            v[j]=2
        return tuple(u),tuple(v)
    states=list(product(product(range(2),repeat=n),product(range(3),repeat=n-1)))
    idx={s:i for i,s in enumerate(states)}
    d=len(idx)
    H=np.zeros((n*d,n*d))
    for j in range(n-1):
        for i,(s,r) in enumerate(states):
            u,v=step(s,r,j)
            assert step(u,v,j)==(s,r)
            a=j*d+i
            b=(j+1)*d+idx[u,v]
            H[a,b]=H[b,a]=np.sqrt((j+1)*(n-1-j))
    U=expm(-1j*np.pi/2*H)
    cols=[idx[s,(2,2)] for s in product([0,1],repeat=n)]
    output=U[-d:,cols]
    assert np.allclose(output.conj().T@output,np.eye(8))
    assert all(len(set(states[np.argmax(abs(row))][0]))==1 for row in output.T)
    psi=(output@np.ones(8)/np.sqrt(8)).reshape(8,9)
    cat=np.eye(8)[[0,-1]].sum(0)/np.sqrt(2)
    fid=float(np.linalg.norm(cat@psi)**2)
    assert abs(fid-1)<1e-12
    # Spare syndrome capacity for arbitrary, potentially entangled residues.
    rows=[]
    for m in range(1,11):
        demand=2**(m-1)*prod(6+j%2 for j in range(m))
        rows.append([m,demand,9**m,demand<=9**m])
    return dict(fidelity=fid,space=rows)

if __name__=='__main__':
    print(test())
