"""Exact check of the nonorthogonal variational pencils, including the larger test."""
import sympy as s,json
from pathlib import Path
p=Path(__file__)
data=json.loads(p.with_name('toe_20261218_effective.json').read_text())
out={}
for k in ['G4','D4','union4','all2','all4']:
    def mat(t):return s.Matrix(data[k][t]).applyfunc(s.Rational)
    H=-mat('element');G=mat('gram')
    assert all(G[:i,:i].det(method="domain-ge")>0 for i in range(1,G.rows+1))
    A=G.inv()*H
    f=s.factor(A.charpoly().as_expr())
    print(k,f)
    out[k]=str(f)
    if k=='all4':
        B=s.Matrix([[int(i%3!=1),int(i%3==1)] for i in range(24)])
        U=(B.T*B).inv()*B.T*A*B
        assert A*B==B*U
        print(U,U.eigenvals())
        out['restriction']=str(U)
p.with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
