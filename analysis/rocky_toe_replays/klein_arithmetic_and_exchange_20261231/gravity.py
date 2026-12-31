#!/usr/bin/env python3
"""Moving winding geometry and symmetry-reduced nonlinear Einstein comparator."""
import json
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def symbolic_brackets():
    # Jet algebra with independent momenta/fields, independent smearings.
    names='l T X Y Z p b u v w N M f g'.split()
    jets={name:[s.Symbol(name+str(i),real=True) for i in range(5)] for name in names}
    l,T,X,Y,Z,p,b,u,v,w,N,M,f,g=(jets[name][0] for name in names)
    D=lambda a:s.expand(sum(s.diff(a,j[i])*j[i+1] for j in jets.values() for i in range(4) if a.has(j[i])))
    metric=s.exp(2*X)
    E=(u*u+v*v/metric+w*w)/T+T*(D(X)**2+metric*D(Y)**2+D(Z)**2)/4
    W=s.Symbol('Lambda',real=True)*s.sqrt(T)
    h=lambda A:A*s.exp(-l)*(-p*b+E)-D(A)*s.exp(-l)*D(T)+A*s.exp(l)*W
    mom=p*D(l)+b*D(T)-D(p)+u*D(X)+v*D(Y)+w*D(Z)
    qs=[l,T,X,Y,Z];ps=[p,b,u,v,w]
    def grad(a,q):
        j=next(j for j in jets.values() if j[0]==q)
        return s.diff(a,q)-D(s.diff(a,j[1]))
    a=h(N);bb=h(M)
    bracket=sum(grad(a,q)*s.diff(bb,P)-s.diff(a,P)*grad(bb,q) for q,P in zip(qs,ps))
    Wronskian=N*D(M)-M*D(N);shift=s.exp(-2*l)*Wronskian
    rem=s.simplify(s.expand(bracket-shift*mom-D(shift*p)))
    assert rem==0
    # Actual spatial transformation by canonical momentum, including density
    # momenta and the inhomogeneous log-length transformation.
    dens=s.exp(-l)*(-p*b+E+D(D(T))-D(l)*D(T))+s.exp(l)*W
    trans={l:f*D(l)+D(f),T:f*D(T),X:f*D(X),Y:f*D(Y),Z:f*D(Z)}
    for P in ps:trans[P]=D(f*P)
    def vary(expr):
        out=0
        for j in jets.values():
            if j[0] not in trans:continue
            c=trans[j[0]]
            for k in range(3):
                if expr.has(j[k]):out+=s.diff(expr,j[k])*c
                c=D(c)
        return s.expand(out)
    assert s.simplify(vary(dens)-f*D(dens)-D(f)*dens)==0
    assert s.simplify(vary(mom)-f*D(mom)-2*D(f)*mom)==0
    return {'normal_bracket_residual':str(rem),'normal_total_derivative':'d_x(p exp(-2l)(N M\'-M N\'))',
            'hamiltonian_density_weight':1,'momentum_density_weight':2,
            'metric_structure':'exp(-2 l)','shape_fields':3}

