"""Independent symbolic checks of the conditional continuum theory, signature -+++."""
import sympy as s,json
from itertools import product
t,r,h,f,m,H,x,y,v,A,k=s.symbols('t r theta phi m H x y v A k',positive=True)
def check(g,coords,target):
    inv=s.simplify(g.inv())
    R=range(4)
    Gamma=[[[s.simplify(sum(inv[a,b]*(g[b,c].diff(coords[d])+g[b,d].diff(coords[c])
                   -g[c,d].diff(coords[b])) for b in R)/2) for d in R] for c in R] for a in R]
    def riemann(a,b,c,d):
        return (Gamma[a][d][b].diff(coords[c])-Gamma[a][c][b].diff(coords[d])
                +sum(Gamma[a][c][e]*Gamma[e][d][b]-Gamma[a][d][e]*Gamma[e][c][b] for e in R))
    Ric=s.Matrix(4,4,lambda i,j:s.trigsimp(s.simplify(sum(riemann(a,i,a,j) for a in R))))
    scalar=s.simplify(s.trace(inv*Ric))
    G=Ric-scalar*g/2
    for a,b in product(R,repeat=2):
        assert s.trigsimp(s.simplify(s.expand_trig(G[a,b]-target[a,b])))==0
    return riemann,scalar

def main():
    # Infalling Painleve-Gullstrand time, lapse 1 and flat spatial slices.
    g=s.diag(2*m/r-1,1,r*r,r*r*s.sin(h)**2)
    g[0,1]=g[1,0]=s.sqrt(2*m/r)
    R,_=check(g,(t,r,h,f),s.zeros(4))
    assert s.simplify(R(2,3,2,3)-2*m*s.sin(h)**2/r)==0
    # A compact object's redshift disappears if a universal count is used without shift.
    red=s.simplify(s.sqrt(-g[0,0]).subs(r,6*m))
    # Exact polarized Brinkmann wave. Arbitrary retarded-time profile.
    b=A*s.cos(k*t)
    w=s.diag(b*(x*x-y*y),0,1,1)
    w[0,1]=w[1,0]=-1
    R,_=check(w,(t,v,x,y),s.zeros(4))
    assert s.simplify(R(2,0,2,0)+b)==0 and s.simplify(R(3,0,3,0)-b)==0
    # Flat FLRW with massless scalar in units 8 pi G=1.
    a=t**s.Rational(1,3)
    phi=s.sqrt(s.Rational(2,3))*s.log(t)
    rho=phi.diff(t)**2/2
    assert s.simplify((a**3*phi.diff(t)).diff(t))==0
    _,scalar=check(s.diag(-1,a*a,a*a,a*a),(t,x,y,v),rho*s.diag(1,a*a,a*a,a*a))
    # Maxwell normalization 8 pi G=1, F_tr=sqrt(2) H/r^2.
    L=1-2*m/r+H**2/r**2
    g=s.diag(-L,1/L,r*r,r*r*s.sin(h)**2)
    F=s.zeros(4)
    F[0,1]=s.sqrt(2)*H/r**2
    F[1,0]=-F[0,1]
    T=F*g.inv()*F.T
    T=T-g*s.trace(g.inv()*T)/4
    assert s.simplify((r*r*(g.inv()*F*g.inv())[1,0]).diff(r))==0
    check(g,(t,r,h,f),T)
    print(json.dumps(dict(metric_components_checked=64,pg_redshift_factor=str(red),
        pp_tidal=str(b),flrw_R=str(scalar),maxwell_mixed_energy=str(s.simplify((g.inv()*T)[0,0])))))
if __name__=='__main__':main()
