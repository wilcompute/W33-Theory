import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'record_gluing_20261231'))
from auto import *
def star(M,T,col):
    n=M.neighbors(T)
    opp={next(iter(set(T)-set(f))):next(iter(set(U)-set(f))) for f,U in n.items()}
    return set(T)|set(opp.values()),[a for a in T if col.get(opp[a])==col[a]]
def push(M,T,colors,omit):
    S,G=star(M,T,colors)
    assert len(S)==8 and len(set(colors[i] for i in T))==4
    x=M.vertices
    colors[x]=next(iter(set(range(5))-{colors[t] for t in T}))
    nbs=M.neighbors(T)
    M.vertices+=1
    M.edit(T,-1)
    for f in nbs:M.edit((*f,x),1)
    count=0
    for f,U in nbs.items():
        y=next(iter(set(U)-set(T)))
        if omit not in f or colors[y]!=colors[next(iter(set(T)-set(f)))]:continue
        assert (y,x) not in M.deg
        M.edit((*f,x),-1)
        M.edit(U,-1)
        for e in sub(f,2): M.edit((*e,x,y),1)
        count+=1
    assert count>=2
    return x
def seed():
    M=Mesh()
    T=next(t for t in sorted(M.cells) if M.marked(t))
    colors=dict(zip(T,range(4)))
    for f,U in M.neighbors(T).items():
        colors[next(iter(set(U)-set(T)))]=colors[next(iter(set(T)-set(f)))]
    return M,T,colors
def candidates(M,col):
    for t in sorted(M.cells):
        if min(t)<21 or not M.marked(t):continue
        s,g=star(M,t,col)
        if min(s)>=21 and len(g)>=2:yield t,s,g
def grow(M,T,C,k):
    base=M.vertices
    for _ in range(k):
        S,G=star(M,T,C)
        i=min(j for j in T if len(set(G)-{j})>=2)
        x=push(M,T,C,i)
        T=tuple(sorted((set(T)-{i})|{x}))
    return base
def split(M,T,C,k):
    base=grow(M,T,C,k)
    options=[]
    for t in sorted(t for t in M.cells if min(t)>=base):
        s,g=star(M,t,C)
        if len(s)==8 and min(s)>=base and len(g)>=2:
            for u,z in options:
                if s.isdisjoint(z):return (u,t)
            options.append((t,s))
    return ()
def check(k):
    for size in range(3):
        for bad in combinations(range(4),size):
            M,T,C=seed()
            for f,U in M.neighbors(T).items():
                if T.index(next(iter(set(T)-set(f)))) in bad:C[next(iter(set(U)-set(T)))]=4
            if not split(M,T,C,k):return False
    return True
def test():
    assert check(25)
    M,T,C=seed()
    frontier=[T]
    out=[]
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import shortest_path
    for level in range(7):
        nxt=[]
        for t in frontier:
            kids=split(M,t,C,25)
            assert len(kids)==2
            nxt.extend(kids)
        frontier=nxt
        allstars=[star(M,t,C)[0] for t in frontier]
        assert len(set.union(*allstars))==8*len(frontier)
        M.check()
        assert all(C[i]!=C[j] for i,j in M.deg if j>=21)
        i,j=zip(*M.deg)
        A=csr_matrix((np.ones(len(i)),(i,j)),shape=(M.vertices,)*2)
        dist=shortest_path(A,directed=False,unweighted=True,indices=0)
        out.append(dict(fronts=len(frontier),vertices=M.vertices,tetra=len(M.cells),
               ticks=len(M.cells)-126-2*(M.vertices-21),eccentricity=int(dist.max())))
    return out
if __name__=='__main__':print(test())
