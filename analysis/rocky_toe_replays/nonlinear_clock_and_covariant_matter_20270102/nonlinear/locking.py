"""Correlated layer readiness vs collective clock gap in actual local transverse Ising switch."""
import numpy as np,math,json
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from pathlib import Path
from fractions import Fraction as F
def history(r):
    N=1<<r
    DP=[F(0)]*N;DP[0]=F(1)
    for mask in range(1,N):
        val=sum(DP[mask^(1<<i)]for i in range(r)if mask>>i&1)
        if mask!=N-1:
            boundary=sum(((mask>>i)^(mask>>(i+1)))&1 for i in range(r-1))
            val/=boundary
        DP[mask]=val
    assert DP[-1]==2**(r-1)
    return str(DP[-1])
def physical(r,J,K):
    N=1<<r;d=np.array([2*K*(((s^(s>>1))&((1<<(r-1))-1)).bit_count()) for s in range(N)])
    rows=list(range(N));cols=list(range(N));data=list(d)
    for i in range(r):
        rows.extend(range(N));cols.extend([s^(1<<i)for s in range(N)]);data.extend([-J]*N)
    H=coo_matrix((data,(rows,cols)),shape=(N,N)).tocsr()
    # ground even, first odd; use two parity sectors separately to preserve small gaps
    R=np.arange(N)^((1<<r)-1);rep=np.arange(N//2)
    def sec(sgn):
        P=coo_matrix((np.r_[np.ones(N//2),np.full(N//2,sgn)]/np.sqrt(2),(np.r_[rep,R[rep]],np.r_[rep,rep])),shape=(N,N//2)).tocsr()
        A=P.T@H@P
        if A.shape[0]<5:e,v=np.linalg.eigh(A.toarray());return e[0],P@v[:,0]
        e,v=eigsh(A,k=1,which='SA',tol=1e-12,v0=np.random.default_rng(42).normal(size=A.shape[0]))
        return e[0],P@v[:,0]
    ep,g=sec(1);em,a=sec(-1)
    D=J*np.eye(r)+K*np.eye(r,k=-1);sv=np.linalg.svd(D,compute_uv=False);gap=2*sv[-1]
    diff=float(em-ep);assert abs(diff-gap)<1e-8
    ready=float(g[0]**2)
    # Matrix element for all-A readout; distinct from sum of independently active clocks.
    m=float(abs(a[0]*g[0]))
    return dict(r=r,J=J,K=K,dim=N,physical_gap=gap,ED_gap=diff,scaled_ED_error=abs(diff-gap),ready=ready,locked_probability=2*ready,readout_low_matrix_element=m,weak_collective_gap=2*K*(J/K)**r)
def main():
    H=[dict(layers=r,shortest_history_weight=history(r))for r in range(2,13)]
    C=[physical(r,ratio,1.)for r in (2,4,6,8,10,12)for ratio in (.1,.3,.7)]
    asym=[]
    for r in (4,8,16,32,64,128):
      for ratio in (.1,.3,.7):
        # Stable inverse scaling: ordinary SVD loses gaps below roundoff.
        # The corner-normalized inverse has entries ∈[0,1], using an
        # alternating sign gauge. ||D^-1||=ratio^-r ||scaled||.
        ij=np.arange(r)[:,None]-np.arange(r)[None,:]
        scaled=np.where(ij>=0,ratio**(r-1-ij),0.)
        norm=np.linalg.svd(scaled,compute_uv=False)[0]
        gap=2*ratio**r/norm
        asym.append(dict(layers=r,J_over_K=ratio,gap=float(gap),leading=2*ratio**r,scaled_inverse_norm=float(norm)))
    out=dict(history=H,actual_spin=C,majorana_gap=asym,scope='Two positions with one active record per layer; local locking is a supplied penalty. Locked product acts as one collective readiness bit, with strongly suppressed switch gap. No general no-go for all correlated layer models.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS local layer lock history, actual parity spectra, Majorana gap')
if __name__=='__main__':main()
