"""Local matrix walks, positive marks and signed vacuum odds."""
from itertools import product
import numpy as np


def test():
    rng = np.random.default_rng(893)
    n,d = 3,4
    P = np.full((n,n),.12)
    np.fill_diagonal(P,.23)
    A = np.zeros((n,n,d,d))
    B = np.zeros_like(A)
    for i in range(n):
        for j in range(i+1):
            U = np.eye(d) if i==j else np.linalg.qr(rng.normal(size=(d,d)))[0]
            A[i,j],A[j,i] = U,U.T
    S = [np.diag([.6,.9,.8,.99])**(i+1) for i in range(n)]
    for i,j in product(range(n),repeat=2):
        B[i,j] = S[i]@A[i,j]@S[j]
    def assemble(L):
        return (P[:,:,None,None]*L).transpose(0,2,1,3).reshape(n*d,n*d)
    a,b = map(assemble,(A,B))
    assert np.linalg.norm(a,2)<1 and np.linalg.norm(b,2)<1
    goal = (np.linalg.slogdet(np.eye(n*d)-a)[1]-np.linalg.slogdet(np.eye(n*d)-b)[1])/2
    totals = np.zeros(2)
    neg = 0
    err = []
    for k in range(1,9):
        rate = np.zeros(2)
        for path in product(range(n),repeat=k):
            x,y = np.eye(d),np.eye(d)
            w = d/k
            for i,j in zip(path,path[1:]+path[:1]):
                x,y,w = x@A[i,j],y@B[i,j],w*P[i,j]
            probs = (1+np.array([np.trace(x),np.trace(y)])/d)/2
            neg += int(probs[0]<.5)
            assert np.min(probs)>=-1e-14 and np.max(probs)<=1+1e-14
            rate += w*probs
        totals += rate
        g = np.trace(np.linalg.matrix_power(b,k)-np.linalg.matrix_power(a,k))/(2*k)
        assert abs(rate[1]-rate[0]-g)<1.e-12
        err.append(abs(goal-(totals[1]-totals[0])))
    assert neg and err[-1]<.001
    return dict(negative_traces=neg,action=float(goal),void_log_ratio_B_over_A=float(totals[0]-totals[1]),
                truncation_error=list(map(float,err)))

if __name__=='__main__':
    print(test())
