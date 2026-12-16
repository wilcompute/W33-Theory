"""Exact tree-lift counts and state-dependent reversible clock test."""
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import numpy as np, json
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply
import toe_20261216_adjoint_switch as e

def tree(n,E):
    m=len(E)
    r=m-n+1
    B=np.array([[int(i==a)-int(i==b) for a,b in E] for i in range(n-1)])
    trees={t for t in combinations(range(m),n-1) if abs(round(np.linalg.det(B[:,t])))==1}
    L=[(x,n+i) for i,edge in enumerate(E) for x in edge]
    lifts=Counter()
    for removed in combinations(range(2*m),r):
        parent=list(range(n+m))
        def root(i):
            while i!=parent[i]:i=parent[i]
            return i
        for j,(a,b) in enumerate(L):
            if j not in removed:parent[root(a)]=root(b)
        if len({root(i) for i in range(n+m)})!=1:continue
        t=tuple(i for i in range(m) if i*2 not in removed and i*2+1 not in removed)
        assert t in trees
        lifts[t,tuple(i%2 for i in removed)]+=1
    assert len(lifts)==len(trees)*2**r and set(lifts.values())=={1}
    return [n,m,r,len(trees),len(lifts)]

def run():
    W=np.array([[e.idx[tuple(x)] for x in e.R-e.dot[i,:,None]*e.R[i]] for i in range(240)])
    assert np.all(W[np.arange(240)[:,None],W]==np.arange(240))
    for a in range(240):
        assert np.array_equal(W[a,W],W[W[a,:,None],W[a,None,:]])
    def step(x):
        a,b,*tail=x
        return (int(W[a,b]),*tail,a)
    def inv(x):
        b,*tail,a=x
        return (a,int(W[a,b]),*tail)
    # Retain a finite union of complete controller orbits.
    rng=np.random.default_rng(81)
    cycles=[]
    for _ in range(48):
        x=tuple(map(int,rng.integers(240,size=4)))
        path=[x]
        while True:
            y=step(path[-1])
            assert inv(y)==path[-1]
            if y==x:break
            path.append(y)
            assert len(path)<20000
        cycles.append(path)
    cycles.sort(key=len,reverse=True)
    path=cycles[0]
    N=len(path)
    d=4
    a=[];b=[]
    for h,j in product(range(2**d),range(N)):
        for z in range(d):
            if h>>z&1:continue
            a.append(h*N+j)
            b.append((h+2**z)*N+(j+1)%N)
    H=csr_matrix((np.ones(2*len(a)),(a+b,b+a)),shape=(N*2**d,)*2)
    # Three reference-entangled sectors including coherent superpositions.
    init=np.zeros((H.shape[0],3),complex)
    for j in range(3):
        init[j,j]=1/np.sqrt(6)
        init[j+3,j]=1j/np.sqrt(6)
    Y=expm_multiply(-1j*np.pi/2*H,init)
    target=np.zeros_like(init)
    target[-N:]=(-1j)**d*np.roll(init[:N],d,axis=0)
    err=float(np.linalg.norm(Y-target))
    assert err<1e-11
    return dict(root_triples=240**3,orbit_lengths=list(map(len,cycles)),
                history=path,graph_modes=H.shape[0],error=err,
                tree_columns=['n','m','rank','trees','subdivision_trees'],
                counts=[tree(4,list(combinations(range(4),2))),tree(4,list(combinations(range(4),2))*2),
                        tree(5,list(combinations(range(5),2)))])
if __name__=='__main__':
    data=run()
    print(data['counts'],data['error'],data['graph_modes'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
