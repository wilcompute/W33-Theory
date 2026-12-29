"""Finite history of the gauge-neutral matter model with counted unitary ticks."""
import numpy as np,json
from scipy.sparse.linalg import expm_multiply
from world import build
def run():
    S,D,F=build(3,slice(1,6))
    A=-.25j*(D+F+F.T)
    v=np.zeros((len(S),5))
    v[S.index((0,(0,)*3,(0,)*3,0)),0]=1
    states=expm_multiply(A,v.ravel(),start=0,stop=48,num=49)
    history=states/7
    # D_n= <n+1| x I - <n| x U, propagation Hamiltonian D^dagger D
    residual=history[1:]-expm_multiply(A,history[:-1].T).T
    back=expm_multiply(-A,states[-1]*1, start=0,stop=48,num=49)
    # Trace out the whole medium. Check finite memory readout at clock cuts.
    probs=[np.linalg.norm(v.reshape(-1,2,5)[:,1,:])**2 for v in states]
    entropy=-sum(x*np.log2(x) for x in np.linalg.eigvalsh(history@history.conj().T) if x>1.e-14)
    assert np.linalg.norm(residual)<1e-11 and np.max(abs(back-states[::-1]))<1e-10
    return dict(history_dimension=history.size,propagation_norm=np.linalg.norm(residual),
                reverse_error=np.max(abs(back-states[::-1])),peak_write=max(probs),clock_entropy=entropy)
if __name__=='__main__':print(json.dumps(run(),indent=2))
