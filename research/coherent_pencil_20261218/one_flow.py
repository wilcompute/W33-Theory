"""Find small primitive idempotents whose centered orbit spans the whole Albert trace kernel."""
from cubic_rigidity import *
def run():
    J,N=product();I=np.r_[1,1,1,np.zeros(24,int)]
    groups=list(actions())
    hist=[];hits=[];spectra=Counter()
    for n in range(1,7):
        batch=[]
        for ix in itertools.combinations(range(16),n):
            x=np.zeros(16,int);x[list(ix)]=1;a,b=x.reshape(2,8)
            y=np.r_[a@a,b@b,1,octmul(a,b*np.r_[1,-np.ones(7,int)]),x]
            assert np.array_equal(y@(y@J.reshape(27,-1)).reshape(27,27),2*(n+1)*y)
            batch.append(3*y-(n+1)*I)
        ranks=np.linalg.matrix_rank(np.einsum('bi,gij->bgj',batch,groups[0],optimize=True))
        hist.append(dict(n=n,max=int(max(ranks)),full=int(sum(ranks==26))))
        for idx in np.where(ranks==26)[0]:
            X=batch[idx]
            if all(rank(map(sparse,X@G))==26 for G in groups):
                hits.append(X)
                y=(X+(n+1)*I)//3
                v=np.r_[y[0]-y[1],2*y[3:11]]
                spectra[int(n*n-v[[0,1,3]]@v[[0,1,3]])]+=1
        if hits:
            X=hits[0]
            return dict(binary_chart=hist,centered=X.tolist(),point=((X+(n+1)*I)//3).tolist(),rank=26,
                        witnesses=[((z+(n+1)*I)//3).tolist() for z in hits],all_four=len(hits),marked_mass_squared=spectra)
    raise ValueError(hist)
if __name__=='__main__':print(json.dumps(run(),indent=2))
