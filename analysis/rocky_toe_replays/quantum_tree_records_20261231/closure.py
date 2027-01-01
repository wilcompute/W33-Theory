"""Overlapping native tree parent normal generators; integer Lie rank certificates."""
from itertools import combinations
import numpy as np
import sympy as s
import json
from pathlib import Path
def parents(n, kind='face'):
    if kind=='face':cells=[tuple(range(i,i+4)) for i in range(n)]
    else:
        cells=[(0,1,2,3)]
        for i in range(1,n):
            prev=cells[-1]; incoming=(prev[2],prev[3]) if i==1 else (prev[1],prev[2])
            cells.append((*incoming,2*i+2,2*i+3))
    edges=sorted(set(e for c in cells for e in combinations(c,2)))
    mats=[]
    for c in cells:
        B=np.zeros((len(c),len(edges)),dtype=np.int64)
        for j,(a,b) in enumerate(edges):
            if a in c and b in c: B[c.index(a),j]=1; B[c.index(b),j]=-1
        mats.append(B.T@B)
    return cells,edges,mats
def lie(gs,p):
    # i mod p converts compact anti-Hermitian to finite-field matrices, scalar ignored.
    gs=[g%p for g in gs]; bases={}; q=[]; depth=[]
    def add(a,d):
        v=a.reshape(-1).copy()%p
        for k,b in bases.items():
            if v[k]:v=(v-int(v[k])*b)%p
        nz=np.flatnonzero(v)
        if len(nz):
            k=int(nz[0]);v=v*pow(int(v[k]),-1,p)%p
            bases[k]=v; q.append(v.reshape(gs[0].shape));depth.append(d)
    for g in gs:add(g,1)
    i=0
    while i<len(q):
        for g in gs:add(g@q[i]-q[i]@g,depth[i]+1)
        i+=1
    return len(q),{str(d):depth.count(d) for d in sorted(set(depth))}
def run():
    rows=[]
    for n in range(2,7):
        cells,edges,H=parents(n)
        # Each native tetra h=-4 B^T B. Scale is irrelevant to Lie span.
        M=len(edges); k=M-s.Matrix(np.vstack(H)).rank()
        gens=H
        vals=[lie(gens,p) for p in [257,509]]
        A=H[0]@H[1]-H[1]@H[0]
        span_start=np.column_stack([g.ravel() for g in H]+[A.ravel()])
        R=s.Matrix(span_start)
        nest=H[0]@A-A@H[0]
        r0=R.rank(); r1=R.row_join(s.Matrix(nest.ravel())).rank()
        rows.append(dict(cells=n,edges=M,common_dark=int(k),lie_ranks=[v[0] for v in vals],depth=vals[0][1],first_bracket_rank=int(r0),nested_rank=int(r1)))
    # shared face pair, analytic principal overlaps, all six rank-3 projection eigenvalues.
    _,_,H=parents(2)
    P,Q=s.Matrix(H[0])/4,s.Matrix(H[1])/4
    ev=(P*Q*P).eigenvals()
    assert ev=={s.Rational(9,16):2,0:7}
    # exact support lower bound nested commutators: one added far-end vertex edge per new cell.
    supports=[]
    for n in range(2,9):
        _,e,H=parents(n)
        C=H[0].copy()
        for h in H[1:]:C=h@C-C@h
        # edge exclusively at cell1 (vertex0) and exclusively at last cell (vertex n+2)
        first=[i for i,x in enumerate(e) if 0 in x];last=[i for i,x in enumerate(e) if n+2 in x]
        far=C[np.ix_(first,last)]
        supports.append(dict(cells=n,nested_order=n,far_nonzero=int(np.count_nonzero(far)),max_abs=int(np.abs(far).max())))
    # Single-edge overlap chain: exact nonzero arbitrary-range nested word.
    long=[]
    for n in range(2,21):
        cells,e,H=parents(n,'edge')
        for i,j in combinations(range(n),2):
            assert len(set(cells[i])&set(cells[j]))==(2 if j==i+1 else min(1,len(set(cells[i])&set(cells[j]))))
        a=e.index((0,2)); b=e.index(tuple(sorted((cells[-1][0],cells[-1][3]))))
        C=H[0]
        for h in H[1:]:C=h@C-C@h
        assert abs(C[a,b])==1
        long.append(dict(cells=n,endpoint_matrix_element=int(C[a,b])))
    return dict(edge_chain=long,rows=rows,pair_principal_squared={str(k):v for k,v in ev.items()},far=supports)
if __name__=='__main__':
    r=run();print(json.dumps(r,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
