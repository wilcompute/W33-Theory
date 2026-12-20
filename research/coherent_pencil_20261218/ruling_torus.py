"""Exact birational bridge from the actual orbit representative to the square Landau cubic."""
from segre_curve import frame
import sympy as s,numpy as np,json
def run():
    V=frame()
    p=np.array(json.load(open('ruling_orbits.json'))['smooth'][1]['rep'])
    A=V.conj().T@(V[abs(p)-1]*np.sign(p)[:,None])
    x,y,z,u,v=s.symbols('x y z u v')
    M=s.Matrix(A.real.astype(int))+s.I*s.Matrix(A.imag.astype(int))
    B=M[4:,:4]+y*M[4:,4:]-x*(M[:4,:4]+y*M[:4,4:])
    g=x*x*y-x*x+y*y+y
    assert s.expand(B.det(method='berkowitz')+8*g*g)==0
    D=s.discriminant(g,y)
    assert s.expand((2*y+1+x*x)**2-D-4*g)==0
    U=(v+1)/x**2
    X=(U+1)/2;Y=x*(U**2-1)/4
    check=s.cancel(Y**2-X**3+X).as_numer_denom()[0]
    assert s.rem(check,v*v-D,v)==0
    # For Hesse variables h,l,m take h+l+a*m=1, z=m, d=h-l
    a=1+s.sqrt(3)
    h=(1-a*z+u)/2;l=(1-a*z-u)/2
    P=s.expand(3*u*u-4*(h**3+l**3+z**3-3*a*h*l*z))
    z0=3*a*a/(4*(a**3-1))
    poly=s.Poly(s.expand(P.subs(z,z0+v)),v)
    A,B=[s.simplify(poly.nth(j)) for j in (3,1)]
    assert s.simplify(poly.as_expr()-A*v**3-B*v)==0
    assert A>0 and B<0
    # v=cX, u=sqrt(A c^3 / 3)Y. Multiplication by three has four pairs of nonzero roots.
    psi=3*x**4-6*x**2-1
    assert s.rem((3*x*x-1)**2-12*x*(x**3-x),psi,x)==0
    k=json.load(open('flux_frame.json'))['hesse'][1]['k'][0]
    assert abs(k-float(3*a))<1e-11
    return dict(curve=str(g),quartic=str(D),weierstrass='Y^2=X^3-X',hesse_k=str(s.expand(3*a)),
                A=str(A),B=str(B),z0=str(s.simplify(z0)),torsion=str(psi),grid_error=abs(k-float(3*a)))
if __name__=='__main__':print(json.dumps(run(),indent=2))