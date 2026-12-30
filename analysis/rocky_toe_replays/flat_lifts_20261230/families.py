from lift import np,json,model,search
from itertools import combinations,product
def roots(d):
    X=[]
    for i,j in combinations(range(d),2):
        for a,b in product((-1,1),repeat=2):
            x=np.zeros(d);x[i]=a;x[j]=b;X.append(x)
    if d==8:X.extend(np.array(p)/2 for p in product((-1,1),repeat=8) if np.prod(p)==1)
    return np.array(X)/np.sqrt(2)
def graphs():
    X,w,*_=model(120,1)
    yield '600-cell',X@X.T
    U=X[w.T].mean(1); U/=np.linalg.norm(U,axis=1)[:,None]
    yield '120-cell',U@U.T
    for n in (4,8):
        Y=roots(n);yield ('24-cell' if n==4 else 'E8'),Y@Y.T
    q=np.array([z for z in product(range(3),repeat=4) if any(z) and next(x for x in z if x)==1])
    P=q@np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])@q.T
    A=(P%3==0).astype(float)-np.eye(len(q))
    e,U=np.linalg.eigh(A);V=U[:,np.isclose(e,2)]
    yield 'W33',V@V.T*40/24
def trial(name,G):
    n=len(G)
    c=(G-2*np.eye(n)).max()
    i,j=np.where(np.triu(abs(G-c)<1e-9,1))
    m=len(i)
    d=next(r for r in range(2,n+1) if (r-1)*(2*n-r)//2>=m)
    mix=.99*G+.01*((1-c)*np.eye(n)+c)
    err=abs(mix[i,j]-G[i,j]).max()
    eig=np.linalg.eigvalsh(mix)
    assert eig.min()>0 and err<1e-12
    return dict(name=name,n=n,edges=m,degree=2*m//n,reference=int(np.sum(np.linalg.eigvalsh(G)>1e-8)),c=c,
                minimum_dimension_bound=d,margin=eig[0],error=err)
if __name__=='__main__':
    X=roots(4)
    E=np.argwhere(np.triu(np.isclose(X@X.T,.5),1))
    print(json.dumps(dict(graphs=[trial(k,G) for k,G in graphs()],extra24=[search(X,E,2,s)[2] for s in range(4)]),indent=2))
