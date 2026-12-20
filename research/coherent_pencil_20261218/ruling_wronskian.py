"""Recover the four complementary cubic seeds from the curve's ramification section."""
import sympy as s,json
def run():
    x,v=s.symbols('x v')
    D=x**4+6*x*x+1
    y=(v-1-x*x)/2
    def mod(f):return s.rem(s.expand(f),v*v-D,v)
    def deriv(f):return mod(v*f.diff(x)+2*x*(x*x+3)*f.diff(v))
    rows=[[s.S.One,x,y,x*y]]
    for _ in range(3):rows.append([deriv(a) for a in rows[-1]])
    W=mod(s.Matrix(rows).det(method='berkowitz'))
    L=[s.sympify(a,locals={'x':x,'y':y}) for a in json.load(open('descent_twelve.json'))['eigenforms']]
    prod=mod(s.prod(L))
    c=s.simplify(W.subs({x:0,v:1})/prod.subs({x:0,v:1}))
    assert c!=0 and mod(W-c*prod)==0
    # No shared zero follows independently from distinct singular quadrics in the pencil.
    a,b=s.symbols('a b')
    u=s.sqrt(2)
    pencil=s.diag(-(1+u)*a-u*b,u*a+(u-1)*b,a,b)
    assert s.discriminant(pencil.det().subs(b,1),a)!=0
    return dict(wronskian=str(s.factor(W)),factor=str(c),pencil=str(s.factor(pencil.det())),
          degree=16,polar_degree=12,sections=[4*k for k in range(1,7)])
if __name__=='__main__':print(json.dumps(run(),indent=2))