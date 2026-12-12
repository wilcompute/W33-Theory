"""Charge-flow and equivariant kernel audit of all 45 vectorlike candidates."""
import json
from pathlib import Path
from itertools import product,permutations,combinations
from collections import Counter
import numpy as np
import sympy as sp

def audit(rows):
    def exponents(D):
        n=len(D);vals=[0]
        for k in range(1,n+1):
            m=min(sum(D[i,j] for i,j in zip(R,p)) for R in combinations(range(n),k) for C in combinations(range(n),k) for p in permutations(C))
            if m>=100:return vals,[int(x) for x in np.diff(vals)]+['infinite']*(n-k+1)
            vals.append(int(m))
        return vals,[int(x) for x in np.diff(vals)]
    # Explicit independent symmetric coefficient witness for attainable valuations.
    rng=np.random.default_rng(1290012);stats=Counter();out=[]
    for row in rows:
        F=[x-1 for x in row['pair_families']];c=row['third']-1
        ans={}
        for label,which in [('cover_forced',0),('cover_possible',1)]:
            ds=np.full((3,3),100,dtype=int);np.fill_diagonal(ds,0)
            for i,j in product(range(3),repeat=2):
                if i!=j and row['h1_singlets'][f'{i+1}{j+1}'][which]>0:ds[j,i]=1
            for k,i,j in product(range(3),repeat=3):ds[i,j]=min(ds[i,j],ds[i,k]+ds[k,j])
            modes=list(product(range(3),F))
            D=np.array([[min(ds[i,a]+ds[j,b],ds[i,b]+ds[j,a]) for j,b in modes] for i,a in modes])
            vals,exp=exponents(D);stats[(label,tuple(exp))]+=1
            # Verify generic minor valuations in a random symmetric polynomial
            # witness, using integer determinant expansions for k<=6.
            W=rng.integers(1,100,size=(6,6));W=np.triu(W)+np.triu(W,1).T
            for k,goal in enumerate(vals[1:],1):
                good=False
                for R in combinations(range(6),k):
                    for C in combinations(range(6),k):
                        z=0
                        for p in permutations(C):
                            if sum(D[i,j] for i,j in zip(R,p))!=goal:continue
                            v=(-1)**sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))
                            for i,j in zip(R,p):v*=int(W[i,j])
                            z+=v
                        if z:good=True;break
                    if good:break
                assert good,(D,k,goal)
            ans[label]=dict(distance=ds.tolist(),degree_matrix=D.tolist(),minor_valuations=vals,exponents=exp)
        # Equivariant index: chiral missing family H^1 is regular (3,0)
        # by free action and vanishing other cohomology. Bar multiplicities
        # not fixed by total h2, enumerate all possible char allocations.
        k=row['cohom'][row['majorana_rescue_forced'][0]-1][2]
        assert k==3 and row['cohom'][c]==[0,3,0,0]
        allocations=[a for a in product(range(4),repeat=3) if sum(a)==3]
        cases=Counter('absent' if a[r]==0 else 'hyperplane' if a[r]==1 else 'automatic_kernel' for a in allocations for r in range(3))
        out.append(dict(L=row['L'],families=row['pair_families'],missing=row['third'],rescue=row['majorana_rescue_forced'],**ans))
    assert len(rows)==45
    # Conditional linear algebra: nonzero invariant singlet in kernel of
    # r <= 3 scalar evaluations always exists for singlet dimension >=18.
    # No claim its Majorana coefficient survives that linear kernel.
    x=sp.symbols('x:18');A=sp.Matrix([[int(i==j) for j in range(18)] for i in range(3)])
    assert len(A.nullspace())==15
    return dict(counts={str(k):v for k,v in stats.items()},rows=out,
        equivariant_allocations=allocations,selected_character_cases=dict(cases),
        invariant_singlet_kernel_lower_if_regular_and_18_modes=15,
        scope='cover charge-flow only for valuations; equivariant index and conditional F-term kernel, not actual cohomological products or Z3 multiplicities')
if __name__=='__main__':
    import sys
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'data/explore_pass12900b_vectorlike_singlet_lifting.json'
    print(json.dumps(audit(json.loads(p.read_text(encoding='utf-8-sig'))['rows']),indent=2))
