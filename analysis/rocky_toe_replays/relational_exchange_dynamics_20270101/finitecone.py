"""Finite Lorentz comparator on PG(3,3), exact integer arithmetic."""
from itertools import product, combinations
from collections import Counter
from pathlib import Path
import json
import numpy as np
G=np.diag([2,1,1,1])
def canon(v):
    v=np.asarray(v,dtype=np.int64)%3
    return tuple((v*next(int(x) for x in v if x))%3)
P=np.array(sorted({canon(v) for v in product(range(3),repeat=4) if any(v)}))
Q=P[np.einsum('ni,ij,nj->n',P,G,P)%3==0]
pairs=list(combinations(range(4),2))
def alt(z):
    A=np.zeros((4,4),dtype=np.int64)
    for (i,j),x in zip(pairs,z):A[i,j]=x;A[j,i]=-x
    return A%3
def pf(z):return (z[0]*z[5]-z[1]*z[4]+z[2]*z[3])%3
forms={canon(z):alt(z) for z in product(range(3),repeat=6) if pf(z)}
def graph(A):
    M=(Q@A@Q.T)%3==0;np.fill_diagonal(M,False);return M
def independent(M):
    for n in range(10,0,-1):
        if any(not M[np.ix_(c,c)].any() for c in combinations(range(10),n)):return n
def components(M):
    left=set(range(len(M)));sizes=[]
    while left:
        stack=[left.pop()];n=0
        while stack:
            i=stack.pop();n+=1
            for j in set(np.where(M[i])[0])&left:left.remove(j);stack.append(j)
        sizes.append(n)
    return tuple(sorted(sizes))
def classify(A):
    M=graph(A);d=tuple(sorted(map(int,M.sum(0))))
    return (int(M.sum()//2),d,components(M),independent(M))
def basis(cols=()):
    if len(cols)==4:yield np.stack(cols,axis=1);return
    for v in vec:
        if v@G@v%3==G[len(cols),len(cols)] and all(u@G@v%3==0 for u in cols):yield from basis(cols+(v,))
vec=np.array(list(product(range(3),repeat=4)))
O=list(basis())
assert len(O)==1440 and len(forms)==234 and len(Q)==10
left=set(forms);orbits=[]
while left:
    z=min(left);A=forms[z]
    orb={canon([(B.T@A@B)[i,j] for i,j in pairs]) for B in O}
    assert orb<=left
    left-=orb
    cls=classify(A)
    assert all(classify(forms[x])==cls for x in orb)
    T=(G@A)%3
    # characteristic invariants: traces modulo 3, det = detG*pf^2=2
    M=graph(A)
    orbits.append(dict(size=len(orb),stabilizer=1440//len(orb),representative=list(map(int,z)),edges=cls[0],degree=cls[1],components=cls[2],independence=cls[3],trace_T2=int(np.trace(T@T)%3),adjacency=M.astype(int).tolist(),null_line_intersections=dict(Counter(int(n) for n in []))))
# every line of PG(3,3) via pair span; counts for symplectic isotropic lines
lines=sorted({tuple(sorted({canon(a),canon(b),canon(a+b),canon(a-b)})) for a,b in combinations(P,2)})
assert len(lines)==130
qs=set(map(tuple,Q))
for o in orbits:
    A=forms[tuple(o['representative'])]
    L=[l for l in lines if np.array(l[0])@A@np.array(l[1])%3==0]
    assert len(L)==40
    o['null_line_intersections']=dict(sorted(Counter(len(set(l)&qs) for l in L).items()))
    assert o['null_line_intersections'].get(2,0)==o['edges']
    M=graph(A).astype(np.int64)
    o['triangles']=int(np.trace(M@M@M)//6)
    o['four_cycles']=int((np.trace(np.linalg.matrix_power(M,4))-2*o['edges']-4*sum(int(d)*(int(d)-1)//2 for d in M.sum(0)))//8)
    # Closure under Pauli commutator: both phases of a ray allow + and -.
    present=set(map(tuple,Q))
    levels=[len(present)]
    while True:
        new=set(present)
        for a,b in combinations(sorted(present),2):
            a=np.array(a);b=np.array(b)
            if a@A@b%3:
                new|={canon(a+b),canon(a-b)}
        if new==present:break
        present=new;levels.append(len(present))
    o['pauli_commutator_ray_closure']=levels
    assert len(present)==40
    # Null selector versus reference-free commutator average.
    from fractions import Fraction
    o['mean_commutator_phase']=str((3*Fraction(o['edges'],45)-1)/2)

print(json.dumps(orbits,indent=1))
result={'projective_points':len(P),'null_points':len(Q),'symplectic_forms':len(forms),'orthogonal_group_order':len(O),'orbits':orbits}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
