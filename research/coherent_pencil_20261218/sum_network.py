"""Exact SUM minimum with three plus and three zero inputs and free signs and permutations."""
import itertools,json
from collections import deque
def canon(v):
    v=tuple(int(x)%3 for x in v)
    return min(v,tuple(-x%3 for x in v))
def step(x,y,s):return canon(a+s*b for a,b in zip(x,y))
def solve(pairs=0):
    z=(0,0,0);a,b,c=(0,0,1),(0,1,0),(1,0,0)
    start=tuple(sorted([a,b,c]+[a,b,c][:pairs]+[z]*(3-pairs)))
    # target up to change of summation variables
    pts=sorted(set(map(canon,itertools.product(range(3),repeat=3)))-{z})
    targets={}
    for u,v,w in itertools.permutations(pts,3):
        L=[u,step(u,w,1),step(u,w,-1),v,step(v,w,1),step(v,w,-1)]
        if len(set(L))==6:targets[tuple(sorted(L))]=[u,v,w]
    Q=deque([(start,[])]);seen={start}
    while Q:
        x,path=Q.popleft()
        if x in targets:return dict(cost=len(path),path=path,final=x,variables=targets[x],states=len(seen))
        for i,j in itertools.permutations(range(6),2):
            if x[i]==z:continue
            for s in (1,-1):
                l=list(x);l[j]=step(x[j],x[i],s);y=tuple(sorted(l))
                if y not in seen:
                    seen.add(y);Q.append((y,path+[[i,j,s]]))
if __name__=='__main__':print(json.dumps([solve(i) for i in range(4)],indent=2))
