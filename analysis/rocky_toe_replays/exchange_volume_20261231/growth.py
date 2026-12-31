"""Closed combinatorial 3-torus, marked local growth and curvature checks."""
from itertools import combinations
from collections import defaultdict,Counter
from math import pi,acos,sqrt
from random import Random
import json

theta=acos(1/3)/pi
c=3-6*theta
p,q=3*c-1,1-c
def sub(T,k):
    return combinations(sorted(T),k)

class Mesh:
    def __init__(self):
        # Two cyclic Steiner systems. Dual adjacency is the Szilassi graph.
        faces={tuple(sorted((i,(i+1)%7,(i+j)%7))) for i in range(7) for j in (3,5)}
        edges=Counter(e for f in faces for e in sub(f,2))
        assert len(faces)==14 and len(edges)==21 and set(edges.values())=={2}
        for i in range(7):
            link=[set(f)-{i} for f in faces if i in f]
            seen={min(link[0])}
            for _ in range(6):
                for e in link:
                    if e&seen: seen.update(e)
            assert len(seen)==6
        self.faces=defaultdict(set)
        self.deg=Counter()
        self.cells=set()
        self.vertices=21
        for l in range(3):
            for f in sorted(faces):
                lo=[7*l+i for i in f]
                hi=[7*((l+1)%3)+i for i in f]
                for j in range(3):
                    self.edit(lo[:j+1]+hi[j:],1)
        self.check()
    def edit(self,T,s):
        T=tuple(sorted(T))
        assert len(set(T))==4
        if s==1:
            assert T not in self.cells
            self.cells.add(T)
        else: self.cells.remove(T)
        for e in sub(T,2):
            self.deg[e]+=s
            if not self.deg[e]: del self.deg[e]
        for f in sub(T,3):
            if s==1:self.faces[f].add(T)
            else:
                self.faces[f].remove(T)
                if not self.faces[f]:del self.faces[f]
    def check(self):
        assert all(len(v)==2 for v in self.faces.values())
        assert len(self.deg)==self.vertices+len(self.cells)
        assert sum(self.deg.values())==6*len(self.cells)
    def neighbors(self,T):
        return {f:next(iter(self.faces[f]-{T})) for f in sub(T,3)}
    def marked(self,T):
        return len({next(iter(set(U)-set(T))) for U in self.neighbors(T).values()})==4
    def block(self,T,omit,k,reverse=False):
        assert self.marked(T)
        assert k in (2,3)
        x=self.vertices
        self.vertices+=1
        n=self.neighbors(T)
        self.edit(T,-1)
        for f in n:self.edit((*f,x),1)
        moves=[f for f in n if omit in f][:k]
        for f in moves[::-1] if reverse else moves:
            U=n[f]
            y=next(iter(set(U)-set(f)))
            assert (y,x) not in self.deg
            self.edit((*f,x),-1)
            self.edit(U,-1)
            for e in sub(f,2):self.edit((*e,x,y),1)
        child=tuple(sorted((set(T)-{omit})|{x}))
        assert self.marked(child)
        return child
    def stats(self):
        self.check()
        from scipy.sparse import csr_matrix
        from scipy.sparse.csgraph import shortest_path
        import numpy as np
        i,j=zip(*self.deg)
        graph=csr_matrix((np.ones(len(i)),(i,j)),shape=(self.vertices,self.vertices))
        dist=shortest_path(graph,directed=False,unweighted=True)
        assert np.isfinite(dist).all()
        d=self.deg.values()
        return dict(diameter=int(dist.max()),mean_distance=float(dist.mean()),vertices=self.vertices,tetra=len(self.cells),edges=len(d),max_degree=max(d),
                    rms_deficit_pi=sqrt(sum((2-theta*j)**2 for j in d)/len(d)),
                    deficit_pi=2*len(d)-6*theta*len(self.cells))

def grow(mode,blocks=1000):
    M=Mesh()
    T=next(T for T in sorted(M.cells) if M.marked(T))
    initial=M.stats()
    r=0
    ticks=0
    rng=Random(71)
    out={}
    for b in range(1,blocks+1):
        r+=p
        ticks+=1
        k=0
        while r>=q:
            r-=q
            ticks+=1
            k+=1
        assert 0<=r<q and k in (2,3)
        if mode=='spread':
            # Sample marked stars, preferring the least loaded edges.
            choices=[t for t in rng.sample(sorted(M.cells),12) if M.marked(t)]+[T]
            T=min(choices,key=lambda t:sum(M.deg[e]**2 for e in sub(t,2)))
        omit=T[-1] if mode=='pinned' else T[0]
        T=M.block(T,omit,k)
        if b in [1,10,100,blocks]:
            res=M.stats()
            delta=res['tetra']-initial['tetra']
            assert delta-2*b==ticks
            assert abs(res['deficit_pi']-initial['deficit_pi']-r)<1e-8
            assert abs(c*delta-ticks-r)<1e-8
            out[b]=dict(**res,ticks=ticks,delta_per_tick=delta/ticks,residual_pi=r)
    return out

def diamonds():
    from copy import deepcopy
    M=Mesh()
    n=0
    for T in sorted(M.cells):
        if not M.marked(T):continue
        for omit in T:
            A,B=deepcopy(M),deepcopy(M)
            A.block(T,omit,3)
            B.block(T,omit,3,True)
            assert A.cells==B.cells and A.deg==B.deg
            n+=1
    assert n
    return n
if __name__=='__main__':
    print(json.dumps(dict(slope=1/c,initial=Mesh().stats(),diamonds=diamonds(),
                         histories={mode:grow(mode) for mode in ['pinned','rotate','spread']}),indent=2))
