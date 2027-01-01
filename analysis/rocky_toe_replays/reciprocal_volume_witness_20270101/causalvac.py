"""Lorentz invariant spectral noise, positive-count obstruction, conserved stress tests."""
import json, math
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_genlaguerre, gamma, k0

def q_pdf(q):
    # q=U-V, U~Gamma(3/2,1), V~Gamma(1/2,1) independently.
    # Substitute square-root of the shorter variable; no endpoint singularity.
    if q>=0:
        return 4/math.pi*math.exp(-q)*quad(lambda y:math.sqrt(y*y+q)*math.exp(-2*y*y),0,10,epsabs=1e-12)[0]
    return 4/math.pi*math.exp(q)*quad(lambda y:y*y/math.sqrt(y*y-q)*math.exp(-2*y*y),0,10,epsabs=1e-12)[0]

def spectral_deficit(R):
    return R*R*quad(lambda z:math.exp(-z*z)*q_pdf(R*R*z),-8,8,points=[0],epsabs=1e-11,epsrel=1e-10)[0]

def spectral_variance_tests():
    # f_R normalized Gaussian in four coordinates, Fourier |fhat|²=exp(-R²|k|²).
    # S(k)=1-exp[-(k²)^2]; spectral convention (2pi)^-4.
    U,wU=roots_genlaguerre(96,.5); V,wV=roots_genlaguerre(96,-.5)
    wt=wU[:,None]*wV[None,:]/(gamma(1.5)*gamma(.5))
    q=U[:,None]-V[None,:]
    assert abs(np.sum(wt)-1)<1e-13
    moments=[float(np.sum(wt*q**p)) for p in range(5)]
    assert np.max(abs(np.array(moments[:3])-[1,1,3]))<1e-12
    assert abs(q_pdf(0)-1/math.pi)<1e-12
    rows=[]
    for R in [.005,.01,.02,.05,.1,.2,.5,1.,2.,4.,8.,16.,32.,64.]:
        # small R deficit via exact one-dimensional density scaling;
        # large R variance via independent gamma quadrature.
        if R<=1:
            defratio=spectral_deficit(R); varratio=1-defratio
        else:
            varratio=float(np.sum(wt*(-np.expm1(-q*q/R**4))))
            defratio=1-varratio
        poisson=1/(16*math.pi**2*R**4)
        var=poisson*varratio
        deficit=poisson*defratio
        if R<=.02: assert abs(defratio/R**2-1/math.sqrt(math.pi))<.002
        if R>=32: assert abs(varratio*R**4-3)<.0001
        rows.append(dict(R=R,Poisson_variance=poisson,field_variance=var,
            deficit=deficit,deficit_ratio_over_R2=defratio/R**2,
            scaled_variance=varratio*R**4,
            violates_positive_record_bound=bool(deficit>1.0)))
    return dict(rows=rows,q_moments=moments,small_R_deficit_coefficient=1/(16*math.pi**2*math.sqrt(math.pi)),
                large_R_variance_coefficient=3/(16*math.pi**2),
                count_positivity_max_deficit=1)

def compensated_pair_tests():
    # D(q)=(1-2q²)e^-q²; S=1-D; Fourier transform in invariant q
    # Dhat(t)=sqrt(pi)/2 t² exp(-t²/4).
    # Fresnel inverse Dcheck(x)=1/(32pi^(5/2)) ∫_0∞ e^-t²/4 sin(x²/(4t))dt.
    pref=1/(32*math.pi**2.5)
    bound=1/(32*math.pi**2)
    def dcheck(xsq):
        if xsq==0:return 0.
        a=xsq/4
        z=quad(lambda u:math.exp(-1/(4*u*u))/(u*u) if u else 0.,
               0,np.inf,weight="sin",wvar=abs(a),epsabs=1e-10,limlst=150)[0]
        return pref*math.copysign(1,a)*z
    grid=np.linspace(-8,8,32001)
    D=(1-2*grid*grid)*np.exp(-grid*grid)
    S=1-D
    assert S.min()>=-1e-14 and S.max()>1
    xsq=[-16,-4,-1,-.25,0,.25,1,4,16]
    vals=[dcheck(x) for x in xsq]
    assert max(abs(x) for x in vals)<bound
    assert np.max(abs(np.array(vals)+np.array(vals[::-1])))<1e-12
    # independent Fresnel integral with Euclidean damping regulator, removed
    # after the transform.  t² prefactor controls the singularity uniformly.
    def damp(eps,x0,r):
        def fun(t):
            z=t*t*math.exp(-t*t/4)*(eps+1j*t)**(-.5)*(eps-1j*t)**(-1.5)
            z*=np.exp(-x0*x0/(4*(eps+1j*t))-r*r/(4*(eps-1j*t)))
            return float(z.real)
        return pref*quad(fun,0,20,epsabs=1e-10,epsrel=1e-8,limit=400)[0]
    transform=[]
    for x0,r in ((0.,1.),(1.,0.),(.75,1.25),(1.25,.75),(0.,0.)):
        exact=dcheck(r*r-x0*x0)
        seq=[damp(e,x0,r) for e in [.02,.005,.001]]
        assert abs(seq[-1]-exact)<5e-5,(x0,r,seq,exact)
        transform.append(dict(x0=x0,r=r,xsq=r*r-x0*x0,exact=exact,regulated=seq))
    # Pair bounds at density one. The Gaussian variance deficit remains finite
    # after compensation. Use integration by parts of the even q-density h(q)=|q|K1(|q|)/pi.
    # Dratio=R^6/pi ∫ z² e^-z² K0(R²|z|) dz.
    crows=[]
    U,wU=roots_genlaguerre(96,.5);V,wV=roots_genlaguerre(96,-.5)
    wt=wU[:,None]*wV[None,:]/(gamma(1.5)*gamma(.5))
    q=U[:,None]-V[None,:]
    for R in [.005,.01,.05,.1,.2,.5,1.,2.,4.,8.,16.,32.]:
        if R<=1:
            deficit_ratio=2*R**6/math.pi*quad(lambda z:z*z*math.exp(-z*z)*k0(R**2*z) if z else 0.,0,10,epsabs=1e-10)[0]
            varratio=1-deficit_ratio
        else:
            u=q*q/R**4
            varratio=float(np.sum(wt*(-np.expm1(-u)+2*u*np.exp(-u))))
            deficit_ratio=1-varratio
        pp=1/(16*math.pi**2*R**4)
        assert pp*deficit_ratio<=1/(32*math.e*math.pi**2)+1e-12
        if R>=32:assert abs(varratio*R**4-9)<.001
        crows.append(dict(R=R,deficit=pp*deficit_ratio,scaled_variance=varratio*R**4))
    return dict(pair_inverse_bound=bound,minimum_intensity_for_pair_positivity=bound,
         sample_S_min=float(S.min()),sample_S_max=float(S.max()),
         exact_S_peak=1+2*math.exp(-1.5),sample_1_minus_pair_correction_min=1-max(vals),
         inverse_grid=[dict(xsq=x,deficit=v) for x,v in zip(xsq,vals)],
         regulator_tests=transform,gaussian_deficit_upper=1/(32*math.e*math.pi**2),gaussian_rows=crows,
         large_R_variance_coefficient=9/(16*math.pi**2))

