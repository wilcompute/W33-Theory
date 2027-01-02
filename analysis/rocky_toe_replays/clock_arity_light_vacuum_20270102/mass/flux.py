"""Occupation-conditioned flux in tetrahedral 3x3 ladder: exact asymptotic minors."""
import itertools as it, math, json
import numpy as np
import sympy as s
from pathlib import Path
HERE=Path(__file__).resolve().parent
h=s.Symbol("h")
def matrix(f):
    v=np.vstack((np.ones((1,2),int),np.cumprod(np.array(f,dtype=int).reshape(2,2),axis=0)))
    N=np.zeros((9,9),int)
    for a,b in it.product(range(3),repeat=2):
        if a<2:N[(a+1)*3+b,a*3+b]=1
        if b<2:N[a*3+b+1,a*3+b]=v[a,b]
    return N
def wedge_coeff(N,k,d):
    # Complementary minors of D=hI+N; degree d integer coefficients.
    # Coefficient from selecting d diagonal h terms and all other N entries.
    # Sympy determinant on integer block for each term; alternatively
    # use exact polynomial interpolation (det degree <=m).
    m=9-k;subs=list(it.combinations(range(9),m))
    # For a fixed row/col set, use subset expansion of shared diagonal slots.
    M=np.zeros((len(subs),len(subs)),dtype=np.int64)
    from functools import lru_cache
    @lru_cache(None)
    def determinant(rows,cols):
        if not rows:return 1
        a=rows[0];t=0
        for j,b in enumerate(cols):
            if N[a,b]:t+=(-1)**j*int(N[a,b])*determinant(rows[1:],cols[:j]+cols[j+1:])
        return t
    for i,A in enumerate(subs):
        for j,B in enumerate(subs):
            for C in it.combinations(sorted(set(A)&set(B)),d):
                AA=tuple(a for a in A if a not in C);BB=tuple(b for b in B if b not in C)
                sign=(-1)**sum(A.index(c)+B.index(c) for c in C)
                M[i,j]+=sign*determinant(AA,BB)
    return M
def exact(N):
    r=[s.Matrix(np.linalg.matrix_power(N,k)).rank() for k in range(6)]
    if r!=[9,6,4,2,1,0]:return {'ranks':r}
    c=[]
    for k,d in [(1,4),(2,1),(3,0)]:
        M=wedge_coeff(N,k,d)
        # All lower terms vanish by Smith exponents (Jordan block sizes
        # inferred independently from ranks); direct check degree0 for k2.
        assert np.count_nonzero(M)>0
        rows,cols=np.nonzero(M);a,b=rows[0],cols[0]
        assert np.array_equal(M*M[a,b],np.outer(M[:,b],M[a,:]))
        c.append(int(np.sum(M*M)))
    ratio2=s.Rational(c[1]**3,c[0]**3*c[2])
    return dict(ranks=r,wedge_norm_squared=c,asymptotic_ratio=str(s.sqrt(ratio2)),ratio=float(s.sqrt(ratio2)))
def main():
    rows=[]
    for f in it.product([1,-1],repeat=4):
        N=matrix(f);g=np.sort(np.linalg.svd(np.eye(9)+3*np.sqrt(2)*N,compute_uv=False))
        row=dict(flux=list(f),light=list(g[:3]),gap4=float(g[3]),ratio=float(g[0]*g[2]/g[1]**2),vacuum=float(-g.sum()))
        row.update({'exact':exact(N)})
        rows.append(row)
    best=min(rows,key=lambda x:x['vacuum'])
    assert best['flux']==[1]*4
    off=[r for r in rows if r['flux'] in ([1,-1,1,1],[1,1,-1,1])]
    assert all(r['ratio']<1/6 and r['exact']['ratio']<1/6 for r in off)
    print('positive',best)
    print('interference',off)
    (HERE/'flux.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
