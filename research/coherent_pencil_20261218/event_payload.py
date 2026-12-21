"""Finite payload compiler and fixed-length obstruction, homogeneous coordinates over F3."""
from exchange_control import moves
from intrinsic_schedule import trace
from itertools import product
import json,numpy as np

G=list(moves(2))
I=tuple(np.eye(3,dtype=int).ravel())
def mul(a,b):return tuple((np.reshape(a,(3,3))@np.reshape(b,(3,3))%3).ravel())
def action(route):
    a=I
    for i in route:a=mul(G[i],a)
    return a
def closure(A):
    seen={I}
    todo=[I]
    for a in todo:
        for g in A:
            b=mul(g,a)
            if b not in seen:seen.add(b);todo.append(b)
    return seen
def compile_all():
    group=closure(G)
    comm=closure([a for a in group if mul(mul(a,a),mul(a,a))==I])
    assert all(mul(g,mul(G[0],G[0])) in comm for g in G)
    assert (len(group),len(comm))==(216,72)
    blocks=[action([0]+[1]*k+[2,1,2]) for k in (1,2)]
    plain=[action([0]+[1]*k+[2,0,2]) for k in (1,2)]
    assert len(closure(plain))==24 and closure(blocks)==group
    L=[{I:''}]
    found={}
    stats=[]
    for m in range(1,21):
        T=[{} for _ in range(m+1)]
        for j,D in enumerate(L):
            for a,w in D.items():
                for i,b in enumerate(blocks):T[j+i].setdefault(mul(b,a),w+str(i+1))
        L=T
        if m%3!=2:continue
        for j,D in enumerate(T):
            assert len(D)<=72
            if len(D)==72:
                for a,w in D.items():found.setdefault(a,w)
        stats.append([m,list(map(len,T)),len(found)])
        if len(found)==216:break
    assert set(found)==group
    for a,w in found.items():
        log,_=trace(list(map(int,w)))
        assert action([e[3] for e in log])==a
    return dict(plain=24,extended=216,counts=stats,
        words={''.join(map(str,a)):w for a,w in sorted(found.items())})
if __name__=='__main__':print(json.dumps(compile_all()))
