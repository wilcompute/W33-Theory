"""Exact momentum constraint on R^3 for the Hopf initial slice and a shear diagnostic."""
import sympy as s,json
def run():
    r=s.symbols('r',positive=True)
    u=1+r*r;f=u**-3;g=u**-4
    F=-(u*s.atan(r)+r)/(8*r*u)
    H=-(3*u*u*s.atan(r)+3*r**3+5*r)/(48*r*u*u)
    k=(-3*r**3*(r*s.atan(r)+1)-2*r*r*s.atan(r)-r+s.atan(r))/(96*u)
    red=lambda z:s.cancel(z)
    for a,b in [(F,f),(H,g)]:
        assert red(a.diff(r,2)+2*a.diff(r)/r-b)==0
    assert red(k.diff(r)-r*r*H)==0
    # W/(8 pi G)=a e_z+b z x+c(e_z cross x). k=r² K'.
    p=-s.Rational(2,3)*F.diff(r)/r+2*k/r**3
    a=red(2*f/3-8*H+p);b=red(p.diff(r)/r);c=red(4*H.diff(r)/r)
    div=red(a.diff(r)/r+r*b.diff(r)+4*b)
    assert red(div+6*H.diff(r)/r)==0
    def lap(q,n):return q.diff(r,2)+n*q.diff(r)/r
    assert red(lap(a,2)+2*b+div/3-16*(r*r-1)/u**5)==0
    assert red(lap(b,6)+div.diff(r)/(3*r)+32/u**5)==0
    assert red(lap(c,4)+32/u**5)==0
    # point (1,0,0): E along x, B along z, E x B points to -y
    shear=s.simplify((a.diff(r)+b).subs(r,1))
    assert shear!=0
    return dict(coefs=list(map(str,[a,b,c])),momentum_components=[0,0,0],
        center=list(map(str,[s.limit(q,r,0) for q in (a,b,c)])),A_xz_over_8piG=str(shear),
        A_xz_at_G001=float(.008*s.pi*shear))
if __name__=='__main__':print(json.dumps(run(),indent=2))