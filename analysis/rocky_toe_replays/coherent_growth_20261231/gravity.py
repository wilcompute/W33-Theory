"""Length response and signed probes on two neighboring blocks."""
import numpy as np
from itertools import product
from global_channel import torus,matrix

def test():
    n,edges,stars = torus(2)
    B = matrix(n,edges).astype(complex)
    def Bphase(i,j,s,t):
        A = B.copy()
        for k,v,h in [(0,i,s),(1,j,t)]:
            edge = stars[k][v]
            A[n+edges.index(edge),edge[1]] *= np.exp(2j*np.pi*h/3)
        return A
    def action(A):
        return np.linalg.slogdet(A.conj().T@A)[1]
    couplings = np.array([[(action(Bphase(i,j,1,-1))-action(Bphase(i,j,1,1)))/2
                for j in range(1,7)] for i in range(1,6)])
    assert couplings.min()<0<couplings.max()
    # Equal phase prior eliminates the bias in both determinant conventions.
    def integrated(i,j,s,t,exponent):
        return sum(np.exp(exponent*action(Bphase(i,j,s*a,t*b)))
                   for a,b in product(range(3),repeat=2))
    for exponent in (1,-1):
        a,b = [integrated(1,2,1,t,exponent) for t in (1,-1)]
        assert abs(a/b-1)<1e-12
    A = Bphase(1,2,1,-1)
    W = A[n:]
    K = W@np.linalg.inv(A.conj().T@A)@W.conj().T
    grad = K.diagonal().real
    Hess = np.diag(grad)-abs(K)**2
    assert np.linalg.eigvalsh(Hess).min()>0
    # log conductances z=-2 log(length)
    rng = np.random.default_rng(9138)
    u = rng.normal(size=len(W))
    def value(h):
        return np.linalg.slogdet(np.eye(n)+W.conj().T@(np.exp(h*u)[:,None]*W))[1]
    h = .0003
    err = abs((value(h)-value(-h))/(2*h)-u@grad)
    err2 = abs((value(h)+value(-h)-2*value(0))/h**2-u@Hess@u)
    assert err<1.e-5 and err2<1.e-4
    # Move the last point on the flat Euclidean 1-4 tetrahedral subdivision.
    ref = np.array([[1,1,1],[-1,-1,1],[1,-1,-1],[-1,1,-1]])/np.sqrt(3)
    E = [(i,j) for j in range(5) for i in range(j)]
    D = matrix(5,E)[5:]
    def flat(x):
        points = np.vstack([ref,[x,0,0]])
        return np.linalg.slogdet(np.eye(5)+D.T@(D/np.sum((D@points)**2,axis=1)[:,None]))[1]
    diff = flat(.15)-flat(0)
    assert abs(diff)>1e-5
    return dict(couplings=couplings.tolist(),aligned=int((couplings>0).sum()),
                gradient_error=float(err),hessian_error=float(err2),flat_change=float(diff))
if __name__=='__main__':
    print(test())
