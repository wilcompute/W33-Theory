"""Graph competition with a fixed number of spinless fermions and edge cost."""
import numpy as np,json,random
def connected(A):
    S={0}
    while True:
        T=S.union(*[set(np.flatnonzero(A[i])) for i in S])
        if T==S:return len(T)==len(A)
        S=T
def ring(n):
    I=np.eye(n)
    return sum(np.roll(I,i,axis=0) for i in [-3,-2,-1,1,2,3])
def shuffle(A,seed):
    rng=random.Random(seed)
    A=A.copy()
    edges=list(zip(*np.nonzero(np.triu(A))))
    for _ in range(20*len(edges)):
        i,j=rng.sample(range(len(edges)),2)
        a,b=edges[i];c,d=edges[j]
        if rng.randrange(2):c,d=d,c
        if len({a,b,c,d})<4 or A[a,c] or A[b,d]:continue
        A[a,b]=A[b,a]=A[c,d]=A[d,c]=0
        A[a,c]=A[c,a]=A[b,d]=A[d,b]=1
        edges[i]=(a,c);edges[j]=(b,d)
    return A
def run():
    A=np.zeros((32768,6,6))
    i,j=np.triu_indices(6,1)
    A[:,i,j]=A[:,j,i]=(np.arange(len(A))[:,None]>>np.arange(15))&1
    E=np.linalg.eigvalsh(-A).cumsum(axis=1)
    m=A.sum(axis=(1,2))/2
    picks=[]
    for f in [1,2,3]:
        for c in [0,.1,.25,.5,.75]:
            X=E[:,f-1]+c*m
            ids=np.flatnonzero(X<X.min()+1e-9)
            picks.append(dict(f=f,c=c,E=float(X.min()),ties=len(ids),
                         connected=sum(connected(A[k]) for k in ids),sizes=sorted(set(map(int,m[ids])))))
    rows=[]
    for L in [4,6,8]:
        n=L**3
        I=np.eye(n).reshape(L,L,L,n)
        cube=sum(np.roll(I,d,axis=k) for k in range(3) for d in [-1,1]).reshape(n,n)
        graphs=[ring(n),cube]+[shuffle(cube,i) for i in range(8)]
        assert all(connected(G) and (G.sum(axis=0)==6).all() for G in graphs)
        V=np.array([np.linalg.eigvalsh(-G).cumsum() for G in graphs])/n
        for f in [3,n//8,n//4,n//2]:
            x=V[:,f-1]
            rows.append(dict(L=L,f=f,ring=float(x[0]),cube=float(x[1]),random_min=float(min(x[2:])),
                             random_mean=float(np.mean(x[2:])),winner=['ring','cube','random'][min(2,int(x.argmin()))]))
    return dict(atlas=picks,regular=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
