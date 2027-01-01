"""Separate star permutation clocks from diagonal charge clocks."""
from itertools import permutations,product,combinations
from collections import Counter
import json
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent
A=list(permutations(range(1,5)))
cycles=set()
for a in A:
    P=np.eye(5,dtype=int)
    for i in a:P[[0,i]]=P[[i,0]]
    assert all(np.trace(np.linalg.matrix_power(P,i))==0 for i in range(1,5))
    cycles.add(tuple(sorted(tuple(np.linalg.matrix_power(P,i).flat) for i in range(1,5))))
assert len(cycles)==6
def mon(n):return [v for v in product(range(n+1),repeat=4) if sum(v)==n]
def ch(v,S):return tuple(sum(i*j for i,j in zip(a,v))%5 for a in S)
def fixed(S):return [(5-n,*v) for n in range(6) for v in mon(n) if not any(ch(v,S))]
# All weight permutations on the SAME coordinates.
assert len(fixed(A))==6 and len(fixed(A[:1]))==26
def viable(S):
    # f0 cubic carries target weight. x_i*c_i shares it.
    out=[]
    for v in mon(4):
        for b in mon(3):
            if ch(v,S)==ch(b,S):out.append((v,b))
    return out
full=viable(A)
assert len(full)==4 and all(max(v)==4 for v,b in full)
# For each pair of inequivalent cyclic actions count whether five independent
# cubic restrictions with a common target character can even be supported.
def possible(S):
    from sympy import Matrix
    for b in mon(3):
        t=ch(b,S)
        T=[v for v in mon(4) if ch(v,S)==t and max(v)!=4]
        if not T:continue
        idx={v:i for i,v in enumerate(mon(3))}
        # generic coefficients enforcing the syzygy
        import sympy as sp
        M=sp.zeros(5,20)
        for v in T:
            I=[i for i in range(4) if v[i]]
            for i in I[:-1]:
                y=sp.Symbol('a'+str(v)+str(i))
                for j,sgn in [(i,1),(I[-1],-1)]:
                    u=list(v);u[j]-=1
                    M[j,idx[tuple(u)]]+=sgn*y
        for v in idx:
            if ch(v,S)==t:M[4,idx[v]]=sp.Symbol('b'+str(v))
        if M.rank()==5:return True
    return False
pairs=[a for a in A if a[0]==1]
r=[possible([pairs[0],a]) for a in pairs[1:]]
print(r)
# Finite noncommutative control for the count law. Relative area of the
# first two counts, central mod q. Compare equal words at fixed last label.
def growth(q):
    states={((0,0,0,0),-1,0)}
    out=[]
    for n in range(1,17):
        states={(tuple(a+(i==j) for j,a in enumerate(c)),i,(u+(i==1)*c[0])%q)
                for c,l,u in states for i in range(4) if i!=l}
        out.append(len(states))
    return out
# Conference matrix of order six (Paley control)
C=np.ones((6,6),int)-np.eye(6,dtype=int)
for i,j in permutations(range(5),2):C[i+1,j+1]=1 if (i-j)%5 in [1,4] else -1
assert np.array_equal(C@C.T,5*np.eye(6,dtype=int))
def gauge(P):
    W=P*C
    return all(W[i,k]*W[j,k]==W[i,l]*W[j,l] for i,j,k,l in permutations(range(6),4))
sym=sum(gauge(C[np.ix_(a,a)]) for a in permutations(range(6)))
assert sym<720
o=dict(actions=len(cycles),one=len(fixed(A[:1])),all=fixed(A),compatible=full,pair_rank5=r,
       memories={q:growth(q) for q in (1,5,257)},six_symmetries=sym)
print(o)
(p/'clocks.json').write_text(json.dumps(o,indent=1)+'\n')
