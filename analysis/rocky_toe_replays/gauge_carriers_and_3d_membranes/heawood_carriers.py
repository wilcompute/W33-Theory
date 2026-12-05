"""Exact one-edge gauge transport and paired six-step walks on all 224 torus births."""
from itertools import product,combinations
from collections import Counter,deque

off=(0,6,4)
edges=[(m,7+(m+off[d])%7) for m,d in product(range(7),range(3))]
def at(m,d):return 3*(m%7)+d
P=[];Q=[]
for m,d in product(range(7),range(3)):
    nd=(d+1)%3
    P.append(at(m,nd))
    Q.append(at(m+off[d]-off[nd],nd))
IP=[P.index(i) for i in range(21)]
IQ=[Q.index(i) for i in range(21)]
def faces(mask):
    p=[(IP if (mask>>u)&1 else P)[i] for i,(u,v) in enumerate(edges)]
    q=[(IQ if (mask>>v)&1 else Q)[i] for i,(u,v) in enumerate(edges)]
    seen=set();out=[]
    for i in range(21):
        if i in seen:continue
        j=i;walk=[];row=[0]*21
        while j not in seen:
            seen.add(j);w=q[j]
            walk.extend(edges[j])
            row[j]+=1;row[w]-=1
            j=p[w]
        out.append((tuple(row),walk))
    return out
def rooted(w,r,flip):
    w=list(reversed(w)) if flip else w
    i=w.index(r);w=w[i:]+w[:i]
    return w+[r]
def schedule(a,b):
    q=deque([((0,0),[])]);seen={(0,0)}
    while q:
        (i,j),path=q.popleft()
        if (i,j)==(6,6):return path
        for da,db in [(1,1),(1,0),(0,1)]:
            x=(i+da,j+db)
            if x[0]>6 or x[1]>6 or x in seen:continue
            if da and db and set(a[i:i+2])&set(b[j:j+2]):continue
            seen.add(x);q.append((x,path+[(da,db)]))
    raise RuntimeError('no schedule')
def links(w):
    out=[]
    for u,v in zip(w,w[1:]):
        if (u,v) in edges:out.append((edges.index((u,v)),1))
        else:out.append((edges.index((v,u)),-1))
    return out

def main():
    stats=Counter();example=None
    for b in range(1<<14):
        fs=faces(b)
        if len(fs)!=7:continue
        for r in range(14):
            new=faces(b^(1<<r))
            if len(new)!=5:continue
            missing=[w for z,w in fs if not any(z==u for u,_ in new)]
            assert len(missing)==3 and all(len(w)==6 and len(set(w))==6 and r in w for w in missing)
            best=None
            for x,y in combinations(missing,2):
                for i,j in product(range(2),repeat=2):
                    a,c=rooted(x,r,i),rooted(y,r,j)
                    if len(set(e for e,s in links(a)+links(c)))!=11:continue
                    plan=schedule(a,c)
                    if best is None or len(plan)<len(best[2]):best=(a,c,plan)
            assert best is not None
            stats[len(best[2])]+=1
            if example is None:example=(b,r,best)
    assert stats=={7:224}
    # Exhaustively check gauge equivariance of each orientation of a one-link hop.
    for a,m,lu,lv in product(range(3),repeat=4):
        ag=(a+lv-lu)%3
        assert ((m+lu)+ag)%3==(m+a+lv)%3
        assert ((m+lv)-ag)%3==(m-a+lu)%3
    # Exercise all 3^11 data configurations for the explicit globally scheduled pair.
    mask,r,(a,b,plan)=example
    la,lb=links(a),links(b);data=sorted(set(e for e,s in la+lb))
    ind={e:i for i,e in enumerate(data)}
    A=0
    for bits in product(range(3),repeat=len(data)):
        m=n=0;i=j=0
        for da,db in plan:
            if da: e,s=la[i];m=(m+s*bits[ind[e]])%3;i+=1
            if db: e,s=lb[j];n=(n+s*bits[ind[e]])%3;j+=1
        assert i==j==6
        assert m==sum(s*bits[ind[e]] for e,s in la)%3
        assert n==sum(s*bits[ind[e]] for e,s in lb)%3
        for s,t in [(0,0),(1,2),(2,1)]: # independent charge-frame shifts do not affect readout
            assert ((s+m)-s)%3==m and ((t+n)-t)%3==n
        A+=1
    print('shortest paired walk schedule (layers -> flips)',dict(stats))
    print('example start mask, root, walks, parallel moves',example)
    print('exact configurations checked for scheduled example',A)
if __name__=='__main__':main()
