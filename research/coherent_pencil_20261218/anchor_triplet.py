"""Construct the S4 quotient from matched ray contrasts and locate its two triplets."""
import json,itertools
from collections import Counter
from pathlib import Path
import numpy as np
from tomo_transport import close

def read(n):return json.loads(Path(n+'.json').read_text(encoding='utf-8-sig'))

def run():
    G=close([tuple(i-1 for i in g) for g in read('octa_action')['generators']])
    obj=read('ray_coordinates')['coordinates']
    blocks=read('invariant_codes')['common_anchors']
    anchor=[tuple(sorted(v for v,d in Counter(i for b in o for i in b).items() if d==4)) for o in obj]
    X=np.zeros((24,3),int)
    for j,pairs in enumerate(blocks):
        low=[min(p[i] for p in pairs) for i in range(2)]
        for a in map(tuple,pairs):
            for i,b in enumerate(anchor):
                if b==a:X[i,j]=(-1)**sum(u!=v for u,v in zip(a,low))
    assert np.array_equal(X.T@X,8*np.eye(3,dtype=int))
    lines=[(1,i,j) for i,j in itertools.product([-1,1],repeat=2)]
    def act(g,o):return sorted(sorted(g[i] for i in b) for b in o)
    perms=set();image=set();signs=Counter()
    inner=np.zeros((2,3),int)
    for g in G:
        p=[obj.index(act(g,o)) for o in obj]
        M=X.T@X[p]//8
        assert np.array_equal(X@M,X[p])
        assert np.prod(M[M!=0])==1
        image.add(tuple(M.ravel()))
        d=round(np.linalg.det(M))
        signs[d]+=1
        def line(v):
            w=M@v
            return lines.index(tuple(w*w[0]))
        perms.add(tuple(map(line,lines)))
        fixed=[sum(i==v for i,v in enumerate(g)),sum(i==v for i,v in enumerate(p)),sum(abs(M).diagonal())]
        inner+=np.outer([np.trace(M),d*np.trace(M)],fixed)
    assert len(image)==len(perms)==24 and not (inner%192).any()
    assert np.array_equal(inner//192,[[0,1,0],[0,0,0]])
    return dict(order=len(G),image=len(image),kernel=len(G)//len(image),determinants=dict(signs),
                columns=['rays','relations','common_octads'],rows=['contrast','det_times_contrast'],
                multiplicities=(inner//192).tolist(),contrast=X.tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))