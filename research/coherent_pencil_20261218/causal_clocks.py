"""Event-time no-boost test, coarse null coordinates and history observable rank."""
from history_unitary import histories
from intrinsic_schedule import step
from fractions import Fraction as Q
import json,numpy as np

def main():
    X,F,A=histories()
    words=set()
    for k in range(0,len(X),72):
        w=[step(x)[0][0] for x in X[k:k+72]]
        words.add(min(tuple(w[i:]+w[:i]) for i in range(72)))
    assert len(words)==5
    W=np.array(sorted(words))
    R=[]
    stacked=[]
    for d in range(8):
        C=np.array([np.bincount(12*w+np.roll(w,-d),minlength=144) for w in W])
        stacked.append(C-C[0])
        R.append(int(np.linalg.matrix_rank(C-C[0])))
    # Null-step counts with imposed symmetric cone |dx|<=2 dt.
    # Rational Doppler factor r=2 is only defined integrally on a sublattice.
    T,X0=Q(72),Q(60)
    a,b=T+X0/2,T-X0/2
    P=(a*b)
    assert P==4284
    u,v=a/2,2*b
    assert u*v==P
    assert (u+v)/2!=T
    # Canonical cone only directed 0 <= dx <=2 dt. Recenter x -> x-t.
    p,m=X0,2*T-X0
    print(json.dumps(dict(combined_rank=int(np.linalg.matrix_rank(np.hstack(stacked))),correlation_ranks=R,positive_history=[int(T),int(X0)],
        symmetric_cone_square=int(P),boosted_counts=[int(u),int(v)],
        boosted_time=str((u+v)/2),directed_cone_square=int(p*m))))
if __name__=='__main__':main()
