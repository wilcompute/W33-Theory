"""Two-row Schur dual for arbitrary color count, checked with explicit qubit tensors."""
from cuts import *
from physical import basis
from math import comb
def run():
    # Color permutation action is sign times that on the auxiliary 2N-spin singlet.
    J=basis(2)
    rows=[]
    for n in range(3,9):
        I=np.eye(5)
        T=J.copy()
        for _ in range(n-3):
            T=np.kron(T,np.array([0,1,-1,0])[:,None]/np.sqrt(2))
        K=np.column_stack([x.ravel() for x in (A/12,B/np.sqrt(48))])
        worst=0.
        for i,j in combinations(range(2*n),2):
            S=T.T@T.reshape([2]*(2*n)+[6]).swapaxes(i,j).reshape(-1,6)
            # Same spectator spin pairs on the weak side. Only 6x6 pentad coordinates needed.
            for g in (np.kron(-S,np.eye(6)),np.kron(np.eye(6),S),-np.kron(S,S)):
                H=K.T@g@K
                worst=max(worst,float(abs(H-np.trace(H)*np.eye(2)/2).max()))
        assert worst<1e-12
        rows.append(dict(n=n,singlets=(comb(2*n,n)//(n+1))**2,pairs=n*(2*n-1),worst=worst))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
