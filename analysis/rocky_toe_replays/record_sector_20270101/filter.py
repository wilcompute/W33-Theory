"""Exact localized preparation weights via the 20 three-cycles."""
from sectors import reps,it,key,np,t,json,p
import sympy as s
g=list(reps)
I=s.eye(60)
j=g.index(tuple(range(5)))
T=s.zeros(60)
for a,b in it.permutations(range(4),2):
    R=t[a]@t[b]
    for col,h in enumerate(g):
        T[g.index(key(R@np.eye(5,dtype=int)[list(h)])),col]+=1
for R in it.permutations(range(5),3):
    if 0 in R or R[0]!=min(R):continue
    W=np.eye(5,dtype=int)
    for a in (R[0],R[1],R[2],R[0]):W=t[a-1]@W
    for col,h in enumerate(g):
        T[g.index(key(W@np.eye(5,dtype=int)[list(h)])),col]+=1
assert T.T==T and set(T)=={0,1} and all(sum(T.row(i))==20 for i in range(60))
r=[20,0,5,-4]
projs=[]
for z in r:
    M=I
    for a in r:
        if z!=a:M=M*(T-a*I)/(z-a)
    assert M*M==M and T*M==z*M
    projs.append(M)
assert sum(projs,s.zeros(60))==I
assert [s.trace(M) for M in projs]==[1,18,16,25]
print([M[j,j] for M in projs])
(p/'filter.json').write_text(json.dumps(dict(eigenvalues=r,weights=[str(M[j,j]) for M in projs]),indent=1)+'\n')
