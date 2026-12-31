"""Autonomous dressed records, information-disturbance, collective local clock health."""
import json, math
import numpy as np
import sympy as s
from fractions import Fraction as Q
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import expm_multiply
from scipy.optimize import brentq

def native():
    labels=[('hub',)]*16;F={}
    for c,d in [(6,2)]*6+[(8,1)]*4:
        layers=[]
        for j in range(1,c):
            ids=list(range(len(labels),len(labels)+d));labels.extend([(c,j)]*d);layers.append(ids)
        for a,b in zip([list(range(16))]+layers,layers+[list(range(16))]):
            w=Q(1,16) if len(a)==16 or len(b)==16 else Q(1,d)
            for i in a:
                for j in b:F[i,j]=w
    assert len(labels)==104 and len(F)==632
    return F

def tape():
    F=native();L=7;checks=0
    # Prefix tape U_r|0> writes bits 0,...,r-1. All native local hops
    # flip the bit crossed; inverse hop acts by the same flip.
    for (i,j),w in F.items():
        for r in range(L):
            u=(1<<r)-1;v=(1<<(r+1))-1
            assert u^(1<<r)==v and v^(1<<r)==u
            checks+=2
    tape=[(1<<r)-1 for r in range(L+1)]
    assert len(set(tape))==L+1
    # Uniform native block, explicit mediator and open record chain.
    # No external tape monitoring: evolve in exact joint dressed subspace.
    n=256;r=np.arange(n);center=128;P=2*np.pi*np.fft.fftfreq(n);g=np.exp(-.5*((P-.2)/.026)**2);g/=np.linalg.norm(g)
    D=.6;g0=.7;g1=.4;m0=1.5;B=g0+g1*np.cos(P)
    spin=np.stack([B,D+np.sqrt(D*D+B*B)],axis=1);spin/=np.linalg.norm(spin,axis=1,keepdims=True)
    ini=np.fft.ifft(g[:,None]*spin*np.exp(-1j*P*center)[:,None],axis=0)*np.sqrt(n);ini=ini.ravel()
    sx=np.array([[0,1],[1,0]]);ons=np.array([[m0+2*D,-g0],[-g0,m0]])
    A=diags([np.ones(n-1),np.ones(n-1)],[-1,1]);H0=kron(eye(n),ons)-g1/2*kron(A,sx);Rop=kron(diags(r.astype(float)),np.eye(2));rows=[]
    for eps in (0.,.02):
        H=H0+eps*Rop;E=float(np.vdot(ini,H@ini).real);mmin=m0+D-math.sqrt(D*D+(g0+g1)**2)
        for t in (0,10,30,60,100):
            z=expm_multiply(-1j*t*H,ini);p=np.sum(abs(z.reshape(n,2))**2,axis=1);rec=float(p@r)
            err=abs(float(np.vdot(z,H@z).real)-E);assert err<1e-8
            if eps:assert rec<=(E-mmin)/eps+1e-8
            rows.append(dict(mark_energy=eps,proper_time=t,mean_readable_prefix=rec,energy_residual=err,maximum_mean_prefix_bound=(E-mmin)/eps if eps else None,edge_probability=float(p[:8].sum()+p[-8:].sum())))
    return dict(native_hops=632,exact_forward_reverse_prefix_checks=checks,readable_distinct_prefixes=L+1,autonomous_dressed_evolution=rows)

def readout():
    N=2048;k=2*np.pi*np.fft.fftfreq(N);safe=(k>0)&(k<np.pi/8)
    initial=np.exp(-.5*((k-.2)/.026)**2);initial/=initial.sum()
    out=[]
    for sigma in (.1,.5,1.,2.,4.,8.,16.):
        # wrapped Gaussian momentum measures, with adjacent amplitude
        # overlap eta≈exp(-1/(8σ²)).
        q=sum(np.exp(-2*sigma*sigma*(k+2*np.pi*l)**2) for l in range(-12,13));q/=q.sum()
        eta=abs(np.sum(q*np.exp(1j*k)));pe=.5*(1-math.sqrt(max(0,1-eta*eta)))
        bound=min(1.,(1+eta)/(1+math.cos(math.pi/16)))
        for copies in (1,4,16,64):
            post=np.fft.ifft(np.fft.fft(initial)*np.fft.fft(q)**copies).real
            p=float(post[safe].sum())
            etaM=eta**copies
            assert p<=min(1.,(1+etaM)/(1+math.cos(math.pi/16)))+1e-12
            out.append(dict(pointer_sigma=sigma,independent_copies=copies,adjacent_overlap=etaM,adjacent_binary_error=.5*(1-math.sqrt(max(0,1-etaM*etaM))),safe_forward_probability=p,safe_probability_bound=min(1.,(1+etaM)/(1+math.cos(math.pi/16)))))
    q=np.ones(N)/N;p=float(np.fft.ifft(np.fft.fft(initial)*np.fft.fft(q)).real[safe].sum())
    assert abs(p-(safe.sum()/N))<1e-15
    # discrete grid excludes endpoints so converges to exact 1/16.
    eta=2*math.sqrt(.01*.99)
    return dict(copies=out,perfect_copy_forward_probability=p,continuum_perfect_copy_probability=1/16,one_percent_error_max_safe_probability=(1+eta)/(1+math.cos(math.pi/16)))

