"""Exact characteristic-zero obstruction via full column rank after reduction."""
import numpy as np,json
from itertools import combinations_with_replacement
from pathlib import Path
lines=json.loads(Path(__file__).with_name('toe_20261217_dark_tetra.json').read_text())['lines']
B=np.array([[int(a in c) for c in lines] for a in range(40)])
A=B@B.T-4*np.eye(40,dtype=int)
P=8*np.eye(40,dtype=int)-4*A+1
assert not (B.T@P).any()
def proof(p):
    def kernel(M):
        # A subset of original rows spans the equations after reduction.
        # The selected pivots are units in the localization at p.
        R=M.copy()%p
        piv=[]
        for k in range(R.shape[1]):
            h=len(piv)
            nz=np.flatnonzero(R[h:,k])
            if not len(nz):continue
            R[[h,h+nz[0]]]=R[[h+nz[0],h]]
            R[h]=R[h]*pow(int(R[h,k]),-1,p)%p
            col=R[:,k].copy()
            col[h]=0
            R=(R-col[:,None]*R[h])%p
            piv.append(k)
            if h+1==len(R):break
        free=sorted(set(range(M.shape[1]))-set(piv))
        K=np.eye(M.shape[1],dtype=int)[:,free]
        K[piv]=-R[:len(piv),free]%p
        assert not (M@K%p).any()
        return K,piv
    N=kernel(B.T)[0]
    assert N.shape==(40,15) and len(kernel(P)[1])==15
    S=[]
    for i,j in combinations_with_replacement(range(15),2):
        t=np.outer(N[:,i],N[:,j])
        S.append((t+t.T)%p)
    S=np.array(S)
    D=kernel(S[:,(A+np.eye(40))>0].T)[0]
    assert D.shape==(120,20)
    F=np.concatenate([((P*pow(9,-1,p))%p)[None],(D.T@S.reshape(120,-1)%p).reshape(20,40,40)])
    i,j=np.triu_indices(21)
    def equations(c):
        W=np.einsum('aij,bjk->abik',F[:,:,c],F[:,c,:])%p
        W[0]-=4*pow(3,-1,p)*F
        return ((W[i,j]+(i!=j)[:,None,None]*W[j,i])%p).reshape(231,-1).T
    # Restrict both outside indices to independent rows of N.
    ids=kernel(N.T)[1]
    eq=[]
    for c in lines:
        W=equations(c).reshape(40,40,231)
        eq.append(W[ids][:,ids].reshape(-1,231))
    Q=kernel(np.vstack(eq))[0]
    assert Q.shape==(231,7)
    R=np.zeros((21,21,7),dtype=int)
    R[i,j]=R[j,i]=Q
    U=np.einsum('ijl,ka->ijkla',R,np.eye(21,dtype=int))
    ranks=len(kernel((U-U.swapaxes(1,2)).reshape(-1,147))[1])
    assert ranks==147
    return dict(prime=p,gram_parameters=20,quadratic_rank=224,cubic_rank=ranks)
if __name__=='__main__':
    rows=[proof(p) for p in (101,1009)]
    print(rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
