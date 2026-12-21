"""Find logical linear Clifford lifts by solving all subspace transport equations."""
from marked_peres import reduce_rows
from eta_flags import isos,lines,build,image
from pathlib import Path
from collections import Counter
import json
import numpy as np

def kernel(a):
    r=reduce_rows(a)
    cols=(r!=0).argmax(1)
    free=sorted(set(range(a.shape[1]))-set(cols))
    basis=np.eye(a.shape[1],dtype=int)[free]
    basis[:,cols]=-r[:,free].T
    return basis%3

def data():
    f=Path(__file__).parent
    d=json.loads((f/"marked_peres.json").read_text())
    C=[np.array([list(map(int,r)) for r in d["generators"][i]]) for i in d["ray_code_ids"]]
    S=reduce_rows(kernel(np.vstack(C)))
    assert len(S)==3
    cols=(S!=0).argmax(1)
    def mod(a):
        return reduce_rows(a-a[:,cols]@S)
    B=mod(kernel(S))
    piv=(B!=0).argmax(1)
    Q=[mod(a)[:,piv] for a in C]
    assert all(q.shape==(3,6) for q in Q)
    return S,B,Q

def main():
    S,B,Q=data()
    f=Path(__file__).parent
    side=json.loads((f/'reye_intersections.json').read_text())[0]
    m=next(isos(lines,side))
    _,t,h,_,_=build()
    def keep(g,c):
        return {image(g,image(m,x)) for x in c}=={image(m,x) for x in c}
    reps={}
    eye=np.eye(6,dtype=int)
    for g in isos(side,side):
        if not keep(g,h) or not keep(g,t):continue
        # row vector convention q M annihilates the kernel of q'
        eq=np.vstack([np.kron(Q[i],kernel(Q[g[i]])) for i in range(12)])
        sol=kernel(eq)
        assert len(sol)==1
        M=sol.reshape(6,6)
        assert len(reduce_rows(M))==6
        lookup={reduce_rows(q).tobytes():i for i,q in enumerate(Q)}
        p=tuple(lookup[reduce_rows(q@M).tobytes()] for q in Q)
        assert p[:12]==g
        reps[p]=M
    assert len(reps)==96
    mats=[s*M%3 for M in reps.values() for s in (1,-1)]
    def ordm(a):
        p=eye
        for n in range(1,193):
            p=p@a%3
            if np.array_equal(p,eye):return n
        raise ValueError
    # -I belongs to the commutator subgroup iff this central double cover cannot split.
    def key(a):return (a%3).tobytes()
    allkeys={key(a) for a in mats}
    assert len(allkeys)==192
    assert all(key(x@y) in allkeys for x in mats for y in mats)
    anti=[(i,j) for i,x in enumerate(mats) for j,y in enumerate(mats) if not ((x@y+y@x)%3).any()]
    print(json.dumps(dict(orders=dict(Counter(map(ordm,mats))),anticommuting=len(anti),
        example=[mats[k].tolist() for k in anti[0]] if anti else None,
        basis=B.tolist(),seed=S.tolist(),actions=[(p,M.tolist()) for p,M in reps.items()])))
if __name__=='__main__':main()
