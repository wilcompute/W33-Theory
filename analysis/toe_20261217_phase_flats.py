"""Intersection lattice of continuous root-preserving subtori."""
import numpy as np, json
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
from math import prod

def gauss(rows):
    p={}
    for k,v in enumerate(rows):
        while v:
            j=v.bit_length()-1
            if j not in p:
                p[j]=(v,k)
                break
            v^=p[j][0]
    for j in sorted(p):
        for i in p:
            if i>j and p[i][0]>>j&1:p[i]=(p[i][0]^p[j][0],p[i][1])
    return p

def run():
    data=json.loads(Path(__file__).with_name('toe_20261217_cubic_oscillator.json').read_text())
    T=data['lines']
    A=np.array([[int(i in t) for i in range(27)] for t in T])
    R=np.array([[int(i in g[:3])-int(i in g[3:]) for i in range(45)] for g in data['grids']])
    buckets=defaultdict(list)
    for k,t in enumerate(T):
        for i in t:
            for j in range(27):
                if j!=i:buckets[tuple(sorted([x for x in t if x!=i]+[j]))].append((27*i+j,k))
    edges={(x,y):(a,b) for L in buckets.values() for x,a in L for y,b in L if x!=y}
    groups=sorted(set(tuple(sorted({i}|{y for x,y in edges if x==i})) for i,j in edges))
    assert len(groups)==72
    sets={}
    grid={tuple(sorted(g)):i for i,g in enumerate(data['grids'])}
    for g in groups:
        t=tuple(sorted(grid[tuple(sorted(edges[i,j]+edges[j,k]+edges[k,i]))] for i,j,k in combinations(g,3)))
        sets.setdefault(t,[]).append(g)
    assert len(sets)==36 and all(len(x)==2 for x in sets.values())
    ids=list(sets)
    masks=[sum(1<<int(i) for i in np.flatnonzero(row)) for row in R]
    blocks=[[masks[i] for i in t] for t in ids]
    def key(p):return tuple(sorted(v for v,_ in p.values()))
    B=[key(gauss(b)) for b in blocks]
    todo=[()]
    seen={():()}
    for k in todo:
        if len(k)==24:continue
        for j,b in enumerate(B):
            h=key(gauss(k+b))
            if h not in seen:
                seen[h]=seen[k]+(j,)
                todo.append(h)
    print(len(todo),Counter(map(len,todo)),flush=True)
    def canonical(k):
        js=[j for i in seen[k] for j in ids[i]]
        p=gauss([masks[j] for j in js])
        P=sorted(p)
        V=R[[js[p[j][1]] for j in P],:]
        if not P:return P,V
        Y=np.linalg.solve(V[:,P],V)
        U=np.rint(Y).astype(np.int64)
        assert np.array_equal(V[:,P]@U,V)
        assert np.array_equal(R[js,:][:,P]@U,R[js,:])
        return P,U
    cache={k:canonical(k) for k in todo}
    print(Counter(max(abs(v).flat,default=0) for _,v in cache.values()))
    # Check every generating inclusion via exact integer right reduction.
    def reduce_basis(X,n):
        X=X.copy()
        for i in range(n):
            j=int(np.argmax(np.any(X!=0,axis=0)[::-1]))
            j=44-j
            choices=np.flatnonzero(abs(X[i:,j])==1)
            if not len(choices):return False
            k=i+choices[0]
            X[[i,k]]=X[[k,i]]
            X[i]*=X[i,j]
            X[i+1:]-=X[i+1:,j,None]*X[i]
            X[i]=0
        return True
    weights=np.array([np.eye(27,dtype=int)[sets[t][0][0]%27]-np.eye(27,dtype=int)[sets[t][0][0]//27] for t in ids])
    import sympy as sp
    N=sp.Matrix.hstack(*sp.Matrix(A).nullspace())
    W=sp.Matrix(weights)
    L=W*N*(N.T*N).inv()*N.T*W.T
    W=np.array(2*L/L[0,0],dtype=int)
    assert sp.Matrix(W)==2*L/L[0,0]
    def classify(g):
        parts=[]
        active=set(g)
        while active:
            comp={active.pop()}
            while True:
                more={x for x in active if any(W[x,y] for y in comp)}
                if not more:break
                active-=more
                comp|=more
            parts.append({1:'A1',3:'A2',6:'A3',10:'A4',12:'D4',15:'A5',20:'D5',36:'E6'}[len(comp)])
        return '+'.join(sorted(parts)) or 'torus'
    census=Counter()
    bad=Counter()
    edges_checked=0
    sm=[]
    for k in todo:
        P,V=cache[k]
        active=[]
        for j,b in enumerate(B):
            h=key(gauss(k+b))
            F,U=cache[h]
            # Lift the binary inclusion to the integers.
            X=R[list(ids[j])]
            assert np.array_equal(V[:,F]@U,V) and np.array_equal(X[:,F]@U,X)
            extra=X-X[:,P]@V
            if not reduce_basis(extra,len(h)-len(k)):bad[len(k),len(h)]+=1
            edges_checked+=1
            if h==k:active.append(j)
        typ=classify(active)
        census[typ,24-len(k)]+=1
        if typ=='A1+A2':sm.append(active)
    assert not bad and edges_checked==127008 and len(sm)==720
    print(census,bad,flush=True)
    return dict(census={f'{t} dim {d}':v for (t,d),v in sorted(census.items())},checked=edges_checked,sm=sm,roots=[list(sets[t][0]) for t in ids],grids=ids)
if __name__=='__main__':
    result=run()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
