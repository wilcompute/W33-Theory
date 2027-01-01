"""Reversible microscopic record network and its exact compressed generator."""
import numpy as np,json
from pathlib import Path
from scipy.linalg import expm
def lump(N):
    # symmetric complete bipartite exchange with equal total rate product
    idx=np.repeat(np.arange(len(N)),N)
    T=np.eye(len(N))[idx]/np.sqrt(N)
    W=(abs(idx[:,None]-idx)==1)/np.sqrt(N[idx,None]*N[idx])
    L=np.diag(W.sum(1))-W
    H=T.T@L@T
    assert np.allclose(L@T,T@H)
    r=np.sqrt(N)
    target=np.diag((np.r_[r[1:],0]+np.r_[0,r[:-1]])/r)-np.eye(len(N),k=1)-np.eye(len(N),k=-1)
    assert np.allclose(H,target)
    return float(abs(L@T-T@H).max())
def tree(b,d):
    N=b**np.arange(d+1)
    names=np.repeat(np.arange(len(N)),N)
    T=np.eye(len(N))[names]/np.sqrt(N)
    L=np.zeros((len(T),)*2)
    for j in range(1,len(T)):
        i=(j-1)//b
        L[i,i]+=1
        L[j,j]+=1
        L[i,j]=L[j,i]=-1
    L/=np.sqrt(b)
    H=T.T@L@T
    assert np.allclose(L@T,T@H)
    assert np.allclose(np.diag(H,1),-1)
    U=expm(-.7*L)
    assert np.allclose(U,U.T)
    assert np.allclose(U@T,T@expm(-.7*H))
    return float(abs(L@T-T@H).max())
def long(b):
    n=161
    pi=np.exp(np.arange(n)*np.log(b))
    pi/=pi.sum()
    a=np.sqrt(b)
    Q=a*np.eye(n,k=-1)+np.eye(n,k=1)/a
    Q-=np.diag(Q.sum(0))
    assert np.allclose(Q*pi,(Q*pi).T)
    runs=[]
    for t in (1,20,80,1000):
        w=expm(t*Q)[:,0]
        w=np.maximum(w,0)
        assert abs(w.sum()-1)<1e-10
        clock=np.bincount(np.arange(n)%20,weights=w)
        x=np.arange(n)@w
        H=-w@np.log(w+1e-300)+x*np.log(b)
        runs.append([t,float(x),float(H),float(abs(clock@np.exp(2j*np.pi*np.arange(20)/20)))])
    assert np.diff(np.array(runs)[:,2]).min()>-1e-8
    return runs
out=dict(lump=lump(np.array([5,7,4,10,9])),tree=[tree(2,7),tree(3,4)],runs={b:long(b) for b in [1,2,3]})
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
