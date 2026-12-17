import numpy as np
from itertools import combinations
from collections import Counter
import json
from pathlib import Path

def run():
    d=json.loads(Path(__file__).with_name('toe_20261216_cubic_memory.json').read_text())
    V=d['paulis']
    q=lambda x:((x&21)&(x>>1)).bit_count()%2
    S=np.eye(28,dtype=int)-np.array([[(-1)**q(x^y) for y in V] for x in V])
    I=np.array(list(combinations(range(28),6)),dtype=np.int16)
    H=S[I[:,:,None],I[:,None,:]]
    J=I[np.all(H@H==5*np.eye(6),axis=(1,2))]
    j=J[0]
    H=None
    import toe_20261216_adjoint_switch as e
    a=e.idx[(0,0,0,0,0,0,3,-3,0)]
    D=2*e.R[d['roots']]-e.R[a]
    W=D[j]
    A=W@W.T//18-3*np.eye(6,dtype=int)
    B=W.T@(3*np.eye(6,dtype=int)-A)@A@W # /72
    assert len(J)==12096
    # Orbit under actual E7 reflections in a-perp
    roots=[r for r in range(240) if r<e.opp[r] and not e.dot[a,r]]
    maps=[]
    for r in roots:
        d0=D-(D@e.R[r]//9)[:,None]*e.R[r]
        maps.append(tuple(np.argmax(abs(d0@D.T),axis=1).tolist()))
    seen={tuple(j)}
    queue=list(seen)
    for t in queue:
        for p in maps:
            u=tuple(sorted(p[i] for i in t))
            if u not in seen:
                seen.add(u)
                queue.append(u)
    assert seen==set(map(tuple,J))
    assert len(set(np.bitwise_xor.reduce(np.array(V)[J],axis=1)))==63
    b,=[r for r in roots if not (W@e.R[r]).any()]
    U=e.R[[b,a]]
    answer=[]
    for x,y in [(s*i,t*(3-i)) for s in [1,-1] for t in [1,-1] for i in (1,2)]:
        T=B+4*U.T@np.array([[x,y],[y,-x]])@U
        assert np.array_equal(e.R@T@T,5*72**2*e.R)
        G=e.R@T@e.R.T
        if ((G+648*e.dot)%1296).any():continue
        assert set(G.diagonal())=={-1296,1296}
        assert set(np.where((D@T@D.T).diagonal()==5*18*72)[0])==set(j)
        lo=G.diagonal()<0
        # golden partner of a short projected root
        Y=e.R[lo]@(72*np.eye(9,dtype=int)+T)
        assert not (Y%144).any()
        assert set(map(tuple,Y//144))==set(map(tuple,e.R[~lo]))
        # On the small shell twice the normalized inner product is
        # (5*d+g+(d+g)*sqrt(5))/4, with d=<r,s>, g=<r,Ts>
        d0=e.dot[lo][:,lo]
        g=G[lo][:,lo]//648
        assert np.all(g*648==G[lo][:,lo])
        P=5*d0+g
        Q=d0+g
        edge=(P==2)&(Q==2)
        assert (edge.sum(axis=0)==12).all()
        assert np.trace(edge.astype(int)@edge@edge)==7200
        # projective reflection in r acts by paired commuting root reflections
        for r,p in zip(e.R[lo],Y//144):
            assert r@p==0
            im=e.R[lo]-(e.R[lo]@r//9)[:,None]*r-(e.R[lo]@p//9)[:,None]*p
            assert set(map(tuple,im))==set(map(tuple,e.R[lo]))
        answer.append([x,y])
    assert answer==[[1,2],[1,-2]]
    return dict(sextets=len(J),reference=j.tolist(),axes=[b,a],extensions=answer,
                operators=2*len(J),shells=[120,120],edges=720,triangles=1200)
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
