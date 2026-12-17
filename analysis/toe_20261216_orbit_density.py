"""Cubic orbit Jacobian and finite determinant modes."""
import json
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import sympy as sp
import numpy as np

def read(stem):
    return json.loads(Path(__file__).with_name('toe_20261216_switch_cubic.json').read_text())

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
    x,y,z=sp.symbols("x y z")
    v=[0]*27
    for i,k in enumerate(tri[0],1):
        v[k]=[x,y,z][i-1]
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
        if sym==-1:Y=Y[[i for i in range(27) if i not in tri[0]],:]
        Y0=Y.subs({x:1,y:2,z:3})
        for vec in Y0.nullspace():assert Y*vec==sp.zeros(Y.rows,1)
        D=sp.factor(Y[:,list(Y0.rref()[1])].det(method="domain-ge"))
        delta=((x*x-y*y)*(x*x-z*z)*(y*y-z*z))**4
        assert sp.simplify(D/delta) in (-1,1) if sym==-1 else sp.simplify(D/(delta*x*y*z)) in (-3,3)
        dims.append([K.cols,Y0.rank()])
    assert dims==[[36,24],[42,27]]
    modes={}
    for n in [1,2,8,64,1024]:
        L=sp.assoc_laguerre(3,sp.Rational(9*n,4)-1,x)
        roots=np.array(list(map(float,sp.nroots(L))))
        u=roots/roots.sum()
        assert max(abs(9*n/r+sum(8/(r-s) for s in u if s!=r)-(27*n+24)) for r in u)<1e-6
        modes[n]=u.tolist()
    return dict(modes=modes,finite=finite(),jacobian_power=8)
def finite():
    from scipy.optimize import root
    results={}
    for t in [0.01,0.1,1,10,100]:
        def grad(u):
            a=np.array([u[0],u[1],1-sum(u)])
            p=a.prod()
            r=4*p/(t*(1+t)**2+4*p)
            g=(9+r)/a+8/(t+a)+np.array([sum(8/(x-y) for y in a if x!=y) for x in a])
            return g[:2]-g[2]
        sol=root(grad,[.1,.29],tol=1e-12)
        a,b=sol.x
        assert 0<a<b<1-a-b and max(abs(grad(sol.x)))<1e-7
        results[str(t)]=list(map(float,[a,b,1-a-b]))
    return results

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
