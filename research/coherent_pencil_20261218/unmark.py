"""Census of all isotropic 3-spaces containing the constant word, up to S12."""
from itertools import combinations_with_replacement,product
from collections import Counter
import numpy as np
from marked_peres import words,extensions,reduce_rows,json

def main():
    pts=words(2)
    group=[tuple((pts@m+b)%3@[3,1]) for a in words(4)
           if (a[0]*a[3]-a[1]*a[2])%3 for m in [a.reshape(2,2)] for b in pts]
    assert len(group)==432
    unseen=set()
    for c in combinations_with_replacement(range(9),12):
        seed=np.vstack([np.ones(12,int),pts[list(c)].T])
        if not (seed@seed.T%3).any() and len(reduce_rows(seed))==3:
            unseen.add(tuple(np.bincount(c,minlength=9)))
    rows=[]
    while unseen:
        rep=min(unseen)
        orbit={tuple(rep[j] for j in g) for g in group}
        assert orbit<=unseen
        unseen-=orbit
        seed=np.vstack([np.ones(12,int),np.repeat(pts,rep,axis=0).T])
        weight=Counter(map(int,(words(3)@seed%3!=0).sum(1)))
        codes=extensions(seed) if 3 not in weight else []
        good=[a for a in codes if not ((words(6)@a%3!=0).sum(1)==3).any()]
        dist=np.array([[len(reduce_rows(np.vstack([a,b])))-6 for a in good] for b in good])
        counts=Counter(map(int,(dist==1).sum(1))) if good else {}
        rows.append(dict(cols=list(map(int,rep)),weight=dict(weight),orbit=len(orbit),golay=len(good),degrees=counts))
    print(json.dumps(rows))

if __name__=='__main__':main()