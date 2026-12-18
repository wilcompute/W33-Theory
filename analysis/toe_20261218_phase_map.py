"""Multi-coupling anneal. Outputs feasible witnesses only."""
from toe_20261218_anneal import B,weights,np,json,Path
from numba import njit
@njit
def sweep(inc,B,w0,k,seed):
    np.random.seed(seed)
    best=100000
    win=np.zeros(len(w0),np.int64)
    for trial in range(42):
        x=2*np.random.randint(0,2,216)-1
        w=w0.copy()
        for j in range(len(B)):
            for e in B[j]:w[j]*=x[e]
        for tick in range(200):
            T=3*(4+k)*(.01**(tick/200))
            for i in np.random.permutation(216):
                s=0
                for j in inc[i]:
                    s+=w[j]*(k if abs(w[j])>1 else 4)
                if np.random.random()*(1+np.exp(s/T))<1:
                    for j in inc[i]:w[j]=-w[j]
            loss=0
            for v in w:
                if v<0:loss+=k if v==-4 else 4
            if loss<best:
                best=loss
                win=w.copy()
    return win
inc=np.array([np.flatnonzero((B==i).any(1)) for i in range(216)])
out=[]
for k in [16,32,8,4,64,12,20,24,48,128]:
    w=sweep(inc,B,weights,k,831+k)
    row=dict(coupling=k/4,U=int((w==-1).sum()),H=int((w==-4).sum()))
    print(row,flush=True)
    row.update(neg=np.flatnonzero(w<0).tolist())
    out.append(row)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out))
