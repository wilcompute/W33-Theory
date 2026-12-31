from triples import *
def search():
    K,Q,ops=model()
    X=np.concatenate([local(t) for t in combinations(range(6),3)])
    X=(X+X.transpose(0,2,1))/2
    _,s,V=np.linalg.svd(X.reshape(len(X),-1),full_matrices=False)
    Y=V[s>1e-8].reshape(-1,25,25)
    N=null_space((Y@K).reshape(len(Y),-1).T,rcond=1e-9)
    Z=(N.T@Y.reshape(len(Y),-1)).reshape(-1,25,25)
    D=Q.T@Z@Q
    b=np.trace(D,axis1=1,axis2=2)
    F=D.reshape(len(Z),-1)
    for i in range(12000):
        w,u=np.linalg.eigh((b@F).reshape(23,23))
        if i in (1,10,100,1000,4999):print(i,w[:5],w[-1])
        if w[0]>.012:break
        b+=F@((u*np.maximum(.05-w,0))@u.T).ravel()
    print(i,w[0])
    return (b@Z.reshape(len(Z),-1)).reshape(25,25)
if __name__=='__main__':search()
