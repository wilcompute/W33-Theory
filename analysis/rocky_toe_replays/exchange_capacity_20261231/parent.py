from singlet import *
from scipy.linalg import helmert,null_space
def model():
    H=helmert(6);I=np.eye(5)
    P={e:H@M@H.T for e,M in outer().items()}
    K=np.column_stack([(H@x@H.T).ravel() for x in (A/12,B/sqrt(48))])
    Q=null_space(K.T)
    ops=np.array([L for p in P.values() for L in (np.kron(p,I),-np.kron(I,p),-np.kron(p,p))])
    return K,Q,ops
if __name__=='__main__':
    K,Q,ops=model()
    X=ops-(K[:,0]@ops@K[:,0])[:,None,None]*np.eye(25)
    N=null_space((X@K).reshape(45,-1).T,rcond=1e-9)
    Y=(N.T@X.reshape(45,-1)).reshape(-1,25,25)
    print(N.shape,np.linalg.matrix_rank(Y.reshape(len(Y),-1),tol=1e-9))
    z=np.linalg.lstsq(Y.reshape(len(Y),-1).T,np.eye(25).ravel(),rcond=1e-8)[0]
    print(np.linalg.eigvalsh(Q.T@np.einsum('i,ijk->jk',z,Y)@Q))
    print(np.round((N@z).reshape(-1,3),4))
