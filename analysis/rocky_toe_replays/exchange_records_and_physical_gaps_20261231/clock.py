"""Regular-constraint volume clock, compact clock obstruction, covariant matter-rate test."""
import json, math
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp

def whole_constraint():
    # GR Hamiltonian density in a flat homogeneous scalar torus, 8 pi G=1.
    a,pa,p,P,C,V=s.symbols('a pa p P C V',real=True)
    h0=-pa**2/(12*a)+p**2/(2*a**3)
    c=s.exp(P)-2
    examples=[C-c,(C-c)*(1+C*C+P*P),s.sinh(C-c),s.exp(C-c)-1,(C-c)*(1+(C-c)**2)]
    for F in examples:
        assert s.simplify(F.subs(C,c))==0
        FC=s.diff(F,C).subs(C,c);FP=s.diff(F,P).subs(C,c)
        assert s.simplify(FP/FC+s.diff(c,P))==0
        assert s.simplify(s.diff(F,V))==0
    # Explicit entropy f(x)=x(1-x), two roots when fugacity P in (0,1/4).
    # F=-f(-C)+P, roots C=-[1±sqrt(1-4P)]/2.
    F=C+C*C+P
    roots=s.solve(F,C)
    for c0 in roots:assert s.simplify((s.diff(F,P)/s.diff(F,C)).subs(C,c0)+s.diff(c0,P))==0
    # Compact P simple periodic branch clock: rate has both signs and zero mean.
    points=np.arange(64)*2*np.pi/64;rate=-np.cos(points)
    assert abs(rate.sum())<1e-12
    return dict(regular_family_symbolic_checks=len(examples),entropy_branches=[str(x) for x in roots],entropy_rate=[str(s.simplify((s.diff(F,P)/s.diff(F,C)).subs(C,x))) for x in roots],compact_phase_min=float(rate.min()),compact_phase_max=float(rate.max()),compact_phase_sum=float(rate.sum()))

def covariance_rate():
    # X=g^mu nu partial_mu phi partial_nu phi, I=F_mu nu F^mu nu.
    B,Bp,Z,Zp,W,Wp,U,Up,V,Vp,X,I,R=s.symbols('B Bp Z Zp W Wp U Up V Vp X I R',real=True)
    rate=Vp+Up+Zp*X/2+Wp*I/4-Bp*R/2
    R_on=(4*(V+U)+Z*X)/B
    r=s.expand(rate.subs(R,R_on))
    target=Vp+Up-2*Bp*(V+U)/B+(Zp-Bp*Z/B)*X/2+Wp*I/4
    assert s.simplify(r-target)==0
    # Universally nonnegative affine response across entire signed X,I axes
    # has vanishing slopes. Construct rational DEC witnesses of either sign.
    assert s.solve([s.diff(r,X),s.diff(r,I)],(Zp,Wp))=={Zp:Bp*Z/B,Wp:0}
    from fractions import Fraction as Q
    rows=[]
    for bp in (-1,0,1):
        for zp in (-1,0,1):
            for wp in (-1,0,1):
                coeffx=Q(zp-bp,2);coeffi=Q(wp,4);base=1-2*bp*Q(1,10)
                def evalrate(x,i):return base+coeffx*x+coeffi*i
                vals=[(x,i,evalrate(x,i)) for x,i in [(0,0),(-100,0),(100,0),(0,-100),(0,100)]]
                v=min(vals,key=lambda q:q[2]);good=coeffx==0 and coeffi==0
                assert (v[2]>=0)==good
                rows.append(dict(Bprime=bp,Zprime=zp,Wprime=wp,globally_positive=good,worst_rate=str(v[2]),X=v[0],I=v[1]))
    # DEC stress for scalar gradients, pure electric and pure magnetic fields:
    # principal pressure magnitudes <= energy density (Z=W=1).
    # timelike T=diag(rho,rho,rho,rho); spacelike T=diag(rho,rho,-rho,-rho)
    # Maxwell pure E or B along x: diag(rho,-rho,rho,rho).
    for rho in (Q(1,2),Q(5),Q(50)):
        for pressures in [(rho,rho,rho),(rho,-rho,-rho),(-rho,rho,rho)]:assert all(abs(q)<=rho for q in pressures)
    return dict(clock_rate=str(s.factor(r)),coefficient_solution={'Zprime':'Bprime*Z/B','Wprime':'0'},candidate_couplings=len(rows),universally_positive=sum(z['globally_positive'] for z in rows),witnesses=rows)

