from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from toe_pass13151_rule import World,sphere
from scipy.spatial import ConvexHull
import numpy as np
def model(n,seed):
    if n==120:
        from toe_pass13148_dent import cell600
        x=cell600()
        X=np.asarray(x[0] if isinstance(x,tuple) else x,float)
        X=X/np.linalg.norm(X,axis=1)[:,None]
        T=ConvexHull(X).simplices
    else:X,T=sphere(n,seed)
    w=World(T,n);i,j=w.E.T
    l=2*np.arcsin(np.linalg.norm(X[i]-X[j],axis=1)/2)
    H=w.second(l);H=(H+H.T)/2
    A=np.eye(n)[i]+np.eye(n)[j]
    P=np.tan(l[:,None]/2)*A
    return X,w,l,H,P
def polar(X,w,l):
    n=len(X)
    Y=np.linalg.solve(X[w.T],np.ones((len(w.T),4,1)))[...,0]
    W=np.zeros((n,n))
    for k,(i,j) in enumerate(w.E):
        U=Y[np.any(w.id==k,axis=1)]
        b=np.linalg.svd(U-U.mean(axis=0),full_matrices=False)[2][:2].T
        area=ConvexHull(U@b).volume
        W[i,j]=W[j,i]=area/np.sin(l[k])
    np.fill_diagonal(W,-np.sum(W*(X@X.T),axis=1))
    return W

def check(n,seed):
    X,w,l,H,P=model(n,seed)
    i,j=w.E.T
    W=polar(X,w,l); C=P.T@H@P
    S=np.eye(n)[i]+np.eye(n)[j]; old=S*l[:,None]/2
    e=np.linalg.eigvalsh(H)
    counts=[int(sum(e>1e-7)),int(sum(e< -1e-7)),int(sum(abs(e)<=1e-7))]
    assert counts==[n-5,w.m-4*n+11,3*n-6]
    error=float(abs(C+2*W).max())
    assert error<1e-6
    return dict(n=n,seed=seed,pairs=w.m,signature=counts,dual_error=error,
        arc_leak=float(abs(H@old@X).max()),chord_leak=float(abs(H@P@X).max()),
        min_weight=float((-C.sum(axis=1)).min()),old_negative=int(sum(np.linalg.eigvalsh(old.T@H@old)<-1e-7)))
if __name__=='__main__':print(json.dumps([check(n,1) for n in (12,24,60,100,120,150,200)],indent=2))
