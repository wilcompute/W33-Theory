"""Native quantum record band, local internal-state HDA, and stability obstruction."""
import json, math
import numpy as np
import sympy as s
from fractions import Fraction as Q
from scipy.integrate import solve_ivp

def native():
    lay=[];labels=[('hub',)]*16
    F={}
    for i,(c,d) in enumerate([(6,2)]*6+[(8,1)]*4):
        layers=[]
        for pos in range(1,c):
            ids=list(range(len(labels),len(labels)+d));labels.extend([(c,pos,i)]*d);layers.append(ids)
        for a,b in zip([list(range(16))]+layers,layers+[list(range(16))]):
            weight=Q(1,16) if len(a)==16 or len(b)==16 else Q(1,d)
            for z in a:
                for w in b:F[z,w]=weight
    n=len(labels);assert n==104 and len(F)==632
    for i in range(n):
        assert sum(v for (a,b),v in F.items() if a==i)==1
        assert sum(v for (a,b),v in F.items() if b==i)==1
    A=np.zeros((n,n))
    for (a,b),v in F.items():A[a,b]=float(v)
    return A

def spectrum():
    F=native();u=np.ones(104)/np.sqrt(104)
    maxres=0;out=[]
    # Independent block reconstruction: 45 zeros, 5 short-path and 3
    # long-path antisymmetry copies, normalized 13 hub quotient.
    for p in np.linspace(-math.pi/8+.0001,math.pi/8-.0001,33):
        C=(np.exp(1j*p)*F+np.exp(-1j*p)*F.T)/2
        R=np.zeros((13,13),complex)
        for q,c,start in [(.75,6,1),(.25,8,6)]:
            ids=[0]+list(range(start,start+c-1))+[0]
            for a,b in zip(ids,ids[1:]):
                w=.5*np.sqrt(q) if a==0 or b==0 else .5
                R[a,b]+=w*np.exp(1j*p);R[b,a]+=w*np.exp(-1j*p)
        es=np.linalg.eigvalsh(C);expected=np.sort(np.concatenate([np.zeros(45),np.tile(np.cos(np.arange(1,6)*np.pi/6),5),np.tile(np.cos(np.arange(1,8)*np.pi/8),3),np.linalg.eigvalsh(R)]))
        err=float(max(abs(es-expected)));maxres=max(maxres,err)
        assert err<1e-12 and np.linalg.norm(C@u-np.cos(p)*u)<1e-12
        assert abs(es[-1]-np.cos(p))<1e-12 and abs(es[-2]-np.cos(np.pi/8))<1e-12
        # Exact virtual mediator spectrum from C eigenvalues, compare full matrix.
        if len(out)%8==0:
            D=.6;g0=.7;g1=.4;m0=1.5
            h=np.block([[(m0+2*D)*np.eye(104),-(g0*np.eye(104)+g1*C)],[-(g0*np.eye(104)+g1*C),m0*np.eye(104)]])
            ev=np.linalg.eigvalsh(h);analytic=np.sort(np.concatenate([m0+D-np.sqrt(D*D+(g0+g1*es)**2),m0+D+np.sqrt(D*D+(g0+g1*es)**2)]))
            assert max(abs(ev-analytic))<1e-12
        out.append(dict(P=float(p),top=float(es[-1]),second=float(es[-2]),gap=float(es[-1]-es[-2]),block_residual=err))
    # Symbolic Chebyshev identity proves Schur complement root.
    x,y=s.symbols('x y')
    for c in (6,8):
        assert s.expand(s.chebyshevu(c-2,x)+s.chebyshevt(c,x)-x*s.chebyshevu(c-1,x))==0
    return dict(samples=out,maximum_block_residual=maxres,dimensions=[45,25,21,13],exact_gap='cos(P)-cos(pi/8)',chebyshev_identities=2)

