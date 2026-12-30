import json
import numpy as np
from itertools import combinations
from scipy.spatial import ConvexHull
def insert(G):
    # A facet holds four labels, an interior witness and links to its four neighbours.
    nodes={}; ridges={}; stars={}
    def add(f,inside):
        nodes[f]=inside
        for i in f:stars.setdefault(i,set()).add(f)
        for r in combinations(f,3):ridges.setdefault(r,set()).add(f)
    for k in range(5):add(tuple(i for i in range(5) if i!=k),k)
    hops=[];visits=[]; touched=[]
    for x in range(5,len(G)):
        a=x-1; path=0; seen=set()
        while True:
            pool={i for f in stars[a] for i in f}
            seen.update(pool)
            b=max(pool,key=lambda i:G[x,i])
            if G[x,b]<=G[x,a]:break
            path+=1;a=b
        stack=list(stars[a]); bad=set();tested=set()
        while stack:
            f=stack.pop()
            if f in tested:continue
            tested.add(f);seen.update(f)
            p=np.linalg.solve(G[np.ix_(f,f)],np.ones(4))
            w=nodes[f]
            if (G[x,list(f)]@p-1)*(G[w,list(f)]@p-1)<0:
                bad.add(f)
                for r in combinations(f,3):stack.extend(ridges[r]-tested)
        assert bad
        horizon=[(r,next(iter(set(f)-set(r)))) for f in bad for r in combinations(f,3) if ridges[r]-bad]
        for f in bad:
            for i in f:stars[i].remove(f)
            for r in combinations(f,3):ridges[r].remove(f)
            del nodes[f]
        for r,w in horizon:add(r+(x,),w)
        hops.append(path);visits.append(len(tested));touched.append(len(seen))
    return set(nodes),hops,visits,touched
def trial(n,seed=56):
    X=np.random.default_rng(seed).normal(size=(n,4))
    X/=np.linalg.norm(X,axis=1)[:,None]
    fs,h,v,t=insert(X@X.T)
    assert fs==set(map(tuple,np.sort(ConvexHull(X).simplices,1)))
    return dict(n=n,seed=seed,facets=len(fs),max_hops=max(h),late_tested=float(np.mean(v[-n//4:])),late_sites=float(np.mean(t[-n//4:])))

if __name__=='__main__':print(json.dumps([trial(n) for n in (100,400,1600)],indent=2))
