"""Mutually noninteracting growth fronts on a globally framed periodic mesh."""
from auto import *
from itertools import permutations
from collections import defaultdict
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
def build(L,reverse):
    assert L%5==0
    M=Mesh.__new__(Mesh)
    M.faces=defaultdict(set)
    M.deg=Counter()
    M.cells=set()
    M.vertices=L**3
    def idx(x):return sum((a%L)*L**i for i,a in enumerate(x))
    colors={}
    fronts=[]
    for o in product(range(L),repeat=3):
        colors[idx(o)]=sum(o)%5
        for perm in permutations(range(3)):
            x=list(o)
            T=[idx(x)]
            for j in perm:
                x[j]+=1
                T.append(idx(x))
            M.edit(T,1)
            if perm==(0,1,2) and all(a%5==0 for a in o):fronts.append(T)
    M.check()
    assert len(M.cells)==6*L**3 and len(M.deg)==7*L**3
    used=set()
    plan=[]
    for T in fronts:
        n=M.neighbors(tuple(T))
        star=set.union(*map(set,n.values()))
        assert len(star)==8 and not used&star
        used.update(star)
        good=[f for f,t in n.items() if colors[next(iter(set(T)-set(f)))]==colors[next(iter(set(t)-set(f)))]]
        assert len(good)==2 and all(T[0] in f for f in good)
        plan.append((T,n,good,len(plan)+M.vertices))
    for T,n,good,x in plan[::-1] if reverse else plan:
        colors[x]=4
        M.vertices+=1
        M.edit(T,-1)
        for f in n:M.edit((*f,x),1)
        for f in good:
            y=next(iter(set(n[f])-set(T)))
            M.edit((*f,x),-1)
            M.edit(n[f],-1)
            for e in sub(f,2):M.edit((*e,x,y),1)
    M.check()
    assert all(colors[i]!=colors[j] for i,j in M.deg)
    return M
def test():
    out={}
    for L in [5,10,15]:
        M=build(L,False)
        if L<=10:assert M.cells==build(L,True).cells
        i,j=zip(*M.deg)
        A=csr_matrix((np.ones(len(i)),(i,j)),shape=(M.vertices,)*2)
        dist=shortest_path(A,directed=False,unweighted=True,indices=0)
        out[L]=dict(fronts=(L//5)**3,sites=M.vertices,radius_from_origin=int(dist.max()))
    return out
if __name__=='__main__':print(test())