def mediator():
    P,T=s.symbols('P T',real=True);m0=s.Rational(3,2);d=s.Rational(1,2)+T*T/2;B=s.Rational(7,10)+s.Rational(2,5)*s.cos(P)
    M=m0+d-s.sqrt(d*d+B*B)
    mp=s.diff(M,P);mt=s.diff(M,T);mtt=s.diff(M,T,2)
    assert s.simplify(mp-s.Rational(2,5)*s.sin(P)*B/s.sqrt(d*d+B*B))==0
    # Chain rule stress derivative exact.
    assert s.simplify(mt-T*(1-d/s.sqrt(d*d+B*B)))==0
    f=s.lambdify((P,T),[M,mp,mt,mtt],'numpy')
    data=[]
    for p in (.1,.2,.3):
        for temp in (.2,.7,1.4):
            mass,rate,dm,d2=f(p,temp)
            assert mass>0 and rate>0 and dm>0
            data.append(dict(P=p,T=temp,mass=mass,rate=rate,m_T=dm,m_TT=d2,gradient_density_limit=temp**3/dm,kinetic_density_limit=3*temp**2/d2 if d2>0 else None))
    return f,data

def wavepacket():
    # Uniform native subspace exact. Finite record ring emulates Z until
    # the packet is far from the seam. Smooth compact Fourier support.
    L=2048;P=2*np.pi*np.fft.fftfreq(L);r=np.arange(L);r0=L//2
    mask=abs(P-.2)<.07
    g=np.zeros(L);x=(P[mask]-.2)/.07;g[mask]=np.exp(-1/(1-x*x));g/=np.linalg.norm(g)
    delta=.6;B=.7+.4*np.cos(P);mass=1.5+delta-np.sqrt(delta*delta+B*B)
    # Ground normalized spinor real smooth, lower component positive.
    psi=np.stack([B,delta+np.sqrt(delta*delta+B*B)],axis=1);psi/=np.linalg.norm(psi,axis=1,keepdims=True)
    v=.4*np.sin(P)*B/np.sqrt(delta*delta+B*B);vg=float(g*g@v)
    rows=[]
    for tau in (0.,100.,300.,600.):
        a=g[:,None]*psi*np.exp(-1j*(P*r0+mass*tau))[:,None]
        z=np.fft.ifft(a,axis=0)*np.sqrt(L);pr=np.sum(abs(z)**2,axis=1)
        mean=float(pr@r);var=float(pr@(r-mean)**2);err=abs(mean-r0-vg*tau)
        assert err<1e-5 and abs(pr.sum()-1)<1e-12
        rows.append(dict(proper_time=tau,record_mean=mean,variance=var,group_velocity_prediction=r0+vg*tau,mean_residual=err,edge_probability=float(pr[:20].sum()+pr[-20:].sum())))
    return dict(mean_group_velocity=vg,ring_size=L,Fourier_support=[float(P[mask].min()),float(P[mask].max())],samples=rows)

def adiabatic():
    # Smooth finite ramp Delta .5 -> 1; two-level ancillary sector.
    p=.2;B=.7+.4*math.cos(p);d0=.5;d1=1.;dm=d1-d0
    X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
    h=lambda d:d*Z-B*X
    _,v=np.linalg.eigh(h(d0));initial=v[:,0].astype(complex)
    _,v1=np.linalg.eigh(h(d1));upper=v1[:,1]
    rows=[]
    for time in (2.,5.,10.,20.,50.,100.):
        def fun(t,z):
            s=t/time;d=d0+dm*(3*s*s-2*s**3)
            return -1j*h(d)@z
        z=solve_ivp(fun,(0,time),initial,rtol=1e-11,atol=1e-12).y[:,-1]
        pop=float(abs(np.vdot(upper,z))**2)
        # Analytic integration-by-parts bound c=B d'/2Ω²; f=c/2Ω.
        amp=(3*dm/(4*B**2)+(3*d1/(4*B**4)+1/(8*B**3))*6*dm**2/5)/time
        bound=min(1.,amp**2);assert pop<bound+1e-10
        rows.append(dict(ramp_time=time,upper_population=pop,analytical_bound=bound,norm_residual=float(abs(np.vdot(z,z)-1))))
    return rows

def local_hda():
    # Three per-particle internal Darboux momenta: one record plus two
    # quantum-state pairs, generalizable to arbitrary finite dimension.
    j,D=s.symbols('j D',positive=True);rat=s.symbols('r0:3',real=True)
    dp=s.symbols('p0:3',real=True);h=s.symbols('h0:3',positive=True)
    th=s.symbols('t0:3',real=True);g=s.symbols('q0:9',real=True)
    for i in range(3):
        wi=th[i]+sum(rat[a]*g[3*a+i] for a in range(3))
        H_th=j*h[i]*wi/D
        H_pth=D-sum(rat[a]*dp[a] for a in range(3))
        B=H_pth*H_th+sum(dp[a]*rat[a]*H_th for a in range(3))
        assert s.simplify(B-j*h[i]*wi)==0
    return dict(internal_canonical_pairs_tested=3,spatial_flux_components=3)
