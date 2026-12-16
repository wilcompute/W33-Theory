"""Test the phase-sensitive braid law and compile its exact correction."""
from pathlib import Path
import numpy as np,json
import toe_20261216_adjoint_switch as e
W=np.array([[e.idx[tuple(x)] for x in e.R-e.dot[i,:,None]*e.R[i]] for i in range(240)])
# Powers of i for a pi/2 pulse of M_a-M_-a, on root input b.
P=np.zeros_like(W)
P[abs(e.dot)==2]=2
P[e.dot==-1]=(-e.eps[e.dot==-1])%4
P[e.dot==1]=e.eps[e.opp,:][e.dot==1]%4
assert np.all(W[np.arange(240)[:,None],W]==np.arange(240))
def braid(p):
    counts=np.zeros(4,dtype=np.int64)
    example=None
    for a in range(240):
        # R12 R23 R12 vs R23 R12 R23, common phase on (a,b) cancels.
        d=(p[a,None,:]+p[W[a,:,None],W[a,None,:]]-p-p[a,W])%4
        counts+=np.bincount(d.ravel(),minlength=4)
        if example is None and d.any():
            b,c=np.argwhere(d)[0]
            example=list(map(int,[a,b,c,d[b,c]]))
    return counts.tolist(),example
def run():
    h=e.optical()
    H=np.zeros((248,248))
    for i,j,v in h['real_links']:H[i,j]=H[j,i]=v
    from scipy.linalg import expm
    U=expm(-.5j*np.pi*H)
    a=h['extra_root']
    assert np.max(abs(U[W[a],range(240)]-1j**P[a]))<1e-12
    # Branch correction applied BEFORE the switch. A common label gauge
    # would conjugate both braid words and cannot remove a discrepancy.
    correction=(-P)%4
    raw=braid(P)
    fixed=braid((P+correction)%4)
    # Obstruction: every binary sign trim preserves the odd discrepancy count.
    desired=e.dot%4
    signs=(desired-P)%4
    assert set(signs.ravel())=={0,2}
    signed=braid((P+signs)%4)
    assert sum(signed[0][1::2])==sum(raw[0][1::2])==240*112**2
    assert fixed[0]==[240**3,0,0,0]
    for k in range(240):
        assert np.array_equal(W[k,W],W[W[k,:,None],W[k,None,:]])
    ans=dict(dot_trial=signed,sign_flips=int(np.count_nonzero(signs)),sign_row=signs[a].tolist(),raw=raw,corrected=fixed,pulse_row=a,correction_row=correction[a].tolist(),
             correction_counts=np.bincount(correction.ravel()).tolist())
    print(signed,ans["sign_flips"],raw,fixed,ans['correction_counts'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':run()
