import numpy as np
from itertools import product
from scipy.linalg import svdvals
import json
S=np.eye(9).reshape(3,3,3,3).transpose(1,0,2,3).reshape(9,9)
def apply(a,U,i,j):
    b=np.moveaxis(a,(i,j),(0,1))
    return np.moveaxis((U@b.reshape(9,-1)).reshape(b.shape),(0,1),(i,j))
def main():
    rows=[]
    for t in [0,.01,.1,.5,1]:
        n=3;a=np.zeros((3,)*(2*n+1),complex)
        for xs in product(range(3),repeat=n):a[tuple(v for x in xs for v in (x,x))+(0,)]=3**(-n/2)
        U=np.sqrt(1-t)*np.eye(9)+1j*np.sqrt(t)*S
        for k in range(n):a=apply(a,U,2*k+1,2*n)
        v=a.reshape(3**(2*n),3);J=v@v.conj().T;A=J.reshape((9,)*6)
        T=J.reshape((3,)*12);tr=np.trace(T,axis1=5,axis2=11).reshape(81,3,81,3);p=np.trace(tr,axis1=1,axis2=3)
        err=np.max(abs(tr.reshape(243,243)-np.kron(p,np.eye(3)/3)))
        ranks=[]
        for k in [1,2]:
            perm=list(range(k))+list(range(3,3+k))+list(range(k,3))+list(range(3+k,6))
            M=A.transpose(perm).reshape(81**k,81**(3-k));s=svdvals(M)
            ranks.append([int(np.sum(s>1e-10)),float(s[8]),float(s[9])])
        assert err<1e-12 and all(r[0]==(1 if t==0 else 9) for r in ranks)
        rows.append(dict(t=t,causal_residual=float(err),cuts=ranks))
    return rows
if __name__=='__main__':print(json.dumps(main(),indent=2))
