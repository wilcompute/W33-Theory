"""Numerical central-class diagonalizations, with integer character checks."""
from collections import Counter
from math import sqrt, pi
import numpy as np
from replay import group, classes

def quantum_data(quotient):
    T,I,e=group(quotient); G=range(len(T))
    ans=Counter()
    for g in (min(c) for c in classes(T,I,G)):
        C=[h for h in G if T[h][g]==T[g][h]]
        c=classes(T,I,C)
        j={x:k for k,S in enumerate(c) for x in S}
        n=len(c)
        sizes=np.array(list(map(len,c)),dtype=float)
        mats=[]
        for K in c:
            M=np.zeros((n,n),dtype=complex)
            for m,S in enumerate(c):
                for x in K:
                    for y in S:
                        M[j[T[x][y]],m]+=1
            M/=np.sqrt(sizes[None,:]*sizes[:,None])
            mats.append(M)
        rng=np.random.default_rng(6211+len(C))
        H=np.zeros((n,n),complex)
        for M in mats:
            H+=rng.normal()*(M+M.conj().T)/2
            H+=rng.normal()*(M-M.conj().T)/(2j)
        vals,V=np.linalg.eigh(H)
        assert n==1 or min(np.diff(vals))>1e-7
        evs=[]
        for M in mats:
            D=V.conj().T@M@V
            assert np.max(np.abs(D-np.diag(np.diag(D))))<1e-8
            evs.append(np.diag(D))
        a=np.array(evs)
        ds=np.sqrt(len(C)/np.sum(abs(a)**2/sizes[:,None],axis=0))
        dims=np.rint(ds).astype(int)
        assert max(abs(ds-dims))<1e-8 and sum(x*x for x in dims)==len(C)
        phase=a[j[g]]
        k=np.rint(np.angle(phase)*12/(2*pi)).astype(int)%12
        assert max(abs(phase-np.exp(2j*pi*k/12)))<1e-8
        for dim,spin in zip(dims,k):
            ans[int(dim)*len(G)//len(C),int(spin)]+=1
    assert sum(ans.values())==146 and sum(v*d*d for (d,_),v in ans.items())==192**2
    return ans

if __name__=="__main__":
    G,D=quantum_data(True),quantum_data(False)
    print("differences in (qdim, spin exponent / 12):", G-D, D-G)
    print("identical histogram:",G==D)
