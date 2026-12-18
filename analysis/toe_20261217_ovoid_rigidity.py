"""Exact uniqueness and rank on every collapsed ovoid face of the Gram spectrahedron."""
import json,sympy as s,networkx as nx
from pathlib import Path
from itertools import combinations
lines=json.loads(Path(__file__).with_name('toe_20261217_dark_tetra.json').read_text())['lines']
B=s.Matrix([[int(i in c) for i in range(40)] for c in lines])
G=nx.Graph()
for c in lines:G.add_edges_from(combinations(c,2))
O=[sorted(c) for c in nx.find_cliques(nx.complement(G)) if len(c)==10]
assert O
rows=[]
for o in O:
    u=sorted(set(range(40))-set(o))
    N=s.Matrix.hstack(*B[:,u].nullspace())
    assert N.cols==5
    D=s.Matrix([[N[i,j]*N[i,k] for j in range(5) for k in range(j+1)] for i in range(30)])
    assert D.rank()==15
    H=12*N*(N.T*N).inv()*N.T
    assert H.diagonal()==2*s.ones(1,30) and set(H)=={-2,-1,0,1,2}
    # Simple roots of A5, then recover all 30 distinct length-two roots.
    def extend(ids):
        if len(ids)==5:return ids
        for j in range(30):
            if all(H[j,k]==(-1 if m==len(ids)-1 else 0) for m,k in enumerate(ids)):
                z=extend(ids+[j])
                if z:return z
    ids=extend([])
    assert ids
    simple=s.eye(6)[:5,:]-s.eye(6)[1:,:]
    R=H[:,ids]*H[ids,ids].inv()*simple
    assert H==R*R.T and set(R)=={-1,0,1} and len(set(map(tuple,R.tolist())))==30
    Y=s.zeros(40,7)
    for i in o:Y[i,0]=-3
    for j,i in enumerate(u):
        Y[i,0]=1
        Y[i,1:]=2*R[j,:]
    assert B*Y==s.zeros(40,7)
    for c in lines:assert Y[c,:]*Y[c,:].T==12*s.eye(4)-3*s.ones(4)
    rows.append(dict(ovoid=o,simple_roots=[u[j] for j in ids]))
print(len(rows))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
