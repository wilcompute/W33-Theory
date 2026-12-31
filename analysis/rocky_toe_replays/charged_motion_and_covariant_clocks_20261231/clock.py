"""Local record-fluid Hamiltonian closure, kinetic backreaction and two-count calibration."""
import json, math
import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def local_bracket():
    # Independent symbols and covariant scalar quantities. Spatial metric
    # chosen diagonal positive (tensor argument in report generalizes).
    P,j,Y,m,mX,mP=s.symbols('P j Y m mX mP',real=True)
    D=s.symbols('D',positive=True)
    h=s.symbols('h0:3',positive=True)
    f=s.symbols('f0:3',real=True);th=s.symbols('t0:3',real=True);r=s.symbols('r0:3',real=True)
    w=[th[i]+P*r[i] for i in range(3)]
    X=(Y*Y-sum(h[i]*f[i]*f[i] for i in range(3)))/2
    A=2*X-j*m*mX/D
    dpR=(m*mP+sum(h[i]*w[i]*r[i] for i in range(3)))/D
    dpTh=D-P*dpR
    for i in range(3):
        H_f=A*h[i]*f[i];H_t=j*h[i]*w[i]/D;H_r=P*H_t
        assert s.simplify(Y*H_f+dpTh*H_t+dpR*H_r-h[i]*(A*Y*f[i]+j*th[i]+P*j*r[i]))==0
    # Along actual dust flow v=-w^sharp/D, Lorentz factor D/m.
    assert s.simplify((D/m)*(dpR-sum(h[i]*w[i]*r[i] for i in range(3))/D)-mP)==0
    # Off-axis n current. Explicit symbolic differentiation of eliminated
    # Lagrangian for a test mass model in three spatial dimensions.
    mass=2+P**2+X/s.Integer(5)
    DD=s.sqrt(mass**2+sum(h[i]*w[i]**2 for i in range(3)))
    L=X**2-j*DD
    assert s.simplify(s.diff(L,Y)-(2*X-j*mass/(5*DD))*Y)==0
    assert s.simplify(-s.diff(L,P)-(2*P*mass+sum(h[i]*w[i]*r[i] for i in range(3)))*j/DD)==0
    # Continuity identity in homogeneous model for arbitrary smooth mass m(T).
    T,n,H,mt,mtt,mm=s.symbols('T n H mt mtt mm',real=True)
    dT=-3*H*T**3/(3*T**2-n*mtt)
    dn=-3*H*n
    rho=3*T**4/4+n*(mm-T*mt);pressure=T**4/4
    residual=s.simplify((3*T**3-n*T*mtt)*dT+(mm-T*mt)*dn+3*H*(rho+pressure))
    assert residual==0
    bad=s.simplify((3*T**3+n*mt)*dT+mm*dn+3*H*(3*T**4/4+n*mm+pressure))
    assert bad!=0
    return dict(spatial_bracket_components=3,proper_clock_identity=True,explicit_elimination_derivatives=2,homogeneous_conservation=str(residual),uncorrected_stress_residual=str(s.factor(bad)))

def mass_funcs():
    P,T=s.symbols('P T',real=True,positive=True)
    m0=s.Rational(6,5);k=s.Rational(1,20)*s.exp(-s.Rational(2,5)/T);b=s.exp(-s.Rational(3,5)/T)
    M=m0+k*(1-s.exp(-P))+k*b*(1-s.exp(P))
    fun=s.lambdify((P,T),[M,s.diff(M,T),s.diff(M,T,2),s.diff(M,P),-s.diff(M,P,2)],'numpy')
    return fun

