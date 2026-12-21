"""Independent forward BFS on capped color tuples, no matrix-group routines."""
from collections import Counter
import json

def orbit(n):
    start=(1,)+(0,)*(n-1)
    dist={start:0}
    q=[start]
    for x in q:
        for i in range(n):
            if i:
                a,b=x[i-1:i+1]
                y=x[:i-1]+((2*a-b)%3,a)+x[i+1:]
            else:
                # prepend stationary cap 0, braid twice, then remove common offset
                a,b=0,x[0]
                for _ in range(2):
                    a,b=(2*a-b)%3,a
                y=tuple((t-a)%3 for t in (b,)+x[1:])
            if y not in dist:
                q.append(y)
                dist[y]=dist[x]+1
    assert len(q)==3**n-1
    return dict(n=n,size=len(q),histogram=Counter(dist.values()))

if __name__=="__main__":
    print(json.dumps([orbit(n) for n in range(2,13,2)]))
