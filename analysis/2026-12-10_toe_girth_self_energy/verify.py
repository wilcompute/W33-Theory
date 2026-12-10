from itertools import product, combinations
from fractions import Fraction
from collections import Counter, defaultdict
import random, json

def return_coeff(edges, occ, order):
    # dimensionless, E=0, no intermediate return to ground manifold
    n = max(max(e) for e in edges)+1
    signs = [1-2*((occ>>i)&1) for i in range(len(edges))]
    energies={0:0}
    def energy(mask):
        if mask not in energies:
            s=[0]*n
            for i,(a,b) in enumerate(edges):
                if mask>>i&1: s[a]+=signs[i];s[b]+=signs[i]
            energies[mask]=sum(t*t for t in s)
        return energies[mask]
    d={0:Fraction(1)}
    for step in range(1,order+1):
        nxt=defaultdict(Fraction)
        for mask,val in d.items():
            for i in range(len(edges)):
                m=mask^(1<<i)
                if m.bit_count()>order-step: continue
                e=energy(m)
                if step<order:
                    if e: nxt[m]+=val/e
                elif m==0: nxt[m]+=val
        d=nxt
    return -d[0]

def cycles8(edges,n):
    adj=[[] for _ in range(n)]
    for i,(a,b) in enumerate(edges):adj[a].append((b,i));adj[b].append((a,i))
    cycles=set()
    def dfs(path,es):
        if len(path)==8:
            for v,i in adj[path[-1]]:
                if v==path[0]:cycles.add(tuple(sorted(es+[i])))
            return
        for v,i in adj[path[-1]]:
            if v>path[0] and v not in path:dfs(path+[v],es+[i])
    for v in range(n):dfs([v],[])
    return sorted(cycles)

def w33():
    p=[x for x in product(range(3),repeat=4) if any(x) and next(t for t in x if t)==1]
    def sp(x,y):return (x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1])%3
    lines=set()
    for i,j in combinations(range(40),2):
        if sp(p[i],p[j])==0:
            span={tuple((s*a+t*b)%3 for a,b in zip(p[i],p[j])) for s,t in product(range(3),repeat=2)}
            lines.add(tuple(k for k,x in enumerate(p) if x in span))
    return [(i,40+j) for j,l in enumerate(sorted(lines)) for i in l]

def run():
    e=list(product(range(4),range(4,8)))
    a=sum(1<<(4*i+j) for i in range(4) for j in range(4) if (j-i)%4 in (0,1))
    b=sum(1<<(4*i+j) for i in range(4) for j in range(4) if i//2==j//2)
    results={str(o):[str(return_coeff(e,x,o)) for x in [a,b]] for o in (2,4,6,8)}
    assert all(v[0]==v[1] for k,v in results.items() if int(k)<8)
    assert results['8'][0]!=results['8'][1]
    edges=w33(); cs=cycles8(edges,80)
    assert len(edges)==160 and len(cs)==1620
    import networkx as nx
    rng=random.Random(20261210); g=nx.Graph();g.add_edges_from(edges); index={e:i for i,e in enumerate(edges)}
    def state():
        h=g.copy(); mask=0
        for _ in range(2):
            for u,v in h.edges: h[u][v]['weight']=rng.randrange(1,1000000)
            m=nx.max_weight_matching(h,maxcardinality=True);assert len(m)==40
            for u,v in m: mask|=1<<index[tuple(sorted((u,v)))];h.remove_edge(u,v)
        return mask
    def flippable(mask,c):
        deg=Counter(v for i in c if mask>>i&1 for v in edges[i]); verts={v for i in c for v in edges[i]}
        return all(deg[v]==1 for v in verts)
    hist=Counter(); witnesses={}
    for _ in range(24):
        x=state();deg=Counter(v for i,e in enumerate(edges) if x>>i&1 for v in e);assert set(deg.values())=={2} and len(deg)==80
        f=sum(flippable(x,c) for c in cs);hist[f]+=1;witnesses.setdefault(f,hex(x))
    assert len(hist)>1
    return {'K44_diagonal_self_energy_coefficients_E0_U1':results,'W33_octagons':len(cs),'W33_sample_flippability_histogram':dict(sorted(hist.items())),'W33_witnesses':{str(f):witnesses[f] for f in (min(hist),max(hist))}}
if __name__=='__main__':print(json.dumps(run(),indent=2))
