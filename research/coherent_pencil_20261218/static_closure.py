"""Vacuum equations in isotropic coordinates on the static spatial slice."""
import sympy as s,json
def main():
    r,a,b=s.symbols('r a b',positive=True)
    psi=1+a/r
    w=1+b/r
    N=w/psi
    # At positive x-axis, radial derivative and tangential second derivative f'/r.
    # Ric_ij of psi^4 delta for harmonic psi, with flat-space derivatives.
    residual=[]
    for j in [0,1]:
        dp=psi.diff(r)
        dn=N.diff(r)
        pp=psi.diff(r,2) if j==0 else dp/r
        nn=N.diff(r,2) if j==0 else dn/r
        ric=-2*pp/psi+6*int(j==0)*dp**2/psi**2-2*dp**2/psi**2
        hess=nn+(2-4*int(j==0))*dp*dn/psi
        residual.append(s.factor(N*ric-hess))
    assert all(s.simplify(g.subs(b,-a))==0 for g in residual)
    assert s.simplify(residual[0]+2*residual[1])==0
    # Two equal punctures of strength a at +/-r on x-axis, measured at midpoint.
    # Here grad psi=0 and Hess psi=diag(4,-2,-2)*a/r^3.
    pm=1+2*a/r
    wm=2-pm
    T=[s.factor((wm/pm*(-2/pm)+2/pm**2)*k*a/r**3) for k in [4,-2,-2]]
    assert T[0]!=0 and s.simplify(sum(T))==0
    # A square clock with the same spatial factor fails harmonicity of N psi.
    W=psi*(1-a/r)**2
    err=s.factor(W.diff(r,2)+2*W.diff(r)/r)
    assert err!=0
    print(json.dumps(dict(static_residual=list(map(str,residual)),two_centers=list(map(str,T)),
        square_lapse_trace_failure=str(err))))
if __name__=='__main__':main()
