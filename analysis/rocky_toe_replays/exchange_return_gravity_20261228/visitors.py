import numpy as np
from itertools import combinations
def live(mask):
    ports=[1,3,2,6,4,5]
    def extend(i,graph):
        if i==7:
            import graphlib
            return list(graphlib.TopologicalSorter(graph).static_order())
        for k in range(6):
            order=[tuple(sorted([i,(i+ports[(k+t*(-1 if i in mask else 1))%6])%7])) for t in range(6)]
            g={x:set(y) for x,y in graph.items()}
            for a,b in zip(order,order[1:]): g.setdefault(b,set()).add(a)
            import graphlib
            try: graphlib.TopologicalSorter(g).prepare()
            except graphlib.CycleError: continue
            h=extend(i+1,g)
            if h: return h
    return extend(0,{})
def band(h,r,k):
    A=np.eye(7,dtype=complex)
    for i,j in h:
        t=np.pi/3*[1,3,2,6,4,5].index(j-i)
        u=np.exp(1j*np.dot(k,[np.cos(t),np.sin(t)]))
        A[[i,j]]=np.array([[1-r,r*u],[r/u,1-r]])@A[[i,j]]
    return min(np.linalg.eigvals(A),key=lambda a:abs(a-1))
def data(r):
    ans=[]
    for mask in combinations(range(7),3):
        h=live(mask)
        a,b,c=[-np.log(band(h,r,.0003*v))/.0003**2 for v in np.array([[1,0],[0,1],[1,1]])]
        m=(c-a-b)/2
        ans.append(np.linalg.eigvalsh([[a.real,m.real],[m.real,b.real]]))
    return np.unique(np.round(ans,5),axis=0,return_counts=True)
for r in [.25,.5,.75]:
    values,counts=data(r)
    assert counts.tolist()==[21,14]
    print(r,(values,counts),flush=True)
