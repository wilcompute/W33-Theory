"""Toric tree curvature and exceptional root tests, exact integers/rationals."""
from itertools import combinations,permutations
import sympy as s
from pathlib import Path
import json

def ricci(edges):
    n=1+max(max(e) for e in edges)
    B=s.Matrix([[int(i==a)-int(i==b) for a,b in edges] for i in range(n-1)])
    X=[]
    for T in combinations(range(len(edges)),n-1):
        if B[:,T].det():X.append([int(j not in T) for j in range(len(edges)-1)])
    L=s.Matrix(X)
    k=L.cols
    # derivatives at log weights zero of log det(cov).
    # det(cov)=det(sum exp(x.t) [1;x][1;x]^T)/Z^(k+1)
    Y=s.ones(L.rows,1).row_join(L)
    H=(Y.T*Y).inv()
    M=[
        Y.T*s.diag(*L[:,i])*Y for i in range(k)]
    G=L.T*(s.eye(L.rows)-s.ones(L.rows)/L.rows)*L/L.rows
    R=s.zeros(k)
    for i in range(k):
        for j in range(k):
            d2=Y.T*s.diag(*L[:,i].multiply_elementwise(L[:,j]))*Y
            R[i,j]=(k+1)*G[i,j]-(H*d2-H*M[i]*H*M[j]).trace()
    # twice the complex tensor ratio in the real FS convention
    A=2*G.inv()*R
    return dict(trees=len(X),metric=str(G),ricci_endomorphism=str(A),
                eigenvalues={str(x):v for x,v in A.eigenvals().items()})

def exceptional():
    # roots scaled by three in R9
    roots={tuple(3*(int(j==a)-int(j==b)) for j in range(9)) for a,b in permutations(range(9),2)}
    su=set(roots)
    triples={tuple(3*int(i in t)-1 for i in range(9)) for t in combinations(range(9),3)}
    neg=lambda x:tuple(-i for i in x)
    roots|=triples|set(map(neg,triples))
    add=lambda a,b:tuple(x+y for x,y in zip(a,b))
    e6={a for a in roots if a[6]==a[7]==a[8]}
    a2={a for a in roots if not any(a[:6])}
    families=[[x for x in sorted(roots) if tuple(x[i]-x[6] for i in (7,8))==v]
              for v in [(-3,-3),(3,0),(0,3)]]
    assert (len(roots),len(e6),len(a2))==(240,72,6)
    assert [len(x) for x in families]==[27]*3
    assert all(len({x[:6] for x in f})==27 for f in families)
    assert all([x[:6] for x in f]==[x[:6] for x in families[0]] for f in families)
    F=families[0]
    cubic=[t for t in combinations(range(27),3) if not any(sum(F[j][i] for j in t) for i in range(6))]
    assert len(cubic)==45
    counts=[sum(i in t for t in cubic) for i in range(27)]
    assert set(counts)=={5}
    # Root addition closure, including conjugate generator.
    a=min(triples)
    S=su|{a,neg(a)}
    sizes=[len(S)]
    while True:
        U=S|({add(x,y) for x,y in combinations(S,2)}&roots)
        if U==S:break
        S=U
        sizes.append(len(S))
    assert S==roots
    assert all(sum(x*x for x in r)==18 for r in roots)
    # Project family weights to E6 by averaging last three entries
    def wt(x):return x[:6]+(sum(x[6:])//3,)*3
    W=[wt(x) for x in F]
    assert all(sum(x[6:])%3==0 for x in F)
    adj=s.Matrix([[int(add(x,neg(y)) in e6) for y in W] for x in W])
    assert adj*adj==8*s.eye(27)+2*adj+8*s.ones(27)
    return dict(root_closure=sizes,E6=len(e6),A2=len(a2),family_weights=W,
                cubic_support=cubic,schlafli=[27,16,10,8])

if __name__=='__main__':
    square=[(0,1),(1,2),(2,3),(3,0)]
    data={name:ricci(E) for name,E in [('cycle',square),('diamond',square+[(0,2)]),('K4',list(combinations(range(4),2)))]}
    assert data['cycle']['eigenvalues']=={'8':3}
    assert len(data['diamond']['eigenvalues'])>1
    data['exceptional']=exceptional()
    print([data[k]['eigenvalues'] for k in ('cycle','diamond','K4')],data['exceptional']['root_closure'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