def homogeneous():
    fn=mass_funcs();out=[]
    for P in (.08,.2):
        for T0 in (.7,1.4):
            for N in (.5,1.):
                Lambda=.03
                def derivatives(z):
                    u,T,R,noise=z
                    m,mt,mtt,mp,var=fn(P,T);n=N/u
                    rho=3*T**4/4+n*(m-T*mt);press=T**4/4
                    H=math.sqrt((Lambda+rho)/3)
                    K=3*T*T-n*mtt;G=T*T-n*mt/T
                    assert K>0 and G>0 and mp>0 and m>0 and rho>0
                    dT=-3*H*T**3/K
                    return np.array([3*H*u,dT,mp,var]),(rho,press,H,K,G,m,mt,mtt)
                y0=[1,T0,0,0]
                direct=solve_ivp(lambda t,z:derivatives(z)[0],(0,2),y0,rtol=2e-11,atol=1e-12,dense_output=True)
                # Different lapse coordinate, same proper time: tau=t+.15 sin(t).
                end=brentq(lambda t:t+.15*math.sin(t)-2,1,3)
                alternate=solve_ivp(lambda t,z:(1+.15*math.cos(t))*derivatives(z)[0],(0,end),y0,rtol=2e-11,atol=1e-12)
                er=float(max(abs(alternate.y[:,-1]-direct.y[:,-1])))
                times=np.linspace(0,2,100);res=[];bad=[];js=[];cs=[];rates=[]
                for z in direct.sol(times).T:
                    u,T,R,noise=z;n=N/u
                    d,(rho,press,H,K,G,m,mt,mtt)=derivatives(z)
                    dT=d[1];dn=-3*H*n
                    residual=(3*T**3-n*T*mtt)*dT+(m-T*mt)*dn+3*H*(rho+press)
                    wrong=(3*T**3+n*mt)*dT+m*dn+3*H*(3*T**4/4+n*m+press)
                    res.append(abs(residual));bad.append(abs(wrong));js.append(u*T**3-N*mt);cs.append(G/K);rates.append(d[2])
                assert max(res)<1e-10 and max(abs(np.array(js)-js[0]))<1e-8 and er<1e-8
                out.append(dict(P=P,T_initial=T0,comoving_count=N,final_u=float(direct.y[0,-1]),final_T=float(direct.y[1,-1]),record=float(direct.y[2,-1]),conditional_variance=float(direct.y[3,-1]),lapse_reparameterization_residual=er,shift_charge_residual=float(max(abs(np.array(js)-js[0]))),conservation_residual=float(max(res)),omitting_interaction_stress_residual=float(max(bad)),fixed_current_acoustic_range=[float(min(cs)),float(max(cs))],clock_rate_range=[float(min(rates)),float(max(rates))]))
    return out


def regularity_failure():
    fn=mass_funcs();rows=[]
    for T,n in ((.05,.2),(.1,.2)):
        P=.2;m,mt,mtt,mp,var=fn(P,T)
        K=3*T*T-n*mtt;G=T*T-n*mt/T
        assert m>0 and mp>0 and 3*T**4/4+n*(m-T*mt)>0
        assert (K<0 and G>0) or (G<0 and K>0)
        rows.append(dict(P=P,T=T,density=n,positive_clock_rate=mp,positive_mass=m,kinetic_K=float(K),gradient_G=float(G),Legendre_fold_density=float(3*T*T/mtt),gradient_zero_density=float(T**3/mt)))
    return rows

def calibration():
    # Joint local forward & reverse counts under fixed bath; parameters
    # u=log proper time, v=inverse temperature.
    A,B,E,e=s.symbols('A B E e',positive=True)
    F=s.Matrix([[A+B,-E*A-(E+e)*B],[-E*A-(E+e)*B,E**2*A+(E+e)**2*B]])
    assert s.simplify(F.det()-A*B*e**2)==0
    V=s.simplify(F.inv()[0,0])
    assert s.simplify(V-((E+e)**2/A+E**2/B)/e**2)==0
    # Same coordinate signed rate at two distinct lapses from previous packet;
    # joint mean pair exactly resolves both.
    eps=1.;eb=5.;k0=1.;Tinf=1.;duration=1000.
    def rates(N):
        T=Tinf/N;t=N*duration
        return t*k0*math.exp(-eb/T),t*k0*math.exp(-(eb+eps)/T)
    target=.2;S0=rates(target)[0]-rates(target)[1]
    other=brentq(lambda N:rates(N)[0]-rates(N)[1]-S0,.37,1.)
    rows=[]
    for N in (target,other):
        X,Y=rates(N);Tinfer=eps/math.log(X/Y)
        tau=X/(k0*math.exp(-eb/Tinfer))
        var=((eb+eps)**2/X+eb**2/Y)/eps**2
        assert abs(Tinfer-Tinf/N)<1e-10 and abs(tau-N*duration)<1e-8
        rows.append(dict(lapse=N,forward_mean=X,reverse_mean=Y,signed_mean=X-Y,inferred_proper_time=tau,inferred_temperature=Tinfer,relative_uncertainty_lower_bound=math.sqrt(var)))
    # Finite samples only; no exact estimator when reverse count zero or wrong order.
    rng=np.random.default_rng(314159)
    res=[]
    for scale in (1.,10.,100.,1000.):
        f,b=rates(.2);f*=scale;b*=scale
        x=rng.poisson(f,size=100000);y=rng.poisson(b,size=100000);v=(x>y)&(y>0)
        temps=eps/np.log(x[v]/y[v]);tauhat=x[v]*np.exp(eb/temps)/k0;true=.2*duration*scale
        res.append(dict(scale=scale,valid_fraction=float(np.mean(v)),relative_RMS=float(np.sqrt(np.mean((tauhat/true-1)**2))),CR_bound=float(math.sqrt(((eb+eps)**2/f+eb**2/b)/eps**2))))
    return dict(Fisher_det=str(s.factor(F.det())),inverse_log_time_information=str(s.factor(V)),same_signed_rate_cases=rows,finite_sample=res)

if __name__=='__main__':print(json.dumps(dict(local_bracket=local_bracket(),homogeneous=homogeneous(),regularity_failure=regularity_failure(),calibration=calibration()),indent=2,sort_keys=True))
