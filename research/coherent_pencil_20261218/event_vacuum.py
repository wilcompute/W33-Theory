"""Audit clock cycles at twelve sites against all 80 previously marked codes."""
from collections import Counter
from pathlib import Path
import numpy as np,json
from marked_peres import words

def cycles():
    x=words(12)
    d=(np.roll(x,-1,1)-x)%3
    k=3*((np.roll(x,1,1)-x)*d%3)+(np.roll(x,-2,1)-x)*d%3
    f=np.isin(k,[1,6,7])
    b=np.isin(k,[5,1,2])
    v=np.flatnonzero((f.sum(1)==1)&(b.sum(1)==1))
    i=f[v].argmax(1)
    y=x[v].copy()
    for j in (i,(i+1)%12):y[np.arange(len(i)),j]-=d[v,i]
    succ=dict(zip(v,(y%3)@3**np.arange(11,-1,-1)))
    result=[]
    while succ:
        h=next(iter(succ))
        a=[]
        while h in succ:
            a.append(h)
            h=succ.pop(h)
        if h in a:result.append(x[a[a.index(h):]])
    return result

def audit():
    C=cycles()
    print_counts=Counter()
    for x in C:
        h=x@((-1)**np.arange(12))%3
        assert len(set(h))==1
        print_counts[str((len(x),int(h[0])))]+=1
    G=json.loads(Path(__file__).with_name("marked_peres.json").read_text())["generators"]
    scores=Counter()
    A=np.vstack(C)
    for rows in G:
        m=np.array([list(map(int,r)) for r in rows])
        w=words(6)@m%3
        hit=((A@m.T%3)==0).all(1)
        occ=np.add.reduceat(hit,np.cumsum([0]+list(map(len,C[:-1]))))
        scores[str((int((w!=0).sum(1)[1:].min()),int(hit.sum()),int(max(occ))))]+=1
    assert len(A)==2160
    return dict(cycles=print_counts,minimum_distance_total_hits_best_cycle=scores)
if __name__=="__main__":print(json.dumps(audit(),sort_keys=True))
