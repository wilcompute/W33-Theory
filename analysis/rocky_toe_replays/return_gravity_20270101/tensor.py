"""Couple a two-clock stress to the actual seven-edge Regge assembly."""
from pathlib import Path
import sys,json,itertools as it
import sympy as s
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'curved_superconnection_robust_histories_20270102'/'gravity'))
import regge_symbol as r
I=s.eye(3)
def slots(M,dual=False):
    return s.Matrix([M[i,i] for i in range(3)]+[(2 if dual else 1)*M[i,j] for i,j in it.combinations(range(3),2)]+[0])
def symbol(A,W):
    return s.Matrix([[sum(c*s.prod(w**n for w,n in zip(W,t)) for t,c in x.items()) for x in row] for row in A])
def z(a):return s.Matrix([x-1/x for x in a])
def test(p,q,H):
    a,b=z(p),z(q)
    assert s.simplify(a.dot(a))==s.simplify(b.dot(b))==0
    W=[s.simplify(x*y) for x,y in zip(p,q)]
    k=z(W).applyfunc(s.simplify)
    w=z([x/y for x,y in zip(p,q)]).applyfunc(s.simplify)
    L=s.simplify(k.dot(k))
    assert L!=0
    Q=(2*w*w.T+I*L-k*k.T).applyfunc(s.simplify)
    assert s.simplify(Q*k)==s.zeros(3,1)
    assert s.simplify(Q.trace()-2*sum(x*x*y*y for x,y in zip(a,b)))==0
    h=(4*(Q-I*Q.trace())/L).applyfunc(s.simplify)
    residual=(symbol(H,W)*slots(h)-slots(Q,True)).applyfunc(s.simplify)
    assert residual==s.zeros(7,1)
    return dict(trace=str(Q.trace().simplify()),z=[str(x) for x in k],Q=[str(x) for x in Q],residual=0)
if __name__=='__main__':
    _,_,_,A=r.transforms()
    H=r.simp(r.mul(r.mul(r.star(A),r.assemble(I)),A))
    out=[]
    for t in [s.Rational(3,5),s.Rational(5,13),s.Rational(7,25)]:
        y=s.sqrt(1-t*t)+s.I*t
        x=s.sqrt(1+t*t)+t
        for i in range(3):
            p=[x,y,1];q=[1,y,1/x]
            out.append(test(p[i:]+p[:i],q[i:]+q[:i],H))
            q=[1/x,y,1]
            out.append(test(p[i:]+p[:i],q[i:]+q[:i],H))
    print(len(out),out[0])
    (here/'tensor.json').write_text(json.dumps(out,indent=1)+'\n')
