"""Renewal-generated intensity, dust-clock backreaction and topological sign no-go."""
import json, math
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import expm, eig
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

COST=np.array([6,8]);PROB=np.array([.75,.25])
def r_root(s):
    x=brentq(lambda x:np.logaddexp(math.log(.75)-6*x,math.log(.25)-8*x)-s,-10-abs(s),10+abs(s),xtol=1e-14)
    return math.exp(x)
def generator(s,p,k=1.):
    M=-k*np.eye(8)
    for j in range(1,8):M[j,j-1]+=k*math.exp(-p)
    for c,b in zip(COST,PROB):M[0,c-1]+=k*b*math.exp(-p-s)
    return M

def renewal():
    data=[]
    for s in (-2.,-.5,0.,.5,2.):
        for p in (-.2,0.,.3):
            k=1.7;r=r_root(s);lam=k*(math.exp(-p)*r-1)
            G=generator(s,p,k);e,v=eig(G);j=np.argmax(e.real);ev=e[j];h=v[:,j].real;h*=np.sign(h[0]);assert min(h)>0
            err=abs(ev-lam);assert err<1e-11
            # Explicit Doob transform (row-generator convention).
            D=G*h[None,:]/h[:,None]-lam*np.eye(8)
            q=PROB*math.exp(-s)*r**(-COST);keff=k*math.exp(-p)*r
            assert abs(q.sum()-1)<1e-12
            E=np.sum(q*COST);var=np.sum(q*(COST-E)**2)
            assert np.max(abs(D.sum(axis=1)))<1e-11
            assert np.max(abs(D[0,COST-1]-keff*q))<1e-11
            assert np.max(abs(np.diag(D)+keff))<1e-11
            pi=np.array([sum(q[COST>=j])/E for j in range(1,9)])
            assert np.max(abs(pi@D))<1e-11
            rate=keff/E;variance=keff*(E+var)/E**3
            data.append(dict(s=s,p=p,Perron_residual=float(err),Doob_residual=float(np.max(abs(D.sum(axis=1)))),short_probability=float(q[0]),tick_density=keff,completion_density=rate,completion_variance_density=variance,Fano=variance/rate,potential=-lam))
    # Exact stationary residual distribution and finite-time first/second moments.
    mu=Q(13,2);var=Q(3,4);Fano=(mu+var)/mu**2
    pi=np.array([float(Q(1,1)/mu if j<=6 else Q(1,4)/mu) for j in range(1,9)])
    G=generator(0,0);assert np.max(abs(pi@G))<1e-15
    # row convention moment derivative via column transpose, completion moment
    J=np.zeros((8,8));J[0,5]=.75;J[0,7]=.25
    Z=np.zeros_like(G);M=np.block([[G.T,Z,Z],[J.T,G.T,Z],[J.T,2*J.T,G.T]])
    init=np.concatenate([pi,np.zeros(16)])
    finite=[]
    for t in (1.,5.,20.,100.,500.):
        a=expm(t*M)@init;m=a[8:16].sum();m2=a[16:].sum();vv=m2-m*m
        assert abs(m-t/float(mu))<1e-9
        finite.append(dict(volume=t,mean=float(m),variance=float(vv),Fano=float(vv/m),asymptotic_Fano=float(Fano)))
    return dict(tilted_cases=data,expected_cost=str(mu),cost_variance=str(var),completion_Fano=str(Fano),completion_density='2*k/13',completion_variance_density=str((mu+var)/mu**3)+'*k',joint_covariance_in_units_k=[['1',str(1/mu)],[str(1/mu),str((mu+var)/mu**3)]],joint_covariance_determinant_in_units_k2=str(var/mu**3),joint_clock_correlation_squared=str(mu/(mu+var)),finite_time=finite)

