"""Exact cubic oscillator Gram operators in unnormalized monomial bases."""
from itertools import combinations_with_replacement,combinations
from collections import Counter,defaultdict
from pathlib import Path
import json
from math import prod
from fractions import Fraction
import numpy as np
from scipy.sparse import coo_matrix,identity

def gram(n,T):
    basis={a:i for i,a in enumerate(combinations_with_replacement(range(27),n))}
    buckets=defaultdict(list)
    for a,i in basis.items():
        for t,s in T.items():
            b=tuple(sorted(a+t))
            buckets[b].append((i,s,np.conj(s)*prod(b.count(j) for j in t)))
    rows=[];cols=[];vals=[]
    for entries in buckets.values():
        for i,_,u in entries:
            for j,v,_ in entries:
                rows.append(i);cols.append(j);vals.append(u*v)
    N=len(basis)
    return coo_matrix((vals,(rows,cols)),shape=(N,N),dtype=np.complex128 if any(isinstance(x,complex) for x in T.values()) else np.int64).tocsr()

def spectrum(n,T):
    H=gram(n,T)
    roots=sorted({(a+9)*(b+5)*(c+1) for a in range(n+1) for b in range(a+1)
                  for c in range(b+1) if a+b+c==n})
    I=identity(H.shape[0],format='csr',dtype=np.int64)
    P=I
    hist={}
    for j,r in enumerate(roots):
        P=P@(H-r*I)
        P.eliminate_zeros()
    assert P.nnz==0
    for r in roots:
        P=I
        for p in roots:
            if p!=r:P=P@(H-p*I)
        m=Fraction(int(P.diagonal().sum()),prod(r-p for p in roots if p!=r))
        assert m.denominator==1 and m>0
        hist[r]=int(m)
    assert sum(hist.values())==H.shape[0]
    return hist
def run():
    d=json.loads(Path(__file__).with_name('toe_20261216_cubic_memory.json').read_text())
    T={tuple(i for i in t if i!=27):s for t,s in zip(d['blocks'],d['signs']) if 27 in t}
    assert len(T)==45
    result={}
    for n in range(4):
        result[n]=spectrum(n,T)
        print(n,result[n],flush=True)
    # degree two sign test via the five triangles through each vertex
    H=gram(2,T)
    I=identity(378,dtype=np.int64)
    assert ((H-55*I)@(H-60*I)).nnz==0
    defect=Counter()
    for t in T:
        S=dict(T)
        S[t]*=-1
        A=gram(2,S)
        defect[((A-55*I)@(A-60*I)).nnz]+=1
    print(defect)
    triples=defaultdict(list)
    lines=list(T)
    for a in combinations(range(45),3):
        v={i for j in a for i in lines[j]}
        if len(v)==9:triples[tuple(sorted(v))].append(a)
    assert max(map(len,triples.values()))==2
    grids=[a+b for L in triples.values() for a,b in combinations(L,2)]
    assert len(grids)==120 and all(prod(T[lines[i]] for i in g)==-1 for g in grids)
    def basis(rows):
        piv={}
        for v in rows:
            while v:
                j=v.bit_length()
                if j not in piv:
                    piv[j]=v
                    break
                v^=piv[j]
        return list(piv.values())
    assert len(basis(sum(1<<i for i in t) for t in lines))==21
    import sympy as sp
    from sympy.matrices.normalforms import smith_normal_form
    A=sp.Matrix([[int(i in t) for i in range(27)] for t in lines])
    R=sp.Matrix([[int(i in g[:3])-int(i in g[3:]) for i in range(45)] for g in grids])
    gram_grid=R.T*R
    snf=[int(abs(i)) for i in smith_normal_form(R,domain=sp.ZZ).diagonal() if i]
    print(gram_grid.eigenvals(),snf,A.rank(),flush=True)
    assert R*A==sp.zeros(120,27)
    columns=[sum(1<<j for j,g in enumerate(grids) if i in g) for i in range(45)]
    V=basis(columns)
    assert len(V)==24 and all(v.bit_count()==16 for v in columns)
    def span(L):
        a=[0]
        for v in L:a.extend([x^v for x in a])
        return a
    counts=Counter((a^b).bit_count() for a in span(V[:12]) for b in span(V[12:]))
    print(counts,flush=True)
    # Coefficients in the trace of H^3 for all sign gauges
    def moment(S):
        H=gram(3,S)
        return int((H@H@H).diagonal().sum())
    base=moment(T)
    assert snf==[1]*24 and A.rank()==21 and gram_grid.eigenvals()=={30:24,0:21}
    angles=np.random.default_rng(42).normal(size=45)
    H=gram(3,{t:complex(T[t]*np.exp(1j*a)) for t,a in zip(lines,angles)})
    predicted=base+72*sum(1-np.cos(np.array(R,float)@angles))
    assert abs((H@H@H).diagonal().sum()-predicted)<1e-5
    for S in [dict.fromkeys(T,1),{t:v*(-1 if i==0 else 1) for i,(t,v) in enumerate(T.items())}]:
        w=sum(prod(S[lines[i]] for i in g)>0 for g in grids)
        assert moment(S)==base+144*w
    return dict(spectrum=result,degree_two_flip_residuals=dict(defect),grids=grids,
                lines=lines,smith=snf,grid_spectrum={int(k):v for k,v in gram_grid.eigenvals().items()},third_moment=base,grid_violation_histogram=dict(sorted(counts.items())))
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
