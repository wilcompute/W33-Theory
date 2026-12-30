from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'chord_exchange_20261230'))
from dual import model
import numpy as np
def problem(X,E):
    n=len(X); i,j=E.T;m=len(i)
    g=(X[i]*X[j]).sum(1)[:,None]
    def derivative(Y,base=False):
        a=np.zeros((m,n,Y.shape[1]))
        a[np.arange(m),i]=g*Y[i]-Y[j]
        a[np.arange(m),j]=g*Y[j]-Y[i]
        return a.reshape(m,-1)
    A=derivative(X)
    def blocks(Y):
        J=derivative(Y)
        return J,.5*J@Y.ravel()
    return A,blocks
def search(X,E,r,seed):
    A,blocks=problem(X,E)
    n=len(X); m=len(E)
    B=np.linalg.svd(A,full_matrices=True)[0][:,3*n-6:]
    Y=np.random.default_rng(seed).normal(size=(n,r))
    Y-=X@np.linalg.lstsq(X,Y,rcond=None)[0]
    Y/=np.linalg.norm(Y)
    for k in range(60):
        J,f=blocks(Y); err=np.linalg.norm(B.T@f)
        if err<1e-13:break
        M=B.T@J
        d=np.linalg.lstsq(M,B.T@f,rcond=1e-10)[0]
        Y-=d.reshape(Y.shape)
        Y/=np.linalg.norm(Y)
    u=-np.linalg.lstsq(A,f,rcond=1e-10)[0]
    sv=np.linalg.svd(np.c_[A,J],compute_uv=False)
    return Y,u,[n,r,seed,k,float(err),float(sv[-1]),float(np.linalg.norm(1/sv))]

def setup():
    X,w,*_=model(120,1)
    return X,w,*problem(X,w.E)
if __name__=='__main__':
    X,w,A,blocks=setup()
    Y,u,row=search(X,w.E,4,17)
    print(row,abs(Y).max(),abs(u).max())
    S=10**12
    Path(__file__).with_name('candidate.json').write_text(json.dumps(dict(Y=np.rint(S*Y).astype(np.int64).tolist(),u=np.rint(S*u).astype(np.int64).tolist())))