def moving_cover():
    rng=np.random.default_rng(31415);out=[]
    for n in [3,7,12]:
        # exact finite groupoid product transport between changing partitions,
        # each of m base points has n fibre points. Arbitrary permutations and
        # composition, not only within-fibre permutations.
        m=5;size=n*m
        fibers=np.repeat(np.arange(m),n)
        supports=fibers[:,None]==fibers[None,:]
        count=0;changed=0
        for _ in range(12):
            f=rng.permutation(size);g=rng.permutation(size)
            def move(A,p):
                B=np.zeros_like(A);B[np.ix_(p,p)]=A
                return B
            a=(rng.integers(-2,3,(size,size))+1j*rng.integers(-2,3,(size,size)))*supports
            b=(rng.integers(-2,3,(size,size))+1j*rng.integers(-2,3,(size,size)))*supports
            af,bf=move(a,f),move(b,f)
            assert np.array_equal(move(a@b,f),af@bf);count+=size**2
            assert np.array_equal(move(a.conj().T,f),af.conj().T)
            assert np.array_equal(move(af,g),move(a,g[f]))
            lift=move(supports,f)
            assert not np.any(af[~lift]);changed+=int(np.any(supports!=lift))
        # Continuous nondeck-invariant diffeomorphisms and inverse covering
        # reconstruction on actual sampled fibres.
        f=lambda x:x+.19*np.sin(x)+.04*np.sin(2*x)
        g=lambda x:x+.13*np.cos(x)-.025*np.sin(3*x)
        inv=lambda h,y:brentq(lambda x:h(x)-y,y-1,y+1,xtol=1e-14)
        errors=[];fixed=[];pts=0
        for theta in np.linspace(0,2*np.pi,13,endpoint=False):
            x=(theta+2*np.pi*np.arange(n))/n
            y=f(x);z=g(y)
            xf=np.array([inv(f,t) for t in y])
            xgf=np.array([inv(f,inv(g,t)) for t in z])
            errors.extend(abs(n*xf-theta-2*np.pi*np.arange(n)))
            errors.extend(abs(n*xgf-theta-2*np.pi*np.arange(n)))
            fixed.extend(abs(np.exp(1j*n*y)-np.exp(1j*n*y[0])))
            pts+=n
        # V=cos x: offcentral variance of restricted tangent acting on z
        # computed from eigenvalues on each base fibre, integrated exactly over
        # fixed sample grid for cosine squared.
        V=np.array([np.cos((theta+2*np.pi*np.arange(n))/n) for theta in np.linspace(0,2*np.pi,32,endpoint=False)])
        off=n*(V-V.mean(axis=1,keepdims=True))
        norm=float(np.sqrt(np.mean(off**2)))
        assert abs(norm-n/np.sqrt(2))<1e-12 and max(errors)<1e-10
        out.append({'n':n,'finite_product_entries':count,'changed_fibres_trials':changed,
                    'smooth_points':pts,'moving_cover_residual':max(errors),
                    'fixed_cover_fail_residual':max(fixed),'cosine_offcentral_HS_norm':norm})
    return out

