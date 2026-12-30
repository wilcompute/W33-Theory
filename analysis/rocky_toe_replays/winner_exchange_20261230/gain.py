"""Verify the block triangular proof of clock-first stability."""
from contest import np,json
from dual import model
from scipy.linalg import null_space,eigvalsh
def trial(n):
    X,w,l,H,P=model(n,1)
    C=P.T@H@P
    weight=-C.sum(1)
    K=H-H@P@np.linalg.pinv(C,hermitian=True,rcond=1e-10)@P.T@H
    i,j=w.E.T
    B=P@np.diag(weight.mean()/weight)@(np.eye(n)[i]-np.eye(n)[j]).T
    # Work on the quotient by placements
    e,V=np.linalg.eigh(H); Q=V[:,abs(e)>1e-7]
    G=Q.T@B
    U=np.linalg.svd(G,full_matrices=False)[0][:,:n-5]
    W=null_space(U.T)
    R=Q@np.c_[U,W]
    a=n-5
    score=R.T@B@B.T@H@R
    base=R.T@K@R
    leak=max(abs(score[a:]).max(),abs(base[:,:a]).max())
    trade=np.linalg.eigvals(score[:a,:a])
    slow=eigvalsh(base[a:,a:])
    assert min(trade.real)>0 and abs(trade.imag).max()<1e-7
    assert leak<1e-7 and abs(slow[-1])<1e-7 and slow[-2]<-1e-7
    return dict(n=n,leak=leak,slow_max=slow[-2],swap_min=trade.real.min(),
                waves=int((slow<-1e-7).sum()),scale=slow[-1])
if __name__=='__main__':print(json.dumps([trial(n) for n in (12,24,60,100,120)],indent=2))