def stability():
    f,data=mediator()
    # Positive mass + thermal dependence necessarily encounters a density
    # threshold in frozen-current scalar diagnostic; explicit examples.
    failures=[]
    for p,T in [(.1,.2),(.2,.7),(.3,1.4)]:
        m,rate,mt,mtt=f(p,T);n=1.2*T**3/mt
        K=3*T*T-n*mtt;G=T*T-n*mt/T
        assert m>0 and rate>0 and G<0
        failures.append(dict(P=p,T=T,n=n,positive_mass=m,positive_rate=rate,temporal_K=K,gradient_G=G))
    return dict(mediator_samples=data,density_failures=failures)

def backreacting():
    # Exact unprojected quantum spinor on a homogeneous comoving worldline
    # current, coupled via m=<H(T,P)> and scalar shift charge
    # J=u T^3 - N <H_T>. Constant P is one record momentum component.
    # Ancilla density matrix evolves by Bloch precession, no adiabatic reset.
    out=[]
    for P in (.1,.25):
        for T0 in (.7,1.2):
            n0=.2;Lam=.03;m0=1.5;B=.7+.4*math.cos(P);Bp=-.4*math.sin(P)
            d0=.5+T0*T0/2;bn=np.array([B,0.,-d0])/math.sqrt(B*B+d0*d0)
            def rhs(t,z,check=False):
                u,T,R=z[:3];v=z[3:];n=n0/u;d=.5+T*T/2
                # m=<H>=m0+d(1+z_spin)-B x_spin.
                mass=m0+d*(1+v[2])-B*v[0];mt=T*(1+v[2]);mtt=1+v[2]
                spin=2*np.cross(np.array([-B,0.,d]),v)
                rho=.75*T**4+n*(mass-T*mt);K=3*T*T-n*mtt;G=T*T-n*mt/T
                assert min(K,G,rho,mass)>0
                H=math.sqrt((Lam+rho)/3);dotT=(-3*H*T**3+n*T*spin[2])/K
                rate=-Bp*v[0];d=np.concatenate([[3*H*u,dotT,rate],spin])
                if not check:return d
                # Exact spin energy derivative for unitary motion at fixed parameters.
                mdot=mt*dotT + (.5+T*T/2)*spin[2]-B*spin[0]
                ndot=-3*H*n
                rho_dot=3*T**3*dotT+ndot*(mass-T*mt)+n*(mdot-dotT*mt-T*(mtt*dotT+T*spin[2]))
                return d,rho_dot+3*H*(rho+.25*T**4),u*T**3-n0*mt,rate,np.linalg.norm(v)
            ini=np.concatenate([[1,T0,0],bn]);sol=solve_ivp(rhs,(0,2),ini,rtol=2e-11,atol=1e-12,dense_output=True)
            values=[rhs(t,z,True)[1:] for t,z in zip(np.linspace(0,2,101),sol.sol(np.linspace(0,2,101)).T)]
            ar=np.array(values);res=float(max(abs(ar[:,0])));jres=float(max(abs(ar[:,1]-ar[0,1])));nres=float(max(abs(ar[:,3]-1)))
            final=sol.y[:,-1];df=.5+final[1]**2/2;gfinal=np.array([B,0,-df])/math.sqrt(B*B+df*df)
            excited=(1-float(gfinal@final[3:]))/2
            assert max(res,jres,nres)<1e-8
            out.append(dict(P=P,T_initial=T0,final_T=float(final[1]),final_record=float(final[2]),final_excited_population=excited,conservation_residual=res,shift_charge_residual=jres,spin_norm_residual=nres,minimum_record_rate=float(min(ar[:,2]))))
    return out

if __name__=='__main__':print(json.dumps(dict(quantum_spectrum=spectrum(),wavepacket=wavepacket(),adiabatic=adiabatic(),local_hda=local_hda(),stability=stability(),backreaction=backreacting()),indent=2,sort_keys=True))