def curvature_sign():
    # On Ricci-flat Kerr, E4+i P4 = 48 M^2/(r+i a cos(theta))^6,
    # up to orientation reversal on P4. Exact rational real and imaginary.
    def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def inv(z):d=z[0]**2+z[1]**2;return z[0]/d,-z[1]/d
    def inv6(M,r,b):
        z=inv((r,b));v=(Q(1),Q(0))
        for _ in range(6):v=mul(v,z)
        return 48*M*M*v[0],48*M*M*v[1]
    # Avoid axis coordinate singularity: r=2M and a cos(theta)=3M/4,
    # realized with a=.9M, cos(theta)=5/6. r>r_+=M+sqrt(M²-a²).
    M=Q(1);a=Q(9,10);r=Q(2);b=Q(3,4)
    assert r>M and (r-M)**2>M*M-a*a and abs(b)<abs(a)
    kp=inv6(M,r,b);km=inv6(M,r,-b);sch=inv6(M,Q(3),Q(0))
    assert kp[0]<0 and kp[1]!=0 and km==(kp[0],-kp[1]) and sch[0]>0 and sch[1]==0
    witnesses=[]
    for u in range(-4,5):
        for v in range(-4,5):
            if u==v==0:continue
            vals=[u*e+v*p for e,p in (sch,kp,km)];neg=min(vals);pos=max(vals);assert neg<0 and pos>0
            # Four-volume clock rate 1+u E4+v P4; choose M-scale=2^-k
            # preserving r/M and spin. All curvature scalars scale M^-4.
            n=0
            while 1+neg*16**n>=0:n+=1
            witnesses.append(dict(E_coeff=u,P_coeff=v,negative=str(neg),positive=str(pos),mass_scale=str(Q(1,2**n)),negative_rate=str(1+neg*16**n)))
    return dict(Schwarzschild=[str(x) for x in sch],Kerr_north=[str(x) for x in kp],Kerr_south=[str(x) for x in km],combinations=len(witnesses),max_mass_halvings=max(int(math.log2(Q(x['mass_scale']).denominator)) for x in witnesses),witnesses=witnesses)

def dust_clock():
    # Same renewal potential per four-volume and per massive worldline proper
    # time. Use p as primitive-count tilt with completion tilt s=0, so W=k(1-e^-p).
    # Choose two supplied intensity units, and bare Lambda and mass.
    data=[]
    for mode in ("primitive","completion"):
      for p in (0.,.2,.8):
        for n0 in (.5,2.):
            kv=.08;km=.4;Lambda0=.02;m0=1.1
            r=math.exp(-p) if mode=="primitive" else r_root(p)
            q=PROB*math.exp(-p)*r**(-COST) if mode=="completion" else PROB
            E=float(q@COST);variance=float(q@(COST-E)**2)
            rate0=r if mode=="primitive" else r/E
            variance0=r if mode=="primitive" else r*(E+variance)/E**3
            L=Lambda0+kv*(1-r);m=m0+km*(1-r)
            Lp=kv*rate0;mp=km*rate0
            # u=a^3, conserved comoving dust number N. u_dot=sqrt(3L u²+3mN u).
            # V4_dot=u, W_line_dot=N; A_dot=Lp*u+mp*N.
            N=n0;u0=1.;T=3.
            def fn(t,z):
                u=z[0];return [math.sqrt(3*L*u*u+3*m*N*u),u,N,Lp*u+mp*N]
            ts=np.linspace(0,T,81)
            z=solve_ivp(fn,(0,T),[u0,0,0,0],t_eval=ts,rtol=2e-12,atol=1e-13).y
            u,V,ell,A=z;R=4*L+m*N/u;rate=Lp+mp*N/u
            residual=float(max(abs(rate-(Lp+(mp/m)*(R-4*L)))))
            r0=float(max(abs(A-(Lp*V+mp*ell))))
            # analytic dust+Lambda solution with positive Lambda
            b=m*N/L;phase=np.arcsinh(math.sqrt(u0/b));exact=b*np.sinh(phase+math.sqrt(3*L)*ts/2)**2
            err=float(max(abs(u-exact)));assert max(err,residual,r0)<1e-8
            # Independent local primitive event processes on volume and proper
            # length at s=0: total count is Poisson with mean A.
            # Compare completion count variance on long segments, using same mean
            # primitive budget and independent renewal processes per carrier.
            data.append(dict(mode=mode,p=p,comoving_number=N,Lambda=L,mass=m,final_u=float(u[-1]),fourvolume=float(V[-1]),worldline_proper_sum=float(ell[-1]),clock_mean=float(A[-1]),asymptotic_clock_variance=float(variance0*(kv*V[-1]+km*ell[-1])),volume_only_clock=float(Lp*V[-1]),curvature_rate_residual=residual,integral_residual=r0,analytic_scale_residual=err))
    return data

if __name__=='__main__':print(json.dumps(dict(renewal=renewal(),topological_sign=curvature_sign(),dust_clock=dust_clock()),indent=2,sort_keys=True))
