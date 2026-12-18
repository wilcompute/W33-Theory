"""Exact binary code route from the vacuum dual to Leech via Golay."""
import json
from pathlib import Path
import numpy as np
from collections import Counter
def basis(A,p=2):
 A=A.copy()%p;k=0
 for j in range(A.shape[1]):
    r=np.flatnonzero(A[k:,j])
    if not len(r):continue
    A[[k,k+r[0]]]=A[[k+r[0],k]]
    A[k]=A[k]*int(pow(int(A[k,j]),-1,p))%p
    t=A[:,j].copy();t[k]=0
    A=(A-np.outer(t,A[k]))%p;k+=1
 return A[:k]
def span(a):return (np.arange(1<<len(a))[:,None]>>np.arange(len(a))&1)@a%2
def read(name):
    return json.loads(Path(__file__).with_name('toe_20261218_'+name+'.json').read_text())
Z=np.array(read('arithmetic')['incidence'])
b=basis(Z.T)
assert b.shape==(16,40) and not (b@b.T%2).any()
words=span(b)
o=words[words.sum(1)==8]
v,w=next((v,w) for v in o for w in o if v@w==0)
a=basis(b[:,(v+w)==0])
h=span(a)
hull=basis(h[(h@a.T%2).sum(1)==0])
def comp(a,b):
    m=list(a)
    for v in b:
        if len(basis(np.array(m+[v])))>len(m):m.append(v)
    return np.array(m[len(a):])
def subspaces(allow,k):
    def go(space,start):
        if len(space)==1<<k:
            yield space;return
        for i in range(start,len(allow)):
            if allow[i] and all(allow[j^i] and j^i>=i for j in space):yield from go(space+[j^i for j in space],i+1)
    yield from go([0],1)
r=span(comp(hull,a))
wt=((r[:,None,:]+span(hull))%2).sum(2)
valid=(wt%4==0).all(1)
allsub=list(subspaces(valid,4))
best=[s for s in allsub if not (wt[s]==4).any()]
print(len(allsub),len(best),Counter(int((wt[s]==4).sum()) for s in allsub))
def kernel(A):
    M=basis(A)
    I=np.argmax(M,axis=1)
    free=np.setdiff1d(np.arange(A.shape[1]),I)
    K=np.eye(A.shape[1],dtype=int)[free]
    K[:,I]=M[:,free].T
    return K
hist=Counter();codes=[];css=Counter();overlap=Counter()
for S in best:
    B=basis(np.vstack([hull,r[S]]))
    C=span(comp(B,kernel(B)))
    W=((C[:,None]+span(B))%2).sum(2)
    ext=list(subspaces((W%4==0).all(1),2))
    good=[e for e in ext if not (W[e]==4).any()]
    hist[len(good)]+=1
    d=int(W[1:].min())
    css[(d,len(good))]+=1
    for e in good:
        M=basis(np.vstack([B,C[e]]))
        assert len(M)==12 and len(basis(np.vstack([M,a])))==16
        codes.append((M,B))
        overlap[int((W[1:]==d).sum())]+=1
print(hist,css,overlap)
assert len(set(m.tobytes() for m,q in codes))==len(codes)==128
M,B=next((m,h) for m,h in codes if min(span(kernel(h))[1:].sum(1))==4)
Golay=span(M)
assert Counter(Golay.sum(1))=={0:1,8:759,12:2576,16:759,24:1}
from itertools import combinations
five=Counter(t for x in Golay[Golay.sum(1)==8] for t in combinations(np.flatnonzero(x),5))
assert len(five)==42504 and set(five.values())=={1}
# Integer numerators, common divisor sqrt(8). Generators 4D24, 2G24 and a shifted all-odd vector.
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
I=np.eye(24,dtype=int)
rows=np.vstack([4*(I[:-1]-I[-1]),8*I[-1],2*M,np.ones(24,int)-4*I[-1]])
T=hermite_normal_form(sp.Matrix(rows.T)).T
L=T*T.T/8
assert all(t.is_Integer for t in L) and all(t%2==0 for t in L.diagonal()) and L.det()==1
out=dict(binary_basis=b.tolist(),weights={int(k):v for k,v in Counter(words.sum(1)).items()},deleted=np.flatnonzero(v+w).tolist(),hull=hull.tolist(),extensions=hist,css={str(k):v for k,v in css.items()},css_generators=B.tolist(),golay=M.tolist(),leech_numerator=np.array(T,int).tolist(),minimum_count=1104+759*128+4096*24)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')

assert len(hull)==6 and len(a)==14 and len(best)==80 and len(allsub)==270
assert len({tuple(u+v) for i,u in enumerate(o) for v in o[:i] if u@v==0})==270
