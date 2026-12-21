"""Test propagation per event, a coherent walk per layer, and path dependence."""
from event_vacuum import cycles
from intrinsic_schedule import step,trace
from exchange_control import moves
import numpy as np,json
from collections import Counter

def main():
    winds=Counter()
    for orbit in cycles():
        events=[step(tuple(map(int,x)))[0] for x in orbit]
        inc=[(b[0]-a[0])%12 for a,b in zip(events,events[1:]+events[:1])]
        assert set(inc)=={0,1,2}
        h=int(orbit[0]@((-1)**np.arange(12))%3)
        winds[str((h,)+tuple(inc.count(i) for i in range(3)))]+=1
        assert sum(inc)==60 and inc.count(0)==(24 if h==0 else 30)
    speeds=[]
    for K in [[1,1],[3,1],[5,1],[2]*5,[4]*8,[12]*8]:
        L,x=trace(K)
        n=len(x)
        displacement=sum((b[0]-a[0])%n for a,b in zip(L,L[1:]+[step(x)[0]]))
        assert displacement==n-2
        speeds.append([n,len(L),displacement])
    q=-.5+1j*np.sqrt(3)/6
    C=np.eye(3)+q*np.ones((3,3))
    # Add an internal equal-pair sector and condition the legal shift on its color.
    rows=[]
    for v in [[-1,0,1],[-1,1,1]]:
        B=np.array([[1,-1,0],[1,1,-2]],float).T/np.sqrt([2,6])
        slopes=np.linalg.eigvalsh(B.T@np.diag(v)@B)
        k=1e-5
        U=np.diag(np.exp(1j*k*np.array(v)))@C
        assert np.allclose(U.conj().T@U,np.eye(3))
        small=sorted(np.angle(z)/k for z in np.linalg.eigvals(U) if abs(z-1)<.1)
        assert np.max(abs(slopes-small))<1e-5
        rows.append([v,slopes.tolist(),small])
    curvature=[]
    A=list(moves(2))
    for i,j in [(0,1),(1,2),(0,2)]:
        a,b=A[i],A[j]
        W=a@b@a@a@b@b%3
        assert np.array_equal(a@b@a%3,b@a@b%3) if j==i+1 else np.array_equal(a@b%3,b@a%3)
        W2=W@W%3
        assert np.array_equal(W2[:2,:2],((-1 if j==i+1 else 1)*np.eye(2))%3)
        assert np.array_equal(W2@W2%3,np.eye(3))
        curvature.append([i,j,W.tolist(),W2.tolist()])
    # Proper cubic rotations by pi about a coordinate axis.
    # On the six directed axes this fixes two. Remove the constant.
    R=np.diag([-1,-1,1])
    tr_tensor=int((np.trace(R)**2+np.trace(R@R))//2-1)
    assert tr_tensor==1
    # Quarter-turn distinguishes the two reps (both fix two directed axes).
    Q=np.array([[0,-1,0],[1,0,0],[0,0,1]])
    tr_quarter=int((np.trace(Q)**2+np.trace(Q@Q))//2-1)
    assert tr_quarter==-1
    print(json.dumps(dict(twelve_hops=winds,passes=speeds,walk=rows,
        commutators=curvature,quarter_turn_characters=[1,tr_quarter])))
if __name__=='__main__':main()
