"""Quotient the ruling intersection by its three free involutions, exactly over Q(i,sqrt(2))."""
import sympy as s,json,itertools
def run():
    X=s.Matrix([[0,1],[1,0]]);J=s.Matrix([[0,1],[-1,0]]);H=s.Matrix([[1,1],[1,-1]])
    r=s.sqrt(2)
    A=s.I*s.kronecker_product(X,J)
    B=s.I*s.kronecker_product(J,H)/r
    assert A*A==B*B==s.eye(4) and A*B==B*A
    x,y=s.symbols('x y')
    g=x*x*y-x*x+y*y+y
    L=[]
    for b,a in itertools.product([1,-1],repeat=2):
        m=((s.eye(4)+b*B)*(s.eye(4)+a*A))[0,:]
        assert (m*A-a*m).applyfunc(s.expand)==s.zeros(1,4)
        assert (m*B-b*m).applyfunc(s.expand)==s.zeros(1,4)
        L.append(s.expand(s.radsimp((m*s.Matrix([1,y,x,x*y]))[0]/m[0,0])))
    l,h,j,k=L
    def divisible(f):
        return s.rem(s.expand(f),g,y)==0
    assert divisible(j*j-(1+r)*l*l+r*h*h)
    assert divisible(k*k-r*l*l-(1-r)*h*h)
    # For each character i use L_i L_0^2, L_i L_1^2 and the complementary triple.
    basis=[]
    for i in range(4):
        basis.extend([L[i]*l*l,L[i]*h*h,s.prod(L[:i]+L[i+1:])])
    def vec(f):
        p=s.Poly(s.expand(f),x,y)
        return [p.nth(i,j) for i,j in itertools.product(range(4),repeat=2)]
    # Exact nonzero determinant certificate by specialization modulo 97.
    mat=s.Matrix([vec(f) for f in basis+[g,g*x,g*y,g*x*y]])
    assert 22**2%97==96 and 14**2%97==2
    det=int(mat.subs({s.I:22,r:14}).det())%97
    assert det
    # W^2 U = V [(1+r)U-rV][rU+(1-r)V]
    z=s.symbols('z')
    d=1+r/2
    poly=z*((1+r)-r*z)*(r+(1-r)*z)
    assert s.expand(poly-(2-r)*z*(z-d)*(z-2*d))==0
    return dict(eigenforms=list(map(str,L)),det_mod97=det,character_dims=[3]*4,
        quotient_roots=list(map(str,[0,d,2*d])),j=1728,degree_downstairs=3)
if __name__=='__main__':print(json.dumps(run(),indent=2))