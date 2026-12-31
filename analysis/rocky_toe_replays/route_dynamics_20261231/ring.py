"""Exact decimation and induced curvature on complex Gaussian response cycles."""
from itertools import combinations
import numpy as np,json

def charges(k):
    return np.array([[sum(z[i] for i in t) for z in [[.5,-.5,0,0,0],[0,0,0,.5,-.5],[-1/3]*3+[.5,.5]]]
                     for t in combinations(range(5),k)])
def test():
    out=[]
    for L in [4,8,16,32]:
        for a,b in [(.87,.87),(.82,.91)]:
            T=0
            for k,x in [(2,a),(4,b)]:
                Q=charges(k)
                y=x**L
                T=T+2*y/(1-y)**2*Q.T@Q
                for phi in (0.,.65,1.45):
                    D=np.roll(np.eye(L,dtype=complex),1,axis=0)
                    D[0,-1]=np.exp(1j*phi)
                    K=(1+x*x)*np.eye(L)-x*(D+D.conj().T)
                    ev=np.linalg.eigvalsh(K)
                    assert abs(ev.prod()-abs(1-y*np.exp(1j*phi))**2)<1e-12
                    R=K[::2,::2]-K[::2,1::2]@np.linalg.solve(K[1::2,1::2],K[1::2,::2])
                    B=D@D
                    assert abs(R*(1+x*x)-((1+x**4)*np.eye(L)-x*x*(B+B.conj().T))[::2,::2]).max()<1e-12
            assert np.allclose(T,T[0,0]*np.diag([1,1,5/3]))
            out.append(dict(L=L,x=[a,b],stiffness=T.diagonal().tolist()))
    # A permitted subgroup splitting: extra unit response on (3,2) only
    Q=charges(2)
    M=Q[abs(Q[:,2]-1/6)<1e-9]
    split=np.diag([2,2,10/3])+M.T@M
    assert np.allclose(split.diagonal(),[3,3.5,3.5])
    return dict(results=out,split=split.diagonal().tolist())
if __name__=='__main__':print(json.dumps(test(),indent=2))