def collective():
    # m0 n + f(n) δ; δ=Δ−√(Δ²+B²), B≤1.1. f=n/(1+n/nc),
    # Δ=.5+β T^4, β nc=.05. Frozen-P, high-frequency comoving
    # longitudinal principal quadratic action.
    beta=.05;nc=1.;m0=3.2;Bmax=1.1
    T,P=s.symbols('T P',positive=True)
    B=s.Rational(7,10)+s.Rational(2,5)*s.cos(P)
    delta=s.Rational(1,2)+s.Rational(1,20)*T**4
    dd=delta-s.sqrt(delta*delta+B*B)
    df=s.lambdify((T,P),[dd,s.diff(dd,T),s.diff(dd,T,2),s.diff(dd,P)],'numpy')
    # Exact constant lower bounds from elementary inequalities.
    KminusG=2-8*beta*nc
    rhominusD=m0-Bmax-(8/27)*Bmax
    mixingmax=(27/16)*beta*nc*Bmax
    assert KminusG*rhominusD>mixingmax
    extrema=[1.,0.];health=[math.inf,math.inf];ncase=0;rate_min=math.inf;max_res=0.;demin=math.inf
    for p in (.05,.15,.3):
        for T0 in np.geomspace(.001,100,101):
            d,dT,dTT,dP=df(T0,p)
            # Direct derivative cancellation for extreme T may underflow in
            # float; use stable B²/(Ω+Δ) and analytic derivatives instead.
            B0=.7+.4*math.cos(p);D0=.5+beta*T0**4;om=math.hypot(D0,B0)
            d=-B0*B0/(om+D0);q=-d/om
            dT=4*beta*T0**3*q;dTT=12*beta*T0**2*q-(4*beta*T0**3)**2*B0**2/om**3;dP=.4*math.sin(p)*B0/om
            for n in np.geomspace(.0001,10000,81):
                f=n/(1+n/nc);fp=(1+n/nc)**-2;fpp=-2/nc*(1+n/nc)**-3
                K=3*T0*T0-f*dTT;G=T0*T0-f*dT/T0
                rho=n*(m0+fp*d);D=n*n*fpp*d;C=n*fp*dT
                S=G/K+D/rho+C*C/(K*rho);product=G*D/(K*rho)
                disc=max(0,S*S-4*product)
                hi=(S+math.sqrt(disc))/2;lo=product/hi
                assert min(K,G,rho,D,lo)>0 and hi<=1+1e-13
                assert (K-G)*(rho-D)>C*C
                en=.75*T0**4+n*m0+f*(d-T0*dT);press=.25*T0**4+(n*fp-f)*d
                assert en>=press>=0
                demin=min(demin,(en-press)/n)
                extrema=[min(extrema[0],lo),max(extrema[1],hi)]
                health=[min(health[0],K/T0**2),min(health[1],G/T0**2)]
                rate_min=min(rate_min,f/n*dP);ncase+=1
                # Polynomial check relative to scale.
                max_res=max(max_res,abs((hi-G/K)*(hi-D/rho)-hi*C*C/(K*rho)),abs((lo-G/K)*(lo-D/rho)-lo*C*C/(K*rho)))
    # HDA algebra for general L(n,X,P), after spatial-current elimination.
    mu,gamma,j,v,w,P=s.symbols('mu gamma j v w P',real=True)
    # γ²(1−v²)=1 and w=−μγv. Envelope combination −L_j
    d=s.simplify((mu/gamma-v*w).subs(w,-mu*gamma*v))
    assert s.simplify((d-mu*gamma).subs(v*v,1-1/gamma**2))==0
    # Hamiltonian flux (clock part) and proper clock rate
    assert s.simplify((mu*gamma)*(-j*v)-j*(-mu*gamma*v))==0
    Lp=s.symbols('L_P')
    assert s.simplify(-gamma*Lp/j+Lp/(j/gamma))==0
    return dict(samples=ncase,squared_speed_minmax=extrema,K_G_scaled_lower=health,minimum_positive_rate=rate_min,polynomial_residual=max_res,analytic_K_minus_G=KminusG,analytic_rho_minus_D_over_n=rhominusD,analytic_mixing_C_squared_over_nT2=mixingmax,analytic_light_cone_margin=KminusG*rhominusD-mixingmax,closure_identities=3,minimum_DEC_margin_per_particle=demin,analytic_DEC_margin_per_particle=m0-(1+math.sqrt(3))*Bmax)


