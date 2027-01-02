import sys
import itertools as it,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path[:0]=[str(p.parent/x) for x in ('record_sector_20270101','exchange_hierarchy_20270101')]
from vacuum import coins,gaps,n
from sectors import dims,step
from sectors import group,key,t
from collections import deque
from sympy.matrices.normalforms import hermite_normal_form
import sympy as s
edges=list(it.combinations(range(4),2))
# Universal additive log of the unordered A address, before identifying reverse pairs.
from functools import lru_cache
@lru_cache(None)
def moves(v):return list(advance(v))
def advance(v):
    i,q=v
    for j in range(4):
        if j==i:continue
        for l in range(4):
            if l==j:continue
            yield (l,key(t[l]@t[j]@np.eye(5,dtype=int)[list(q)])),edges.index(tuple(sorted((j,l))))
start=(0,tuple(range(5)))
D={start:np.zeros(6,int)};queue=deque([start]);closed=[]
while queue:
    v=queue.popleft()
    for w,j in moves(v):
        x=D[v]+np.eye(6,dtype=int)[j]
        if w not in D:D[w]=x;queue.append(w)
        else:closed.append(x-D[w])
M=np.eye(3,dtype=int)
F=np.vstack([M,-M[::-1]])
def lattice(X):
    return np.array(hermite_normal_form(s.Matrix(X.T))).astype(int)
A=lattice(np.array(closed));B=lattice(np.array(closed)@F)
print(len(D),A,B)
# Minimal lengths in the graph of reciprocal address counts, no waves.
Q=deque([start+(0,0,0)]);dist={Q[0]:0};shell=[0]*10
while Q:
    v=Q.popleft()
    d=dist[v]
    if v[:2]==start:shell[d]+=1
    if d==9:continue
    for w,j in moves(v[:2]):
        u=w+tuple(v[2:]+F[j])
        if u not in dist:dist[u]=d+1;Q.append(u)
print(shell)
assert len(D)==240 and A.shape==(6,6) and B.shape==(3,3)
(p/'space.json').write_text(json.dumps(dict(raw=A.tolist(),reciprocal=B.tolist(),shell=shell),indent=1)+'\n')
