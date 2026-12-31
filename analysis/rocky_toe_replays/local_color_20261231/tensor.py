"""Independent bridge readout on 6^6 matter amplitudes using physical swaps."""
from bridge import *
from physical import code

def test():
    K=code().reshape([2]+[3,2]*6)
    def project(T,t,offset):
        R=np.zeros_like(T)
        for perm in permutations(range(3)):
            order=list(range(13))
            axes=[1+2*i+offset for i in t]
            for i,j in enumerate(perm):order[axes[i]]=axes[j]
            parity=sum(perm[i]>perm[j] for i,j in combinations(range(3),2))
            R+=T.transpose(order)*((-1)**parity if not offset else 1)
        return R/6
    rows=[]
    for a,b in combinations(range(1,6),2):
        t=(0,a,b)
        C=project(K,t,0)
        W=project(K,t,1)
        CW=project(W,t,0)
        worst=0.
        for M,V in zip(sectors(t),(C-CW,CW,K-C-W+CW,W-CW)):
            D=V.reshape(2,-1)
            worst=max(worst,float(np.max(abs(D@D.T-np.array(M,dtype=float)))))
        assert worst<1e-12
        rows.append(dict(cut=t,residual=worst))
    return rows
if __name__=='__main__':print(json.dumps(test(),indent=2))
