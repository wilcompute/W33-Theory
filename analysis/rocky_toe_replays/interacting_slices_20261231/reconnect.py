"""Coupled star growth, from one inserted cell on the Csaszar product."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'exchange_volume_20261231'))
from growth import Mesh,sub
from itertools import combinations
from collections import defaultdict,Counter

def initialize():
    m=Mesh()
    t=min(m.cells)
    c=dict(zip(t,range(4)))
    x=m.vertices;m.vertices+=1;c[x]=4
    m.edit(t,-1)
    for f in sub(t,3):m.edit((*f,x),1)
    return m,c,x
def layer(m,c,x,rev=False):
    TS=sorted(t for t in m.cells if x in t)
    ids={t:i+m.vertices for i,t in enumerate(TS)}
    m.vertices+=len(TS)
    faces=defaultdict(list)
    for t in TS[::-1] if rev else TS:
        a=ids[t]
        c[a]=next(iter(set(range(5))-{c[i] for i in t}))
        assert len({c[i] for i in t})==4
        m.edit(t,-1)
        for f in sub(t,3):
            m.edit((*f,a),1)
            if x in f:faces[f].append(a)
    for f in sorted(faces,reverse=rev):
        a,b=sorted(faces[f])
        assert len({c[i] for i in (*f,a,b)})==5 and (a,b) not in m.deg
        m.edit((*f,a),-1);m.edit((*f,b),-1)
        for e in sub(f,2):m.edit((*e,a,b),1)
    assert 2*len(faces)==3*len(TS)
    return ids
def link(m,x):
    return {tuple(i for i in t if i!=x) for t in m.cells if x in t}
def test():
    m,c,x=initialize()
    b,d,y=initialize()
    out=[]
    # Follow trisection at the level of adjacency, without assigning coordinates.
    for j in range(1,9):
        if j%2:
            initial=link(m,x)
            old=set.union(*map(set,initial))
            center=layer(m,c,x)
        else:
            middle=link(m,x)
            ids=layer(m,c,x)
        if j<=4:
            layer(b,d,y,True)
            assert b.cells==m.cells
        m.check()
        L=link(m,x)
        E=set(e for f in L for e in sub(f,2))
        assert len(L)==4*3**j
        assert m.vertices==22+2*(3**j-1)
        assert len(m.cells)==129+9*(3**j-1)
        if j%2==0:
            # For old ij, the two first-round centers u,v give two new
            # vertices indexed by (i,u,v) and (j,u,v) in the second round.
            expected=set()
            bucket=defaultdict(list)
            for f in initial:
                for e in sub(f,2):bucket[e].append(center[tuple(sorted((*f,x)))])
            def near(i,k):
                return ids[tuple(sorted((x,i,*bucket[tuple(sorted((i,k)))])))]
            def add(*t):expected.add(tuple(sorted(t)))
            for f in initial:
                o=center[tuple(sorted((*f,x)))]
                for i in f:
                    a,h=sorted(set(f)-{i})
                    add(i,near(i,a),near(i,h))
                    add(o,near(i,a),near(i,h))
                for i,k in sub(f,2):add(o,near(i,k),near(k,i))
            assert expected==L
        out.append(dict(round=j,vertices=m.vertices,tetra=len(m.cells),link_faces=len(L),
                        hub_degree=len(set.union(*map(set,L))),ticks=len(m.cells)-126-2*(m.vertices-21)))
    return out
if __name__=='__main__':print(test())
