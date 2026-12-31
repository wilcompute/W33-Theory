from itertools import combinations,product
from collections import Counter
# encode y_i by local slot j if color same as vertex j, 4 if missing
def moves(state,strict=True):
    for i in range(4):
        good=[j for j in range(4) if j!=i and state[j]==j]
        for k in ([len(good)] if strict else range(2,len(good)+1)):
            if k<2:continue
            for F in combinations(good,k):
                old=[s if j==i or j in F else i for j,s in enumerate(state)]
                yield i,F,tuple(4 if a==i else i if a==4 else a for a in old)
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'exchange_volume_20261231'))
from growth import Mesh,sub
from random import Random
import numpy as np
def history(policy,n,seed=0,stats=True):
    M=Mesh()
    T=list(next(t for t in sorted(M.cells) if M.marked(t)))
    colors=dict(zip(T,range(4)))
    for f,U in M.neighbors(tuple(T)).items():
        colors[next(iter(set(U)-set(T)))]=colors[next(iter(set(T)-set(f)))]
    assert len(colors)==8
    rng=Random(seed)
    z=tuple(range(4))
    count=Counter()
    word=[]
    for _ in range(n):
        enabled=list(moves(z))
        if policy=='old':i,F,z=min(enabled,key=lambda m:T[m[0]])
        if policy=='young':i,F,z=max(enabled,key=lambda m:T[m[0]])
        if policy=='uniform':i,F,z=rng.choice(enabled)
        word.append(str(i))
        count[len(F)]+=1
        x=M.vertices
        colors[x]=next(iter(set(range(5))-{colors[t] for t in T}))
        nbs=M.neighbors(tuple(sorted(T)))
        y=[next(iter(set(nbs[tuple(sorted(set(T)-{v}))])-set(T))) for v in T]
        assert set(F)=={j for j in range(4) if j!=i and colors[y[j]]==colors[T[j]]}
        old=T[i]
        M.vertices+=1
        M.edit(T,-1)
        for f in nbs:M.edit((*f,x),1)
        for j in F:
            f=tuple(sorted(set(T)-{T[j]}))
            assert len({colors[v] for v in (*f,x,y[j])})==5
            assert (y[j],x) not in M.deg
            M.edit((*f,x),-1)
            M.edit(nbs[f],-1)
            for e in sub(f,2): M.edit((*e,x,y[j]),1)
        T[i]=x
        assert M.marked(tuple(sorted(T)))
        m=next(iter(set(range(5))-{colors[t] for t in T}))
        for j,u in enumerate(T):
            f=tuple(sorted(set(T)-{u}))
            v=next(iter(set(M.faces[f]-{tuple(sorted(T))})))
            t=next(iter(set(v)-set(T)))
            assert colors[t]==(m if z[j]==4 else colors[T[z[j]]])
    M.check()
    if not stats:return M
    k=3*n+count[3]
    return dict(head=''.join(word[:32]),ticks=k,three=count[3],volume_rate=(len(M.cells)-126)/k,**M.stats())

def test():
    states=[z for z in product(*[(i,4) for i in range(4)]) if z.count(4)<=2]
    for z in states:
        options=list(moves(z))
        assert len(options)==[4,4,2][z.count(4)]
        for i,F,t in options:
            assert t in states
            assert 2*(len(options).bit_length()-1)==1+len(F)+int(t.count(4)==2)-int(z.count(4)==2)
    out={}
    for policy in ['old','young','uniform']:
        out[policy]={k:history(policy,k) for k in [100,200,400,800,1600]}
    return out
