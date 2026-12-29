"""A three-site certificate excluding a product vector annihilated by four eigenrows."""
import json,numpy as np
from itertools import product,combinations
p=101
def check(coeff,roots):
    P=[np.eye(2,dtype=int),np.array([[0,1],[1,0]]),np.array([[0,1],[-1,0]]),np.diag([1,-1])]
    B=np.array([np.kron(np.kron(a,b),c) for i,a in enumerate(P) for j,b in enumerate(P) for k,c in enumerate(P) if (not i or not k) and i+j+k])
    A=(np.array(coeff)@B.reshape(len(B),64)).reshape(8,8)%p
    E=np.eye(8,dtype=int)
    forms=[[],[]]
    for a in roots:
        R=E
        for b in roots:
            if a!=b:R=R@(A-b*E)%p
        assert R.any() and not ((A-a*E)@R%p).any()
        for L,F in zip((R,R.T),forms):F.append(next(r for r in L if r.any()))
    degrees=list(product(range(2),range(3),range(4)))
    def expand(row):
        z=np.zeros((6,24),dtype=int)
        for i,(j,k) in enumerate(product(range(2),range(3))):
            for a,(l,m,n) in zip(row,product(range(2),repeat=3)):
                z[i,degrees.index((l,j+m,k+n))]=a
        return z
    done=0
    for family in forms[:1]:
        for rows in combinations(map(expand,family),4):
            M=np.vstack(rows)
            for i in range(24):
                js=np.nonzero(M[i:,i])[0]
                if not len(js):return done
                j=i+js[0]
                M[[i,j]]=M[[j,i]]
                M[i+1:]=(M[i+1:]*M[i,i]-M[i+1:,i,None]*M[i])%p
            done+=1
    return done

if __name__=='__main__':
    count=check([8,94,12,50,82,67,59,3,67,25,17,89,93,59,97,13,18,29,93,33,78,30,40,8,5,64,97],
                [0,2,13,33,55,65,67,68])
    assert count==70
    print(json.dumps(dict(prime=p,invertible=count)))
