"""A commutator loop, closed by minimum-norm horizontal corrections."""
from fibre import solve,np,json

def pulse(X,i,j,s):
    pair=X[[i,j]]
    a=np.cosh(s)*pair+np.sinh(s)*pair[::-1]
    X[[i,j]]=a/np.linalg.norm(a,axis=1)[:,None]
def gram(X,i,j):return (X[i]*X[j]).sum(1)
def test():
    X,w,_=solve(.1,np.zeros(720));i,j=w.E.T;g=gram(X,i,j)
    V=np.zeros((720,120,8));rows=np.arange(720)
    V[rows,i]=X[j]-g[:,None]*X[i];V[rows,j]=X[i]-g[:,None]*X[j]
    R=np.linalg.pinv(V.reshape(720,-1))
    a,b,c=w.T[0,:3]
    mask=np.eye(120,dtype=bool);mask[i,j]=mask[j,i]=True
    second=(mask@mask)&~mask
    out=[]
    for s in [.02,.01,.005,-.01]:
        Y=X.copy()
        events=[(a,b,s),(b,c,s),(a,b,-s),(b,c,-s)]
        if s<0:events=events[::-1]
        for u,v,d in events:pulse(Y,u,v,d)
        start=max(abs(gram(Y,i,j)-g))
        for _ in range(6):
            Y+=(R@(g-gram(Y,i,j))).reshape(Y.shape)
            Y/=np.linalg.norm(Y,axis=1)[:,None]
        residual=max(abs(gram(Y,i,j)-g))
        delta=(Y@Y.T-X@X.T)[second]
        assert residual<1e-12 and max(abs(delta))>1e-12
        out.append(dict(step=s,open=start,closed=residual,second=max(abs(delta)),scaled=max(abs(delta))/s**2))
    return out
if __name__=='__main__':print(json.dumps(test(),indent=2))