def fR_repair():
    # Covariant R^2 rate with a healthy scalaron (positive alpha). Standard
    # f(R)=R+2 alpha R^2-2 V convention. P constant; alpha(P)=exp(-P)/10,
    # V(P)=P (restrict P>=0 for this constant-curvature vacuum example).
    R,P=s.symbols('R P',real=True)
    alpha=s.exp(-P)/10;vacuum=P
    f=R+2*alpha*R**2-2*vacuum
    trace=s.simplify(s.diff(f,R)*R-2*f)
    assert trace==-R+4*P
    mass=s.simplify((s.diff(f,R)-R*s.diff(f,R,2))/(3*s.diff(f,R,2)))
    assert s.simplify(mass-1/(12*alpha))==0
    rho=s.simplify(s.diff(vacuum,P)-s.diff(alpha,P)*R**2)
    assert s.simplify(rho-(1+alpha*R**2))==0
    # On a constant-P0 Einstein branch, alpha=0 but its P derivative can
    # encode arbitrary supplied nonnegative scalar response without changing
    # metric field equation on that one branch. Concrete I=R^2.
    beta=-P
    f0=R+2*beta*R**2-2*vacuum
    assert s.simplify(f0.subs(P,0)-R)==0
    assert s.simplify((s.diff(vacuum,P)-s.diff(beta,P)*R**2)-(1+R**2))==0
    rows=[]
    for pp in (0,.1,.5,1.,2.):
        rr=4*pp
        rows.append(dict(P=pp,vacuum_R=rr,rate=float(rho.subs({P:pp,R:rr})),scalaron_mass_squared=float(mass.subs(P,pp)),effective_planck_factor=float(s.diff(f,R).subs({P:pp,R:rr}))))
    return dict(trace_equation=str(trace),positive_rate=str(rho),scalaron_mass_squared=str(mass),examples=rows,Einstein_slice_ambiguity='P=0, arbitrary invariant I replaced by R^2 in explicit test')


def grand_canonical():
    P,lam=s.symbols('P lam',real=True)
    M=s.Rational(3,4)*s.exp(-6*P)+s.Rational(1,4)*s.exp(-8*P)
    W=lam*(1-M)
    rho=s.diff(W,P);variance=-s.diff(W,P,2)
    assert s.simplify(rho-lam*(s.Rational(9,2)*s.exp(-6*P)+2*s.exp(-8*P)))==0
    assert s.simplify(variance-lam*(27*s.exp(-6*P)+16*s.exp(-8*P)))==0
    lower=s.simplify(rho-6*(lam-W));upper=s.simplify(8*(lam-W)-rho)
    assert lower==lam*s.exp(-8*P)/2 and upper==3*lam*s.exp(-6*P)/2
    # Partition is exactly multiplicative in independent subvolumes.
    # Under exponential tilt, six/four types aggregate to independent
    # Poisson counts with means L_s=V lambda .75 exp(-6P),
    # L_l=V lambda .25 exp(-8P). Direct finite sum verifies tilted
    # partition and mean/variance, including the normalization of the
    # un-tilted reference law.
    from scipy.stats import poisson
    v=2.;L=1.
    k=np.arange(64);p0=poisson.pmf(k,v*L*.75)[:,None]*poisson.pmf(k,v*L*.25)[None,:]
    C=6*k[:,None]+8*k[None,:]
    rows=[]
    for pp in (-.15,0,.1,.25,.5,1.):
        weights=p0*np.exp(-pp*C)
        total=weights.sum();probs=weights/total
        expect=float((probs*C).sum());var=float((probs*(C-expect)**2).sum())
        ws=float(W.subs({P:pp,lam:L}));rs=float(rho.subs({P:pp,lam:L}));vs=float(variance.subs({P:pp,lam:L}))
        err=max(abs(-math.log(total)-v*ws),abs(expect-v*rs),abs(var-v*vs))
        assert err<1e-10
        rows.append(dict(P=pp,potential=ws,mean_tick_density=rs,variance_tick_density=vs,event_density=L-ws,finite_sum_residual=err))
    return dict(potential=str(W),rate=str(rho),variance=str(variance),lower_bound_slack=str(lower),upper_bound_slack=str(upper),numeric_partition_checks=rows)

if __name__=='__main__':print(json.dumps(dict(whole_constraint=whole_constraint(),covariance_rate=covariance_rate(),curvature_repair=fR_repair(),grand_canonical=grand_canonical()),indent=2,sort_keys=True))