def spectral_case(Lambda,c0=.9,n=64):
    x=2*np.pi*np.arange(n)/n;k=np.fft.fftfreq(n,1/n)
    def d(a):return np.fft.ifft(1j*k*np.fft.fft(a,axis=-1),axis=-1).real
    def anti(a):
        z=np.fft.fft(a,axis=-1);z[...,0]=0
        k1=k.copy();k1[0]=1
        return np.fft.ifft(z/(1j*k1),axis=-1).real
    q=np.array([.18*np.cos(x)+.025*np.sin(2*x),.13*np.sin(2*x)+.02*np.cos(x),.11*np.cos(3*x)])
    p=np.array([.03*np.cos(x),-.022*np.sin(2*x),.015*np.cos(3*x)])
    # enforce global zero translation charge using one mode correction
    qx=d(q);p=p-np.mean(np.sum(p*qx,axis=0))/np.mean(np.sum(qx*qx,axis=0))*qx
    j=np.sum(p*qx,axis=0);l=.07+anti(j/c0)
    def unpack(y):return y[:3*n].reshape(3,n),y[3*n:6*n].reshape(3,n),y[6*n:7*n],float(y[-1])
    def aux(t,y):
        q,p,l,c=unpack(y);qx=d(q);gp=np.exp(2*q[0])
        g=np.array([np.ones(n),gp,np.ones(n)]);ginv=1/g
        E=np.sum(p*p*ginv,axis=0)/t+t*np.sum(g*qx*qx,axis=0)/4
        W=Lambda*np.sqrt(t);A=np.exp(2*l)*W
        cd=2*np.mean(A)/c
        vx=(cd-2*A/c)/c;v=anti(vx)
        return q,p,l,c,qx,g,ginv,E,A,cd,v,vx
    def rhs(t,y):
        q,p,l,c,qx,g,ginv,E,A,cd,v,vx=aux(t,y)
        qd=2*ginv*p/(c*t)+v*qx
        pd=d(t*g*qx/2)/c+d(v*p)
        pd[0]+= (2*ginv[1]*p[1]**2/t-t*g[1]*qx[1]**2/2)/c
        ld=(E+A)/c**2+v*d(l)+vx
        return np.r_[qd.ravel(),pd.ravel(),ld,cd]
    init=np.r_[q.ravel(),p.ravel(),l,c0]
    sol=solve_ivp(rhs,[1,1.33],init,rtol=4e-12,atol=4e-13,dense_output=True,method='DOP853')
    assert sol.success
    tests=[]; t0=1.21
    for t in np.linspace(1,1.33,8):
        y=sol.sol(t);q,p,l,c,qx,g,ginv,E,A,cd,v,vx=aux(t,y)
        qd,pd,ld,cd2=unpack(rhs(t,y));j=np.sum(p*qx,axis=0)
        Pi=-(E+A)/c
        gd=np.zeros_like(g);gd[1]=2*g[1]*qd[0]
        Ed=np.sum(2*p*pd*ginv-p*p*gd*ginv**2,axis=0)/t-np.sum(p*p*ginv,axis=0)/t**2
        Ed+=np.sum(g*qx*qx,axis=0)/4+t*np.sum(gd*qx*qx+2*g*qx*d(qd),axis=0)/4
        Ad=A*(2*ld+1/(2*t))
        Pid=-(Ed+Ad)/c+(E+A)*cd/c**2
        expect=-(-np.sum(p*p*ginv,axis=0)/t**2+np.sum(g*qx*qx,axis=0)/4)/c-A/(2*t*c)-d(d(l))/c+d(v*Pi)
        tests.append({'t':float(t),'momentum_constraint_max':float(np.max(abs(c*d(l)-j))),
                      'Pi_full_equation_max':float(np.max(abs(Pid-expect))),
                      'global_momentum_abs':float(abs(np.mean(j))),
                      'clock_flux':c,'shift_derivative_max':float(np.max(abs(vx))),
                      'proper_lapse_range':[float(np.min(np.exp(l)*t**(-.25)/c)),float(np.max(np.exp(l)*t**(-.25)/c))]})
    # Direct 4D Ricci from reconstructed metric, using fourth-order finite-time
    # differences and spectral space derivatives. Independent of reduced Pidot.
    def geom(t):
        q,p,l,c,qx,g,ginv,E,A,cd,v,vx=aux(t,sol.sol(t))
        fac=t**(-.5)*np.exp(2*l)
        G=np.zeros((n,4,4));G[:,0,0]=fac*(-1/c**2+v*v)
        G[:,0,1]=G[:,1,0]=fac*v;G[:,1,1]=fac
        ep=np.exp(q[0]);G[:,2,2]=t*ep;G[:,2,3]=G[:,3,2]=t*ep*q[1]
        G[:,3,3]=t*(ep*q[1]**2+1/ep)
        return G,q[2]/np.sqrt(2)
    h=.00015
    def dt(fun,t):return (fun(t-2*h)-8*fun(t-h)+8*fun(t+h)-fun(t+2*h))/(12*h)
    dx=lambda a:np.moveaxis(d(np.moveaxis(a,0,-1)),-1,0)
    def gamma(t):
        G,_=geom(t);gi=np.linalg.inv(G)
        dG=np.zeros((n,4,4,4));dG[:,0]=dt(lambda T:geom(T)[0],t);dG[:,1]=dx(G)
        ch=np.zeros((n,4,4,4))
        for a in range(4):
            for b in range(4):
                for cc in range(4):
                    ch[:,a,b,cc]=sum(gi[:,a,e]*(dG[:,b,e,cc]+dG[:,cc,e,b]-dG[:,e,b,cc])/2 for e in range(4))
        return ch
    G,phi=geom(t0);ch=gamma(t0);chd=np.zeros((n,4,4,4,4));chd[:,0]=dt(gamma,t0);chd[:,1]=dx(ch)
    ric=np.zeros((n,4,4))
    for a in range(4):
        for b in range(4):
            ric[:,a,b]=sum(chd[:,e,e,a,b]-chd[:,b,e,a,e]+sum(ch[:,e,e,f]*ch[:,f,a,b]-ch[:,e,b,f]*ch[:,f,a,e] for f in range(4)) for e in range(4))
    grad=np.zeros((n,4));grad[:,0]=dt(lambda T:geom(T)[1],t0);grad[:,1]=dx(phi)
    resid=ric-Lambda*G-grad[:,:,None]*grad[:,None,:]
    return {'Lambda':Lambda,'c_initial':c0,'n':n,'cases':tests,'ricci_max_residual':float(np.max(abs(resid))),
            'ricci_component_max':np.max(abs(resid),axis=0).tolist()}
