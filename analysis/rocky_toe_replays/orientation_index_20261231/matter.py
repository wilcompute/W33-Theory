"""Ordered spin recoupling, a branch index and an explicit mirror test."""
from itertools import product
import numpy as np

I = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
G = [np.kron(X,a) for a in (X,Y,Z)] + [np.kron(Y,I),np.kron(Z,I)]
kron = np.kron


def triad():
    def sw(i,j):
        return np.eye(16)[np.arange(16).reshape((2,)*4).swapaxes(i,j).ravel()]
    def total(a):
        return sum(kron(kron(np.eye(2**j),a),np.eye(2**(3-j))) for j in range(4))
    J2 = sum(total(a)@total(a) for a in (X,Y,Z))/4
    val,B = np.linalg.eigh(J2.real)
    B = B[:,val<.1]
    C = B.T@sw(0,1)@sw(1,2)@B
    Q = (C-C.T)/(1j*np.sqrt(3))
    assert np.allclose(C+C.T,-I) and np.allclose(Q@Q,I)
    V = np.zeros((16,16),complex)
    for h in range(4):
        i,j,k = [l for l in range(4) if l!=h]
        T = sw(i,j)@sw(j,k)
        V += (-1)**h*2j*(T-T.T)
    assert np.allclose(B.T@V@B,np.sqrt(192)*Q)
    return C,Q


def wall(q,L=12):
    # H = sin(k) Gamma + (M - sum cos(k)) Gamma5.
    hop = (-G[4]-1j*q*G[3])/2
    T = np.diag(np.ones(L-1),1)
    edge = kron(T,hop)
    rows = []
    for j in range(4):
        H = kron(np.eye(L),(3-3+2*j)*G[4])+edge+edge.conj().T
        vals,U = np.linalg.eigh(H)
        W = U[:,abs(vals)<1.e-9]
        rows.append([j,W.shape[1],float(min(abs(vals[abs(vals)>1.e-9])))])
        assert W.shape[1]==(0 if j else 4)
        if j==0:
            signs = []
            for f in (W[:4],W[-4:]):
                a,b = np.linalg.eigh(f@f.conj().T)
                B = b[:,a>.9]
                assert B.shape[1]==2
                v = [B.conj().T@g@B for g in G[:3]]
                signs.append(round((np.trace(v[0]@v[1]@v[2])/(2j)).real))
            assert signs[0]==-signs[1] and abs(signs[0])==1
    return signs,rows


def test():
    C,Q = triad()
    # An allowed inter-sector mixing gaps a pair at the same face.
    out = {}
    for q in [1,-1]:
        degree = sum(q*(-1)**sum(b) for b in product([0,1],repeat=4)
                     if 3-sum(1-2*x for x in b)<0)
        signs,rows = wall(q)
        assert abs(degree)==1
        out[q] = [degree,signs,rows]
    assert out[1][1][0]==-out[-1][1][0]
    h = np.diag([1.,-1.])
    mixing = kron(X,I)
    for g in G[:3]:
        a = kron(h,g[:2,2:])
        assert np.allclose(a@mixing+mixing@a,0)
    return out

if __name__=='__main__':
    print(test())
