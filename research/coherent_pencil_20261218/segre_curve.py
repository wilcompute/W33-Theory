"""A signed real example and a complex unitary control on eight chiral slots."""
import itertools,json,numpy as np
from vacuum_landscape import geometry
import sympy as sp

def frame():
    _,_,_,C,chi=geometry()
    ix=np.where(chi.diagonal()==1)[0]
    a,b=[(C[0]@C[j])[np.ix_(ix,ix)] for j in [1,2]]
    F=np.eye(8)-1j*a
    W=F[:,[i for i in range(8) if abs(a[i]).argmax()<i]]
    V=np.column_stack([W,b@W])
    assert V.shape==(8,8) and np.allclose(V.conj().T@V,2*np.eye(8))
    return V

def run():
    x,y=sp.symbols('x y')
    V=frame()
    def poly(p,s=1):
        A=V.conj().T@(s@V if np.shape(s)==(8,8) else V[list(p)]*s)
        M=sp.Matrix(A.real.astype(int))+sp.I*sp.Matrix(A.imag.astype(int))
        B=M[4:,:4]+y*M[4:,4:]-x*(M[:4,:4]+y*M[:4,4:])
        return sp.expand(B.det(method='berkowitz'))
    def disc(f):
        # A nonzero quartic discriminant of degree 24 without multiple roots
        # excludes singularities and simultaneous ramification in the same fiber.
        g=sp.Poly(f,y)
        if g.degree()!=4:return None
        d=sp.Poly(sp.discriminant(g.as_expr(),y),x,extension=sp.I)
        if d.degree()!=24 or d.gcd(d.diff()).degree()!=0:return None
        return d
    assert sp.expand(poly(range(8))-16*(y-x)**4)==0
    p=[1,0,5,6,2,7,3,4]
    s=np.array([1,-1,-1,-1,1,1,-1,-1])[:,None]
    f=poly(p,s)
    g=(x*x-sp.I)*y*y-2*(1+sp.I)*x*y+sp.I-x*x
    assert sp.expand(f+4*sp.I*g*g)==0
    assert sp.expand(sp.discriminant(g,y)-4*(x**4-1))==0
    # Complex phase control, still unitary.
    rng=np.random.default_rng(47)
    for _ in range(20):
        u=rng.choice([1,-1,1j,-1j],size=(8,1))
        v=rng.integers(-2,3,size=(8,1))+1j*rng.integers(-2,3,size=(8,1))
        T=np.eye(8)*np.vdot(v,v)-2*v@v.conj().T
        F=poly(p,(T[:,p]*u))
        d=disc(F)
        if d is not None:break
    else:raise AssertionError('no simple projection')
    return dict(permutation=p,sign=s.ravel().tolist(),reduced=str(g),j=1728,phase_control=list(map(str,u.ravel())),reflection=list(map(str,v.ravel())),control_degree=int(d.degree()),control_genus=9)
if __name__=='__main__':print(json.dumps(run(),indent=2))