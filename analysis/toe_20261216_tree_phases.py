"""Exact determinant phases, metric and a second prime for the control certificate."""
import math
import sympy as s
import toe_20261216_cycle_holonomy as c

def invariants(m):
    I,B=c.graph(m)
    C=s.Matrix(B[:-1])
    L=C*C.T
    P=s.eye(len(I))-C.T*L.inv()*C
    w=s.Matrix([int(c.w[i]) for i in I])
    j=I.index(12)
    x=P[j,j]
    y=sum(P[i,i]*v for i,v in enumerate(w))
    g=(s.diag(*P.diagonal())-P.multiply_elementwise(P))
    assert g*s.ones(len(I),1)==s.zeros(len(I),1)
    R=s.eye(len(I))[:,j].row_join(w)
    metric=R.T*g*R
    assert metric.det()>0
    return dict(trees=str(L.det()),pin=str(x),mask=str(y),
                determinant_order=math.lcm(int(x.q),int(y.q)),
                metric=[[str(v) for v in row] for row in metric.tolist()])

if __name__=='__main__':
    data=c.json.loads((c.root/'toe_20261216_cycle_holonomy_results.json').read_text())
    assert c.w.tolist()==data['weights']
    assert len(data['rows'])==32
    c.p=1000033
    assert s.isprime(c.p) and s.isprime(data['prime'])
    second=c.sweep()
    for a,b in zip(data['rows'],second['rows'],strict=True):
        assert a['marks']==b['marks']
        for u,v in zip(a['checks'],b['checks'],strict=True):
            assert u[:3]==v[:3] and u[3] and v[3]
    result=dict(full=invariants([]),native=invariants(c.M[0]),
                second_prime=c.p,checks=sum(len(r['checks']) for r in second['rows']))
    print(result)
    (c.root/'toe_20261216_tree_phases_results.json').write_text(c.json.dumps(result,indent=2)+'\n')
