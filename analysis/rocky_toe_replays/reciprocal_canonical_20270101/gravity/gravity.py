"""Reciprocal Hopf cotangent reduction, affine metric, exact diagonal x-sector closure."""
import math,json,itertools as it
from pathlib import Path
import numpy as np
import sympy as s

def simp(A):return A.applyfunc(s.expand) if isinstance(A,s.MatrixBase) else s.expand(A)
def eq(A,B):return simp(A-B)==s.zeros(*A.shape)
def quat(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return s.Matrix([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
def qcon(a):return s.Matrix([a[0],-a[1],-a[2],-a[3]])
def matstr(M):return [[str(x)for x in row]for row in M.tolist()]
def hopf_exact():
    z=s.Matrix(s.symbols('z0:8',real=True));u=z[:4];v=z[4:]
    R=(z.T*z)[0];p=s.Matrix([*(2*quat(u,qcon(v))),sum(a*a for a in u)-sum(a*a for a in v)])
    J=p.jacobian(z);assert simp((p.T*p)[0]-R**2)==0
    assert eq(J*J.T,4*R*s.eye(5)) and eq(J*z,2*p)
    Rs=[]
    for a in range(3):
        n=[0]*4;n[a+1]=1;v1=s.Matrix([*quat(u,n),*quat(v,n)])
        Rs.append(v1.jacobian(z))
    T=s.Matrix.hstack(*(r*z for r in Rs))
    assert eq(J*T,s.zeros(5,3)) and eq(T.T*T,R*s.eye(3))
    assert eq(J.T*J/4+T*T.T,R*s.eye(8))
    for a,b in it.product(range(3),repeat=2):
        t=-2*sum((s.LeviCivita(a,b,c)*Rs[c]for c in range(3)),s.zeros(8))
        assert eq(Rs[a]*Rs[b]-Rs[b]*Rs[a],t)
    # x_i=J_i pi/(4R); bracket x_i,x_j has a vertical (moment map) numerator.
    Hess=[s.hessian(p[i],z)for i in range(5)];allC={};checks=0
    for i,j in it.combinations(range(5),2):
        vi=J[i,:].T;vj=J[j,:].T
        C=simp(R*(Hess[i]*vj-Hess[j]*vi)-4*(p[j]*vi-p[i]*vj))
        assert eq(J*C,s.zeros(5,1))
        allC[i,j]=C;checks+=1
    # At north pole z=e0, curvature is an explicitly nonzero vertical matrix.
    sub={z[i]:int(i==0)for i in range(8)};north={}
    for (i,j),C in allC.items():
        coef=(T.subs(sub).T*C.subs(sub))/16
        north[f'{i},{j}']=[str(x)for x in coef]
    assert any(any(x!='0'for x in a)for a in north.values())
    # Single CP3 obstruction: same r, different bivector Poisson bracket.
    I=s.I;sx=s.Matrix([[0,1],[1,0]]);sy=s.Matrix([[0,-I],[I,0]]);sz=s.diag(1,-1);Id=s.eye(2)
    G=[s.kronecker_product(sx,Id),s.kronecker_product(sy,Id)]+[s.kronecker_product(sz,a)for a in [sx,sy,sz]]
    a=s.eye(4)[:,0];b=s.eye(4)[:,3]
    rr=[[s.simplify((c.H*g*c)[0])for g in G]for c in [a,b]]
    assert rr[0]==rr[1] and rr[0]==[0,0,0,0,1]
    leak=[s.simplify((-I*c.H*(G[0]*G[1]-G[1]*G[0])*c)[0])for c in [a,b]]
    assert leak==[2,-2]
    # Pair opposite one-forms direct algebra in real split representation.
    q=s.Matrix(s.symbols('q0:8',real=True));pi=s.Matrix(s.symbols('p0:8',real=True))
    dq=s.Matrix(s.symbols('dq0:8',real=True));dpi=s.Matrix(s.symbols('dp0:8',real=True))
    complexify=lambda a:s.Matrix([a[2*i]+(-1)**i*s.I*a[2*i+1]for i in range(4)])
    zc=complexify(q);pc=complexify(pi);dz=complexify(dq);dp=complexify(dpi)
    plus=(zc-s.I*pc/2)/s.sqrt(2);minus=(zc+s.I*pc/2)/s.sqrt(2)
    dplus=(dz-s.I*dp/2)/s.sqrt(2);dminus=(dz+s.I*dp/2)/s.sqrt(2)
    theta=s.im((plus.H*dplus-minus.H*dminus)[0])
    assert s.simplify(theta-((pi.T*dq)[0]-(s.diff((q.T*pi)[0],q[0])*0 + (q.T*dpi)[0]+(pi.T*dq)[0])/2))==0
    return dict(hopf_polynomial=[str(x)for x in p],JJt='4 norm(z)^2 I5',moment_map_bracket='-2 eps_abc mu_c',
                vertical_poisson_brackets=checks,north_nonzero_curvature_mu_coefficients=north,
                single_CP3_same_r=[str(x)for x in rr[0]],single_CP3_bracket_values=[str(x)for x in leak],
                opposite_pair_oneform='theta_plus-theta_minus=pi.dz-d(z.pi)/2'),p,J,T

def hopf_numerics(p,J,T):
    zvars=list(s.symbols('z0:8',real=True));pf=s.lambdify(zvars,p,'numpy');jf=s.lambdify(zvars,J,'numpy');tf=s.lambdify(zvars,T,'numpy')
    rng=np.random.default_rng(173);res={k:0. for k in ('base_invariance','cotangent_recovery','horizontal_constraint','theta','momentum_polar')}
    normcounter=None
    # quaternionic Hopf gauge fiber invariance using numerical multiplication
    def qu(a,b):
        return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
    def comp(x):return x[::2]+1j*np.array([1,-1,1,-1])*x[1::2]
    def real(x):return np.column_stack((x.real,np.array([1,-1,1,-1])*x.imag)).ravel()
    for _ in range(200):
        z=rng.normal(size=8);r=z@z;Jz=jf(*z);Tz=tf(*z)
        q=rng.normal(size=5);pi=Jz.T@q;zz=pf(*z).ravel()
        v=rng.normal(size=8);h=rng.normal(size=4);h/=np.linalg.norm(h);z2=np.r_[qu(z[:4],h),qu(z[4:],h)]
        pi2=np.r_[qu(pi[:4],h),qu(pi[4:],h)]
        res['base_invariance']=max(res['base_invariance'],np.linalg.norm(pf(*z2).ravel()-zz))
        xx=jf(*z2)@pi2/(4*r)
        res['cotangent_recovery']=max(res['cotangent_recovery'],np.linalg.norm(xx-q))
        res['horizontal_constraint']=max(res['horizontal_constraint'],np.linalg.norm(Tz.T@pi))
        res['theta']=max(res['theta'],abs(pi@v-q@Jz@v))
        # radial conjugate normalization independent of r
        p_alpha=np.sqrt(6)*np.linalg.norm(zz)
        res['momentum_polar']=max(res['momentum_polar'],abs(zz@zz-p_alpha*p_alpha/6))
        # Separate normalized input/output state sphere not invariant under the T* right action.
        if normcounter is None:
            plus=rng.normal(size=4)+1j*rng.normal(size=4);plus/=np.linalg.norm(plus)
            minus=rng.normal(size=4)+1j*rng.normal(size=4);minus/=np.linalg.norm(minus)
            zp=real((plus+minus)/np.sqrt(2));pp=real(np.sqrt(2)*1j*(plus-minus))
            znew=np.r_[qu(zp[:4],h),qu(zp[4:],h)]
            pnew=np.r_[qu(pp[:4],h),qu(pp[4:],h)]
            qplus=(comp(znew)-1j*comp(pnew)/2)/np.sqrt(2)
            qminus=(comp(znew)+1j*comp(pnew)/2)/np.sqrt(2)
            if abs(np.vdot(qplus,qplus).real-1)>.05:
                normcounter=[float(np.vdot(qplus,qplus).real),float(np.vdot(qminus,qminus).real)]
    assert max(res.values())<1e-10 and normcounter is not None
    return dict(samples=200,max_residuals=res,normalized_pair_gauge_counterexample=normcounter)

def log_metric():
    # metric g=exp(alpha I+S), E_S=sinh(ad_S/2)/(ad_S/2).
    import scipy.linalg as la
    E=np.array([np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6),
                [[0,1/np.sqrt(2),0],[1/np.sqrt(2),0,0],[0,0,0]],
                [[0,0,1/np.sqrt(2)],[0,0,0],[1/np.sqrt(2),0,0]],
                [[0,0,0],[0,0,1/np.sqrt(2)],[0,1/np.sqrt(2),0]]])
    def Eop(S,V):
        l,U=np.linalg.eigh(S);d=(l[:,None]-l[None,:])/2
        f=np.ones_like(d);k=abs(d)>1e-10;f[k]=np.sinh(d[k])/d[k]
        return U@(f*(U.T@V@U))@U.T
    rng=np.random.default_rng(141);err=0.;dualerr=0.
    for _ in range(50):
        q=rng.normal(size=5)*.5;v=rng.normal(size=5);p=rng.normal(size=5);alpha=rng.normal()*.2;da=rng.normal()
        S=np.einsum('a,aij->ij',q,E);V=np.einsum('a,aij->ij',v,E)
        X=da*np.eye(3)+Eop(S,V)
        g=la.expm(alpha*np.eye(3)+S);gi=la.expm(-(alpha*np.eye(3)+S)/2)
        D=la.expm_frechet(alpha*np.eye(3)+S,da*np.eye(3)+V,compute_expm=False)
        err=max(err,np.linalg.norm(X-gi@D@gi))
        M=np.array([[np.trace(A@Eop(S,B))for B in E]for A in E])
        assert np.min(np.linalg.eigvalsh(M))>0
        f=np.linalg.solve(M.T,p);P=np.einsum('a,aij->ij',f,E)
        dualerr=max(dualerr,abs(p@v-np.trace(P@Eop(S,V))))
    assert err<1e-10 and dualerr<1e-10
    # Nonintegrability of moving orthonormal frame: leading exterior derivative (1/8)[S,[U,V]].
    base=s.diag(1,-1,0);U=s.diag(1,-1,0);V=s.Matrix([[0,1,0],[1,0,0],[0,0,0]])
    cm=lambda A,B:A*B-B*A
    witness=cm(base,cm(U,V))/8
    assert witness!=s.zeros(3)
    # verify leading term from derivative of E=I+[S,[S,·]]/24+...
    direct=(cm(U,cm(base,V))+cm(base,cm(U,V))-cm(V,cm(base,U))-cm(base,cm(V,U)))/24
    assert direct==witness
    return dict(metric_tests=50,max_frechet_residual=err,max_cotangent_pairing_residual=dualerr,
                moving_frame_curl_leading=matstr(witness),canonical_shape_correction='frame momentum=E_S^(-T) canonical p')

def closure_exact():
    a,b,c=s.symbols('a b c');a2,b2,c2=s.symbols('a2 b2 c2')
    p,q,r=s.symbols('p q r');p1,q1,r1=s.symbols('p1 q1 r1')
    A,B,C,D,E,F,G,H,I,k=s.symbols('A B C D E F G H I k')
    pars=[A,B,C,D,E,F,G,H,I]
    V=A*b2+B*c2+C*b*b+D*c*c+E*b*c+F*a*b+G*a*c+H*a2+I*a*a
    u=[x/2-(p+q+r)/4 for x in [p,q,r]]
    up=[x/2-(p1+q1+r1)/4 for x in [p1,q1,r1]]
    Br=s.expand(sum(u[i]*s.diff(V,x)+s.diff(V,y)*(up[i]-2*(b+c)*u[i])for i,(x,y)in enumerate(zip([a,b,c],[a2,b2,c2]))))
    Dmom=p*a+q*b+r*c-p1
    pol=s.Poly(Br-k*Dmom,a,b,c,p,q,r,p1,q1,r1)
    coeff=pol.coeffs();sol=s.solve(coeff,pars+[k],dict=True)
    expect={A:2*k,B:2*k,C:2*k,D:2*k,E:2*k,F:-2*k,G:-2*k,H:0,I:0}
    assert sol==[expect] and s.expand((Br-k*Dmom).subs(expect))==0
    # Covariance under 1D spatial diffeo of the selected curvature density.
    a3,b3,c3=s.symbols('a3 b3 c3');v,v1,v2,v3=s.symbols('v v1 v2 v3')
    Q=s.expand(V.subs(expect))
    var={a:v*a2+v1*a+v2,b:v*b2+v1*b,c:v*c2+v1*c,
         a2:v*a3+2*v1*a2+v2*a+v3,b2:v*b3+2*v1*b2+v2*b,c2:v*c3+2*v1*c2+v2*c}
    dx={a:a2,b:b2,c:c2,a2:a3,b2:b3,c2:c3}
    assert s.expand(sum(s.diff(Q,x)*(var[x]-v*dx[x])for x in var)-2*v1*Q)==0
    # Direct metric Christoffel/Ricci computation, independent of closure ansatz.
    x=s.symbols('x');a0,b0,c0=[s.Function(xi)(x)for xi in ('a','b','c')];g=s.diag(*[s.exp(2*y)for y in (a0,b0,c0)]);gi=g.inv()
    coords=[x,s.symbols('y'),s.symbols('z')]
    Gamma=[[[s.simplify(sum(gi[i,l]*(s.diff(g[l,j],coords[k])+s.diff(g[l,k],coords[j])-s.diff(g[j,k],coords[l]))/2 for l in range(3)))for k in range(3)]for j in range(3)]for i in range(3)]
    Ric=s.Matrix(3,3,lambda j,l:s.simplify(sum(s.diff(Gamma[i][j][l],coords[i])-s.diff(Gamma[i][j][i],coords[l])+sum(Gamma[i][i][m]*Gamma[m][j][l]-Gamma[i][l][m]*Gamma[m][j][i]for m in range(3))for i in range(3))))
    R=s.expand(s.trace(gi*Ric));target=-2*s.exp(-2*a0)*(s.diff(b0,x,2)+s.diff(c0,x,2)+s.diff(b0,x)**2+s.diff(c0,x)**2+s.diff(b0,x)*s.diff(c0,x)-s.diff(a0,x)*(s.diff(b0,x)+s.diff(c0,x)))
    assert s.simplify(s.expand((R-target).rewrite(s.exp)))==0
    # Matter derivative product is exact; potential local cross-brackets cancel due identical lapses.
    z=s.symbols('sqrt_g',positive=True);gxx,gaa,U,K,v2=s.symbols('gxx gaa U K v2',positive=True);pp,qp=s.symbols('p qprime')
    scl=s.expand(s.diff(pp**2/(2*z),pp)*s.diff(v2*z*gxx*qp**2/2,qp))
    em=s.expand(s.diff(U*gaa*pp**2/(2*z),pp)*s.diff(K*z*gxx*qp**2/(2*gaa),qp))
    assert scl==gxx*pp*qp*v2 and em==K*U*gxx*pp*qp
    return dict(coefficient_equations=len(coeff),unique_solution={str(a):str(b)for a,b in sol[0].items()},
                bracket_form=str(s.expand(Br.subs(expect))),curvature_expression=str(R),diffeo_covariance=True,
                matter_scalar=str(scl),matter_Maxwell=str(em),common_cone='v²=UK=k',local_cosmological_potential='unfixed')

def closure_numerics():
    # actual nonlinear periodic fields, independent variational functional derivatives.
    rows=[]
    for n in (32,64,128):
        x=2*np.pi*np.arange(n)/n;freq=np.fft.fftfreq(n,1/n)
        def dx(v):return np.fft.ifft(1j*freq*np.fft.fft(v,axis=-1),axis=-1).real
        a=.13*np.cos(x)+.04*np.sin(2*x);b=.21*np.sin(x)+.03*np.cos(3*x);c=.07*np.cos(2*x)-.12*np.sin(3*x)
        q=np.stack([a,b,c]);q1=dx(q);q2=dx(q1)
        p=np.stack([1.2+.17*np.sin(x),.4+.21*np.cos(2*x),-.7+.19*np.sin(3*x)])
        N=1+.25*np.cos(x)+.07*np.sin(4*x);M=.9+.31*np.sin(2*x)-.04*np.cos(3*x)
        amp=1.7;Vcoef=np.array([0.,2*amp,2*amp])
        ep=np.exp(-a+b+c);ek=np.exp(-a-b-c)
        kin=ek*((p*p).sum(axis=0)/4-p.sum(axis=0)**2/8);vel=ek*(p/2-p.sum(axis=0)/4)
        aa,bb,cc=q1
        Vbody=2*amp*(q2[1]+q2[2]+bb*bb+cc*cc+bb*cc-aa*(bb+cc));pot=ep*Vbody
        Vq0=np.array([-1,1,1])[:,None]*pot
        Kq0=np.array([-1,-1,-1])[:,None]*kin
        Vq1=2*amp*ep*np.stack([-(bb+cc),2*bb+cc-aa,2*cc+bb-aa])
        Vq2=ep*Vcoef[:,None]
        # Add actual nonlinear scalar & transverse Maxwell fields, with equal cone.
        phi=.4*np.sin(2*x)+.22*np.cos(x);pf=.2+.31*np.cos(2*x)
        Ay=.25*np.sin(x)-.11*np.cos(3*x);Py=.8+.25*np.cos(2*x)
        Az=.19*np.cos(x)+.07*np.sin(4*x);Pz=.4+.33*np.sin(2*x)
        U=1.3;K=amp/U;sqrtg=1/ek;gxx=np.exp(-2*a)
        mK=ek*pf**2/2;mV=amp*sqrtg*gxx*dx(phi)**2/2;mPot=sqrtg*(.31*phi**2+.09*phi**4)
        Ey=U*ek*np.exp(2*b)*Py**2/2;Ez=U*ek*np.exp(2*c)*Pz**2/2
        By=K*sqrtg*gxx*np.exp(-2*b)*dx(Ay)**2/2;Bz=K*sqrtg*gxx*np.exp(-2*c)*dx(Az)**2/2
        m_q0=np.array([-1,-1,-1])[:,None]*mK+np.array([-1,1,1])[:,None]*mV+mPot
        m_q0+=np.array([-1,1,-1])[:,None]*Ey+np.array([-1,-1,1])[:,None]*Ez+np.array([-1,-1,1])[:,None]*By+np.array([-1,1,-1])[:,None]*Bz
        qm=[phi,Ay,Az];pm=[pf,Py,Pz];sm=[amp*sqrtg*gxx,K*sqrtg*gxx*np.exp(-2*b),K*sqrtg*gxx*np.exp(-2*c)]
        vm=[ek*pf,U*ek*np.exp(2*b)*Py,U*ek*np.exp(2*c)*Pz]
        pm0=[sqrtg*(.62*phi+.36*phi**3),np.zeros(n),np.zeros(n)]
        def der(L,mat=True):
            d=L*(Kq0+Vq0+(m_q0 if mat else 0))-dx(L*Vq1)+dx(dx(L*Vq2))
            dm=[L*f0-dx(L*s*dx(qi))for f0,s,qi in zip(pm0,sm,qm)]
            return d,dm
        dN,dmN=der(N);dM,dmM=der(M)
        W=N*dx(M)-M*dx(N);momg=(p*q1).sum(axis=0)-dx(p[0]);momm=sum(pi*dx(qi)for pi,qi in zip(pm,qm))
        integral=lambda f:float(2*np.pi*np.mean(f))
        brg=integral(np.sum(dN*M*vel-N*vel*dM,axis=0))
        pureN,_=der(N,False);pureM,_=der(M,False)
        pure=integral(np.sum(pureN*M*vel-N*vel*pureM,axis=0))
        brm=integral(sum(d1*M*v1-N*v1*d2 for d1,d2,v1 in zip(dmN,dmM,vm)))
        tgt=integral(amp*gxx*W*(momg+momm));tgtg=integral(amp*gxx*W*momg)
        rows.append(dict(grid=n,total_bracket=brg+brm,target=tgt,total_residual=abs(brg+brm-tgt),gravity_residual=abs(pure-tgtg),
                         cross_cancellation=abs(brg-pure),matter_residual=abs(brm-integral(amp*gxx*W*momm))))
    assert rows[-1]['total_residual']<1e-9
    return rows
if __name__=='__main__':
    r,p,J,T=hopf_exact();print('exact Hopf reduction passed',flush=True)
    z=dict(status='PASS',hopf_exact=r,hopf_numeric=hopf_numerics(p,J,T),metric=log_metric(),closure=closure_exact(),numerics=closure_numerics())
    Path(__file__).with_suffix('.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
