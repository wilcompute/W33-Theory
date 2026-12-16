"""Exact reversible controller periods via Gram recurrence and return operator."""
import toe_20261216_adjoint_switch as e
import numpy as np,json
from pathlib import Path

def run():
    W=np.array([[e.idx[tuple(x)] for x in e.R-e.dot[i,:,None]*e.R[i]] for i in range(240)]).tolist()
    rng=np.random.default_rng(81)
    rows=[]
    for _ in range(48):
        x=tuple(map(int,rng.integers(240,size=6)))
        a,b,c,d,f,g=x
        def gram(u):
            return tuple(e.dot[i,j] for k,i in enumerate(u) for j in u[:k])
        h=gram(x)
        q=0
        for j in range(1,2000001):
            a,b,c,d,f,g=W[a][b],c,d,f,g,a
            y=a,b,c,d,f,g
            if not q and gram(y)==h:
                q=j
                U=e.R[list(y)]
            if y==x:break
        assert y==x and j%q==0
        # V^+ U acts on row vectors, zero on the orthogonal complement.
        import sympy as s
        V=s.Matrix(e.R[list(x)])
        ids=list(V.T.rref()[1])
        B=V[ids,:]
        A=B.T*(B*B.T).inv()*s.Matrix(U)[ids,:]
        assert V*A==s.Matrix(U) and V*(A**(j//q))==V
        poly=s.factor(A.charpoly().as_expr())
        rows.append([x,len(ids),q,j//q,j,str(poly)])
    return rows
if __name__=='__main__':
    rows=run()
    print(rows[0],max(rows,key=lambda r:r[4]))
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
