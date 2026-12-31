from parent import *
def local(t):
    I=np.eye(5)
    H=helmert(6)
    a,b,c=[H@outer()[e]@H.T for e in combinations(t,2)]
    G=[I,a,b,c,a@b,b@a]
    return np.array([np.kron(x,y) for x in G for y in G])
def inspect():
    K,Q,ops=model()
    Y=np.zeros((25,25))
    for t in combinations(range(6),3):
        X=local(t)
        N=null_space((X@K).reshape(36,-1).T,rcond=1e-9)
        M=(N.T@X.reshape(36,-1)).reshape(-1,25,25)
        Y+=sum(y.T@y for y in M)
        print(t,len(M),np.linalg.matrix_rank(M.reshape(-1,25),tol=1e-9))
    print(np.linalg.eigvalsh(Y))
if __name__=='__main__':inspect()