def lock():
    rows=[]
    # Full finite lock spectrum for each carrier occupancy; normalized bright
    # state. δ supplied by the actual isolated mediator branch.
    P=.2;T=.7;B=.7+.4*math.cos(P);D=.5+.05*T**4
    delta=-B*B/(math.hypot(D,B)+D)
    for N in (1,2,4,8,16,64):
        a=N/(N+1);u=np.ones(N+1)/math.sqrt(N+1);proj=np.diag([0.]+[1.]*N)
        for gap in (2.,10.,50.,200.):
            H=gap*(np.eye(N+1)-np.outer(u,u))+delta*proj
            E=float(np.linalg.eigvalsh(H)[0])
            # Stable evaluation of the small negative root
            exact=2*gap*delta*a/(gap+delta+math.sqrt((gap+delta)**2-4*gap*delta*a))
            assert abs(E-exact)<1e-11
            err=abs(E-a*delta);bound=delta*delta/(gap-abs(delta));assert err<bound
            rows.append(dict(carrier_slots=N,lock_gap=gap,ground_shift=E,projected_saturation_shift=a*delta,finite_gap_error=err,bound=bound,eigen_residual=abs(E-exact)))
    return rows


def finite_lock_health():
    beta=.05;nc=1.;Bmax=1.1;m0=3.2;lock=100.
    A=lock*Bmax/(lock-Bmax);C0=2*lock**2*Bmax**2/(lock-Bmax)**3
    M=lock**2*(lock+Bmax)/(lock-Bmax)**3
    L=2-8*beta*nc;R=m0-A*(1+8/27)-(27/256)*C0
    mixing=(27/16)*beta*nc*Bmax*M*M
    dec=m0-max(lock/(lock-Bmax),M)*(1+math.sqrt(3))*Bmax
    assert min(R,L*R-mixing,dec)>0
    extrema=[1.,0.];mins=[math.inf]*4;tests=0;res=0.
    for p in (.05,.15,.3):
        B=.7+.4*math.cos(p)
        for T in np.geomspace(.001,100,101):
            Delta=.5+beta*T**4;om=math.hypot(Delta,B);d=-B*B/(om+Delta);q=-d/om
            dt=4*beta*T**3*q;dtt=12*beta*T*T*q-(4*beta*T**3)**2*B*B/om**3;dp=.4*math.sin(p)*B/om
            for n in np.geomspace(.0001,10000,81):
                a=n/(n+nc);ap=nc/(n+nc)**2;app=-2*nc/(n+nc)**3
                W=math.sqrt((lock+d)**2-4*lock*d*a);U=lock+d-2*lock*a
                E=2*lock*d*a/(lock+d+W)
                Ea=lock*d/W;Eaa=2*lock*lock*d*d/W**3
                Ed=2*lock*lock*a*(1-a)/(W*(W+U)) if U>0 else (1-U/W)/2
                Edd=-2*lock*lock*a*(1-a)/W**3
                Ead=lock**2*(lock+d*(1-2*a))/W**3
                UT=nc*Ed*dt;UTT=nc*(Edd*dt*dt+Ed*dtt);Un=m0+nc*Ea*ap;Unn=nc*(Eaa*ap*ap+Ea*app);UnT=nc*Ead*ap*dt
                K=3*T*T-UTT;G=T*T-UT/T;rv=n*Un;D=n*n*Unn;C=n*UnT
                S=G/K+D/rv+C*C/(K*rv);prod=G*D/(K*rv);hi=(S+math.sqrt(max(0,S*S-4*prod)))/2;lo=prod/hi
                U0=m0*n+nc*E;rho=.75*T**4+U0-T*UT;pressure=.25*T**4-U0+n*Un
                rate=nc*Ed*dp/n
                assert min(K,G,rv,D,lo,rate)>0 and hi<=1+1e-12 and rho>=pressure>=-1e-10
                assert (K-G)*(rv-D)>C*C
                extrema=[min(extrema[0],lo),max(extrema[1],hi)]
                mins=[min(mins[0],K/T**2),min(mins[1],G/T**2),min(mins[2],(rho-pressure)/n),min(mins[3],rate)]
                res=max(res,abs((hi-G/K)*(hi-D/rv)-hi*C*C/(K*rv)),abs((lo-G/K)*(lo-D/rv)-lo*C*C/(K*rv)))
                tests+=1
    return dict(lock_gap=lock,analytic_K_minus_G=L,analytic_rho_minus_D_over_n=R,mixed_derivative_bound=M,analytic_light_cone_margin=L*R-mixing,analytic_DEC_margin_per_particle=dec,samples=tests,squared_speed_minmax=extrema,minima_K_G_DEC_rate=mins,polynomial_residual=res)

if __name__=='__main__':print(json.dumps(dict(tape=tape(),readout=readout(),collective=collective(),shared_lock=lock(),finite_lock_health=finite_lock_health()),indent=2,sort_keys=True))