def stress_tests():
    metric=np.diag([-1.,1.,1.,1.])
    B0=np.zeros((4,4));B0[1:,1:]=np.eye(3)
    basis=[]
    for v in ([1,-1,0],[1,1,-2]):
        M=np.zeros((4,4));M[1:,1:]=np.diag(v)/np.linalg.norm(v);basis.append(M)
    for i in range(1,4):
        for j in range(i+1,4):
            M=np.zeros((4,4));M[i,j]=M[j,i]=1/math.sqrt(2);basis.append(M)
    assert np.max(abs(np.einsum('aij,bij->ab',basis,basis)-np.eye(5)))<1e-14
    rng=np.random.default_rng(7171)
    worst_ward=worst_cov=worst_boost=0.; slopes=[]
    for i in range(120):
        direction=rng.normal(size=3);direction/=np.linalg.norm(direction)
        y=float(rng.uniform(.03,2))
        B=np.eye(4);B[0,0]=math.cosh(y)
        B[0,1:]=B[1:,0]=math.sinh(y)*direction
        B[1:,1:]+=(math.cosh(y)-1)*np.outer(direction,direction)
        assert np.max(abs(B.T@metric@B-metric))<1e-12
        mass=float(rng.uniform(.2,2))
        k=B@np.array([mass,0,0,0])
        bs=[B@M@B.T for M in [B0]+basis]
        a,b=rng.uniform(.1,3,size=2)
        weights=np.array([a]+[b]*5)
        rho=np.array([T[0,0] for T in bs])
        p=np.array([np.trace(T[1:,1:])/3 for T in bs])
        tr=np.array([np.sum(metric*T) for T in bs])
        var=float(weights@rho**2);cov=float(weights@(rho*p))
        v2=math.sinh(y)**2
        pred_var=(a+2*b/3)*v2**2
        pred_cov=pred_var/3+a*v2
        worst_ward=max(worst_ward,max(np.max(abs((metric@k)@M)) for M in bs))
        worst_cov=max(worst_cov,abs(var-pred_var),abs(cov-pred_cov))
        worst_boost=max(worst_boost,float(np.max(abs(tr-(3*np.array([1,0,0,0,0,0]))))))
        assert cov>=var/3-1e-11
        slopes.append(cov/var)
    assert worst_ward<1e-11 and worst_cov<1e-10 and worst_boost<1e-11
    # Exact rational boost with sinh=3/4, scalar variance2, spin2 weight3
    v2=F(9,16);a=F(2);b=F(3)
    var=(a+2*b/3)*v2*v2
    cov=var/3+a*v2
    slope=cov/var
    # null-shell improvement tensor T=-k k has pressure=rho/3 and k.T=0.
    null_checks=0
    for _ in range(60):
        n=rng.normal(size=3);n/=np.linalg.norm(n);k=np.r_[1.,n]*rng.uniform(.1,4)
        T=-np.outer(k,k)
        assert np.max(abs((metric@k)@T))<1e-12
        assert abs(np.trace(T[1:,1:])/3-T[0,0]/3)<1e-12
        null_checks+=1
    return dict(timelike_checks=120,null_checks=null_checks,max_Ward_residual=worst_ward,max_covariance_residual=worst_cov,
        max_trace_residual=worst_boost,minimum_sample_pressure_slope=min(slopes),
        exact_boost_example=dict(var=str(var),cov=str(cov),pressure_slope=str(slope)))

def main():
    return dict(status='PASS',spectral=spectral_variance_tests(),compensated=compensated_pair_tests(),stress=stress_tests())
if __name__=='__main__':print(json.dumps(main(),indent=2))
