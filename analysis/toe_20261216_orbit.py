"""Exact normal slice for the cubic, and two angular heat tests."""
import json
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import sympy as sp
import numpy as np

def read(stem):
    return json.loads(Path(__file__).with_name('toe_20261216_'+stem+'.json').read_text())

def run():
    data=read('switch_cubic')
    tri=data['triples']
    signs=data['families'][0]['signs']
    T=np.zeros((27,27,27),dtype=int)
    for t,s in zip(tri,signs):
        for p in permutations(t):
            T[p]=s
    assert np.array_equal(T.reshape(27,-1)@T.reshape(27,-1).T,10*np.eye(27))
    for t in tri:
        parts=[[j for u in tri if i in u and u!=t for j in u if j!=i] for i in t]
        assert list(map(len,parts))==[8]*3 and sorted(sum(parts,[])+t)==list(range(27))
    # Differential of N under real skew or i times real symmetric generators
    v=[0]*27
    for i,k in enumerate(tri[0],1):
        v[k]=i
    dims=[]
    for sym in [-1,1]:
        pairs=list((combinations if sym==-1 else combinations_with_replacement)(range(27),2))
        M={}
        B={}
        for k,(i,j) in enumerate(pairs):
            for a,b,c in [(i,j,1)]+([(j,i,sym)] if i!=j else []):
                B[a,k]=c*v[b]
                for t,s in zip(tri,signs):
                    if a in t:
                        u=tuple(sorted([x for x in t if x!=a]+[b]))
                        row=M.setdefault(u,{})
                        row[k]=row.get(k,0)+c*s
        A=sp.SparseMatrix(len(M),len(pairs),{(i,j):x for i,row in enumerate(M.values()) for j,x in row.items()})
        K=sp.Matrix.hstack(*A.nullspace())
        Y=sp.SparseMatrix(27,len(pairs),B)*K
        if sym==1:
            Y=Y.row_join(sp.Matrix(v))
        else:
            assert Y[tri[0],:]==sp.zeros(3,Y.cols)
        dims.append([K.cols,Y.rank()])
    assert dims==[[36,24],[42,27]]
    rng=np.random.default_rng(236)
    for _ in range(40):
        z=rng.normal(size=27)+1j*rng.normal(size=27)
        H=T@z
        S=np.vdot(z,z).real
        g=H@z/2
        Q=np.vdot(g,g).real
        P=abs(g@z/3)**2
        for t in [0.2,1,7]:
            f=(t**3+S*t*t+Q*t+P)**8*(t*(t+S)**2+4*P)
            assert abs(np.linalg.slogdet(t*np.eye(27)+H.conj().T@H)[1]-np.log(f))<1e-9
    # Axes vs a direction orthogonal to one line (difference of two oriented axes).
    # Distinct inner products +/-1/3, difference squared norm 4/3.
    a=[9]+[1]*27
    b=[3]*12+[0]*16
    moments=lambda x:[sum(i**k for i in x) for k in (1,2,3)]
    assert moments(a)==[36,108,756] and moments(b)==[36,108,324]
    # Angular proper-time coefficients axis minus rank-12 comparator.
    # b has zero modes. Add a common positive IR mass squared.
    shifts={}
    for r in [sp.Rational(1,10),1,10]:
        def delta(k):
            return sum(s*(i+r)**k*sp.log(i+r) for s,L in [(1,a),(-1,b)] for i in L)
        shifts[str(r)]=[float(x.evalf()) for x in [-delta(2)/2,-delta(1)/12,-delta(0)/6]]
    assert all(x<0<y and z<0 for x,y,z in shifts.values())
    return dict(generator_dim_and_tangent=dims,frames=len(tri),complex_tests=40,
                contraction=10,moments=[moments(a),moments(b)],relative_vacuum_R_F2=shifts)

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
