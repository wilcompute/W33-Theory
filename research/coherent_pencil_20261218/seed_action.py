from marked_peres import reduce_rows,words
import numpy as np,json
from pathlib import Path
from itertools import permutations,product
from collections import Counter

def main():
    d=json.loads(Path(__file__).with_name("marked_peres.json").read_text())
    C=[np.array([list(map(int,r)) for r in a]) for a in d['generators']]
    lookup={a.tobytes():i for i,a in enumerate(C)}
    ids=d["ray_code_ids"]
    t=np.array([[1,1,1,0],[0,1,-1,1]])
    matrices={}
    for q in permutations(range(4)):
        for s in product([1,-1],repeat=4):
            if ((t[:,q]*s)@t.T%3).any():continue
            for b in permutations(range(4)):
                p=tuple(x for i,j,a in zip(q,b,s) for x in (3*i+(a<0),3*i+(a>0),3*j+2))
                matrices[p]=tuple(ids.index(lookup[reduce_rows(C[i][:,p]).tobytes()]) for i in ids)
    from eta_flags import lines,isos,build,image
    _,tetra,hemi,_,_=build()
    side=json.loads(Path(__file__).with_name('reye_intersections.json').read_text())[0]
    maps=list(isos(lines,side))
    def structures(f):
        return tuple(sorted(image(f,c) for c in hemi)),tuple(sorted(image(f,c) for c in tetra))
    lifts={structures(f) for f in maps}
    side_actions={p:g[:12] for p,g in matrices.items() if g[0]<12}
    rows=[]
    for h,tet in sorted(lifts):
        stay={p for p,g in side_actions.items() if tuple(sorted(image(g,c) for c in h))==h}
        keep={p for p in stay if tuple(sorted(image(side_actions[p],c) for c in tet))==tet}
        rows.append([len(stay),len(keep),len(set(side_actions[p] for p in keep))])
    print(json.dumps(dict(physical=len(matrices),image=len(set(matrices.values())),
        orbit=len({g[0] for g in matrices.values()}),side=len(set(side_actions.values())),lifts=rows,
        kernel=[p for p,g in matrices.items() if g==tuple(range(24))])))
if __name__=='__main__':main()