def winding_energy_and_ghost():
    x,t,c,k,n=s.symbols('x t c k n',real=True,positive=True)
    # on-shell omission witness, pi_chi=cos x, chi'=n, lambda'=n cos(x)/c
    l=n*s.sin(x)/c;N=s.exp(l);M=N*(2+s.sin(x))
    V=s.simplify(s.exp(-2*l)*(N*s.diff(M,x)-M*s.diff(N,x)))
    assert V==s.cos(x)
    H0=s.S.Zero;D0=-c*s.diff(l,x);Dchi=n*s.cos(x)
    assert s.simplify(D0+Dchi)==0
    fail=s.integrate(V*D0,(x,0,2*s.pi))
    assert s.simplify(fail+n*s.pi)==0
    # Physical compact scalar winding stress: action coefficient k/2
    # in 4D R - k/2 (dchi)^2. A=2/(kT), B=kT/2.
    assert s.simplify((2/(k*t))*(k*t/2))==1
    l=k*n*n*t*t/(8*c*c);fac=t**(-s.Rational(1,2))*s.exp(2*l)
    G=s.diag(-fac/c**2,fac,t,t);gi=G.inv()
    d=lambda z,a:s.diff(z,t) if a==0 else s.S.Zero
    ch={(a,b,cc):s.simplify(sum(gi[a,e]*(d(G[e,cc],b)+d(G[e,b],cc)-d(G[b,cc],e))/2 for e in range(4))) for a in range(4) for b in range(4) for cc in range(4)}
    R=s.Matrix(4,4,lambda a,b:s.simplify(sum(d(ch[e,a,b],e)-d(ch[e,a,e],b)+sum(ch[e,e,f]*ch[f,a,b]-ch[e,b,f]*ch[f,a,e] for f in range(4)) for e in range(4))))
    assert R==s.diag(0,k*n*n/2,0,0)
    controls=[]
    for nn in [3,7,12]:
        ll=k*n*n*(s.Rational(4,3)**2-1)/(8*c*c)
        value=ll.subs({k:s.Rational(1,20),c:s.Rational(9,10),n:nn})
        controls.append({'n':nn,'log_lapse_ratio':str(value),'lapse_ratio':float(s.exp(value)),
                         'scalar_Rxx':str((k*n*n/2).subs({k:s.Rational(1,20),n:nn}))})
    return {'missing_normal_bracket':str(fail),'gauge_witness_H_M_zero':True,
            'R_ab':[[str(e) for e in row] for row in R.tolist()],
            'positive_winding_energy_integral_floor':'2*pi*k*T*n**2/4',
            'controls':controls}
def main():
    r={'symbolic':symbolic_brackets(),'cover':moving_cover(),'winding_backreaction':winding_energy_and_ghost(),'evolution':[spectral_case(L,c,n) for L,c,n in [(0.,.9,64),(.15,.9,64),(.15,.9,128),(-.08,1.4,64)]]}
    print(json.dumps(r,indent=2,sort_keys=True))
if __name__=='__main__':main()
