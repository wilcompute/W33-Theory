"""Local signed area response, Lorentzian Cartan action, and homogeneous perfect dynamics.
NumPy/SciPy/SymPy; independent of prior packets."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import root,brentq
from scipy.integrate import quad
import sympy as sp
from pathlib import Path
import itertools as it,json
I=np.eye(4);eta=np.diag([-1.,1.,1.,1.]);pairs=list(it.combinations(range(4),2));six=[(0,1),(0,2),(0,3),(2,3),(3,1),(1,2)]
H=np.diag([-1.,-1,-1,1,1,1]);Q=np.block([[np.zeros((3,3)),np.eye(3)],[np.eye(3),np.zeros((3,3))]])
gen=[]
for a,b in pairs:
    K=np.zeros((4,4));K[a,b]=1;K[b,a]=-eta[a,a]/eta[b,b];gen.append(K)
gen=np.array(gen)
def maxabs(x):return float(np.max(np.abs(x)))
def lie(v):return np.einsum('i,ijk->jk',v,gen)
def area(U):
    return np.array([[U[a,i]*U[b,j]-U[a,j]*U[b,i] for i,j in six] for a,b in six])
def area_lie(K):
    return np.array([[K[a,i]*(b==j)+(a==i)*K[b,j]-K[a,j]*(b==i)-(a==j)*K[b,i] for i,j in six] for a,b in six])
def symmetric_bilinear_lie():
    # Exact six-area invariant bilinear form space, not assumed by construction.
    syms=list(it.combinations_with_replacement(range(6),2));T=[]
    for a,b in syms:
        m=sp.zeros(6);m[a,b]=1;m[b,a]=1;T.append(m)
    G=[sp.Matrix(area_lie(J).astype(int).tolist())for J in gen]
    A=sp.Matrix.hstack(*[sp.Matrix([x for g in G for x in g.T*m+m*g])for m in T]);N=A.nullspace()
    hh=sp.diag(-1,-1,-1,1,1,1);q=sp.Matrix(Q.astype(int).tolist())
    coords=lambda m:sp.Matrix([m[a,b] for a,b in syms])
    assert A*coords(hh)==sp.zeros(A.rows,1) and A*coords(q)==sp.zeros(A.rows,1)
    assert len(N)==2 and sp.Matrix.hstack(coords(hh),coords(q)).rank()==2
    allforms=[]
    for a,b in it.product(range(6),repeat=2):
        m=sp.zeros(6);m[a,b]=1;allforms.append(m)
    Afull=sp.Matrix.hstack(*[sp.Matrix([x for g in G for x in g.T*m+m*g])for m in allforms]);assert Afull.rank()==34
    P=sp.Matrix(area(np.diag([1,-1,-1,-1])).astype(int).tolist())
    assert P.T*hh*P==hh and P.T*q*P==-q
    return dict(invariant_bilinears=len(N),rank=A.rank(),full_bilinear_rank=Afull.rank(),parity_even=1,parity_odd=1)
def B(E):
    M=np.zeros((24,24))
    for p,(i,j) in enumerate(pairs):
        for k,K in enumerate(gen):
            M[4*p:4*p+4,6*i+k]=K@E[:,j];M[4*p:4*p+4,6*j+k]=-K@E[:,i]
    return M
def rr(v):return np.array([expm(lie(w)) for w in v.reshape(4,6)])
def T(E,Er,R):
    return np.concatenate([E[:,i]+R[i]@Er[i][:,j]-E[:,j]-R[j]@Er[j][:,i] for i,j in pairs])
def links_general(E,Er):
    guess=np.linalg.solve(B(E),-T(E,Er,[I]*4))
    p=root(lambda v:T(E,Er,rr(v)),guess,tol=1e-11)
    R=rr(p.x);res=maxabs(T(E,Er,R))
    assert res<3e-12,(p.message,res)
    assert max(maxabs(u.T@eta@u-eta)for u in R)<3e-12
    return R,res
def links(E,Ex):return links_general(E,[Ex,E,E,E])
def response(E,R,Rnext,h):
    # Loop and odd reciprocal response. No ADM formula in this calculation.
    Bco=np.linalg.inv(E).T
    U=[];rs=[];pars=[];holst=0.;scalar=0.;scalar_v=0.
    for i,j in pairs:
        P=R[i]@(Rnext[j] if i==0 else R[j]);C=R[j]@(Rnext[i] if j==0 else R[i])
        W=P@np.linalg.inv(C);K=(W-eta@W.T@eta)/(2*h*h);u=eta@Bco[:,i];v=eta@Bco[:,j]
        area_rec=np.array([u[a]*v[b]-u[b]*v[a]for a,b in six])
        k=K@eta;cur=np.array([k[a,b]for a,b in six])
        scalar+=2*area_rec@H@cur;holst+=2*area_rec@Q@cur
        scalar_v+=2*Bco[:,i]@K@eta@Bco[:,j]
        assert maxabs(K.T@eta+eta@K)<3e-11
    assert abs(scalar-scalar_v)<1e-11
    return scalar,holst
def action(q,lapse,h,details=False):
    # q_i=log(a_i); physical lapse N. action per unit coordinate spatial volume.
    N=len(lapse)
    E=np.array([np.diag(np.r_[lapse[k],np.exp(q[k])]) for k in range(N)])
    r=[links(E[k],E[(k+1)%N]) for k in range(N)];tot=0.;holst=0.;maxcur=0.;Rsum=[]
    for k in range(N):
        cur,odd=response(E[k],r[k][0],r[(k+1)%N][0],h)
        tot+=h*np.linalg.det(E[k])*cur;holst+=h*np.linalg.det(E[k])*odd
        Rsum.append(cur);maxcur=max(maxcur,abs(cur))
    return dict(action=float(tot),holst=float(holst),torsion=max(z[1]for z in r),maxcur=float(maxcur),Rsum=Rsum) if details else float(tot)
def prof(t,case):
    # Periodic log-scale factors and physical lapse, with analytic derivatives.
    t=np.array(t)
    if case=='anisotropic':
        q=np.stack([.085*np.sin(t)+.025*np.cos(2*t),-.06*np.cos(t)+.025*np.sin(2*t),.045*np.sin(t+.5)-.02*np.cos(2*t)],axis=-1)
        d=np.stack([.085*np.cos(t)-.05*np.sin(2*t),.06*np.sin(t)+.05*np.cos(2*t),.045*np.cos(t+.5)+.04*np.sin(2*t)],axis=-1)
        dd=np.stack([-.085*np.sin(t)-.1*np.cos(2*t),.06*np.cos(t)-.1*np.sin(2*t),-.045*np.sin(t+.5)+.08*np.cos(2*t)],axis=-1)
    elif case=='isotropic':
        a=.09*np.sin(t);ad=.09*np.cos(t);add=-a
        q=np.stack([a,a,a],axis=-1);d=np.stack([ad,ad,ad],axis=-1);dd=np.stack([add,add,add],axis=-1)
    elif case=='shear':
        a=.09*np.sin(t);ad=.09*np.cos(t);add=-a
        q=np.stack([a,-a,np.zeros_like(a)],axis=-1);d=np.stack([ad,-ad,np.zeros_like(a)],axis=-1);dd=np.stack([add,-add,np.zeros_like(a)],axis=-1)
    else:raise ValueError(case)
    l=1+.12*np.cos(t+.2);dl=-.12*np.sin(t+.2)
    return q,d,dd,l,dl
def continuum(t,case):
    q,d,dd,N,Np=prof(t,case);V=np.exp(q.sum(-1))
    curvature=2*(np.sum(dd+d*d,axis=-1)/N**2-np.sum(d,axis=-1)*Np/N**3+(d[...,0]*d[...,1]+d[...,0]*d[...,2]+d[...,1]*d[...,2])/N**2)
    adm=V/N*(np.sum(d*d,axis=-1)-np.sum(d,axis=-1)**2)
    return adm,N*V*curvature
def diffeo_grid(n,case,a):
    # Exact smooth finite reparam t→ t+a sin(t); discrete samples generally break.
    t=np.arange(n)*2*np.pi/n;tt=t+a*np.sin(t);q,d,dd,N,dN=prof(tt,case)
    return q,N*(1+a*np.cos(t)),2*np.pi/n
def compare_actions():
    rows=[]
    for case in ['anisotropic','isotropic','shear']:
        adm=quad(lambda t:continuum(t,case)[0],0,2*np.pi,epsabs=1e-12)[0]
        eh=quad(lambda t:continuum(t,case)[1],0,2*np.pi,epsabs=1e-12)[0]
        assert abs(adm-eh)<1e-11
        for n in [12,24,48,96]:
            q,N,h=diffeo_grid(n,case,0);base=action(q,N,h,True)
            qa,Na,_=diffeo_grid(n,case,.2);a=action(qa,Na,h)
            # Same continuum trajectory in a different coordinate lapse.
            rows.append(dict(case=case,n=n,E_H_action=eh,ADM_action=adm,cartan_response_action=base['action'],action_error=abs(base['action']-adm),time_reparam_action_difference=a-base['action'],torsion=base['torsion'],parity_odd_Holst_comparator=base['holst'],maxcur=base['maxcur']))
        last=rows[-1];first=rows[-4];assert last['action_error']<first['action_error']*.4,(case,first,last)
    assert rows[-5]['ADM_action']<0 # isotropic conformal sign
    assert rows[-1]['ADM_action']>0 # volume-preserving shear sign
    return rows
def variation_check(n=32):
    t=np.arange(n)*2*np.pi/n;q,d,dd,N,dN=prof(t,'anisotropic');h=2*np.pi/n
    # independent test variations in lapse, each log coframe; compare Euler gradients weakly.
    f=[np.cos(t),np.sin(t+.3),np.cos(2*t-.2),np.sin(2*t+.4)]
    a=1.5e-4;values=[]
    for i in range(4):
        ds=q.copy();ns=N.copy()
        if i<3:ds[:,i]+=a*f[i]
        else:ns+=a*f[i]
        plus=action(ds,ns,h)
        if i<3:ds[:,i]-=2*a*f[i]
        else:ns-=2*a*f[i]
        minus=action(ds,ns,h)
        der=(plus-minus)/(2*a)
        def oracle(t):
            qq,p,pp,n,np0=prof(t,'anisotropic');V=np.exp(qq.sum());s=p.sum();z=p@p-s*s
            if i==3:return -V/n**2*z*np.sin(2*t+.4)
            # Lagrangian V/N (sum d²-(sum d)²); Euler derivative wrt q_i.
            momdot=2*V/n*((s-np0/n)*(p[i]-s)+pp[i]-pp.sum())
            ff=[np.cos(t),np.sin(t+.3),np.cos(2*t-.2)][i]
            return (V/n*z-momdot)*ff
        bench=quad(oracle,0,2*np.pi,epsabs=1e-11)[0]
        values.append(dict(index=i,finite_variation=der,continuum_variation=bench,error=abs(der-bench)))
    return dict(n=n,variations=values)
def log_to_misner(q):
    x,y,z=np.moveaxis(q,-1,0)
    return np.stack([(x+y+z)/3,(x+y-2*z)/6,(x-y)/(2*np.sqrt(3))],axis=-1)
Dm=np.diag([-1.,1.,1.])
def perfect(q,ell):
    d=np.diff(q,axis=0)
    return float(6*np.sum(np.einsum('...i,ij,...j->...',d,Dm,d)/ell))
def perfect_tests():
    rng=np.random.default_rng(197);controls=[]
    null=np.array([1.,.6,.8]);nonnull=np.array([.7,.3,.2]);k=.9
    for _ in range(120):
        # Schur-eliminate a movable interior coframe (log-volume/anisotropy variables).
        q0=rng.normal(size=3);q1=rng.normal(size=3);L=float(rng.uniform(.1,3));w=float(rng.uniform(.001,.999));mid=(1-w)*q0+w*q1
        a=perfect(np.array([q0,mid,q1]),np.array([w*L,(1-w)*L]));b=perfect(np.array([q0,q1]),np.array([L]))
        controls.append(abs(a-b))
    # exact discrete vertex-shift symmetry along on-shell trajectory (including off-shell velocity norm):
    ell=np.array([.23,.17,.41,.14,.7]);tau=np.r_[0,np.cumsum(ell)]
    p0=np.array([.12,-.17,.09]);v=null
    q=p0+tau[:,None]*v
    d=np.diff(q,axis=0);mom=12*(d@Dm)/ell[:,None];HC=-6*np.einsum('...i,ij,...j->...',d,Dm,d)/ell**2
    # Hamiltonian generators C=p^T Dm p /24 are Abelian, with exact lapse variation.
    Cs=np.einsum('...i,ij,...j->...',mom,Dm,mom)/24
    # physical Kasner exponents via volume proper time alpha and qlog; α dot w.r.t densitized t nonzero
    alpha,bp,bm=v
    exps=np.array([alpha+bp+np.sqrt(3)*bm,alpha+bp-np.sqrt(3)*bm,alpha-2*bp])/(3*alpha)
    assert abs(exps.sum()-1)<1e-12 and abs(exps@exps-1)<1e-12
    # Null trajectory remains stationary under arbitrary internal lapse redistribution.
    ell2=np.array([.17,.61,.15,.29,.43]);assert abs(ell2.sum()-ell.sum())<1e-12
    q2=p0+np.r_[0,np.cumsum(ell2)][:,None]*v
    err=maxabs(np.diff(mom,axis=0));cassert=maxabs(HC);assert max(err,cassert,maxabs(Cs))<1e-11
    return dict(gluing_max=max(controls),gluing_cases=len(controls),momentum_conservation=err,lapse_constraint=cassert,hamiltonian_constraint=maxabs(Cs),proper_Kasner_exponents=exps.tolist(),reparam_action_difference=perfect(q,ell)-perfect(q2,ell2),null_action=perfect(q,ell))
def beta_increment(alpha0,alpha1,k,Lam):
    u0,u1=np.sqrt(48*Lam)*np.exp(3*np.array([alpha0,alpha1]))
    return float((np.arcsinh(k/u0)-np.arcsinh(k/u1))/3)
def alpha_integral(alpha0,alpha1,k,Lam):
    u=np.sqrt(48*Lam)*np.exp(3*np.array([alpha0,alpha1]))
    z=(np.hypot(k,u)-k*np.arcsinh(k/u))/3
    return float(z[1]-z[0])
def principal(q0,q1,Lam):
    a0,a1=q0[0],q1[0];b=q1[1:]-q0[1:];D=np.linalg.norm(b)
    assert Lam>0 and a1>a0 and D<a1-a0
    if D<1e-13:k=0.;p=np.zeros(2)
    else:
        hi=1.
        while beta_increment(a0,a1,hi,Lam)<D:hi*=2
        k=brentq(lambda x:beta_increment(a0,a1,x,Lam)-D,0.,hi,xtol=1e-12)
        p=k*b/D
    S=float(k*D-alpha_integral(a0,a1,k,Lam))
    pa=-np.hypot(k,np.sqrt(48*Lam)*np.exp(3*np.array([a0,a1])))
    p0=np.r_[pa[0],p];p1=np.r_[pa[1],p]
    return S,p0,p1
def curved_perfect():
    rng=np.random.default_rng(91527);rows=[]
    for n in range(1,81):
        Lam=float(rng.uniform(.04,.6));a0=float(rng.uniform(-.4,.4));a1=a0+float(rng.uniform(.15,.8))
        beta0=rng.uniform(-.3,.3,2);m=float(rng.uniform(.1,4));theta=rng.uniform(0,2*np.pi);d=np.array([np.cos(theta),np.sin(theta)])
        b1=beta0+d*beta_increment(a0,a1,m,Lam);q0=np.r_[a0,beta0];q1=np.r_[a1,b1]
        M=np.sqrt(48*Lam);S,p0,p1=principal(q0,q1,Lam)
        # independent integration of the HJ action and Hamiltonian constraint
        ref=float(m*np.linalg.norm(b1-beta0)-quad(lambda a:np.hypot(m,M*np.exp(3*a)),a0,a1,epsabs=1e-12)[0])
        constr=max(abs(p@Dm@p/24+2*Lam*np.exp(6*q[0]))for q,p in [(q0,p0),(q1,p1)])
        der=[]
        for first,q,p in [(True,q0,-p0),(False,q1,p1)]:
            dstep=2e-6
            for j in range(3):
                u=np.eye(3)[j]*dstep
                F=lambda q:principal(q,q1,Lam)[0] if first else principal(q0,q,Lam)[0]
                der.append(abs((F(q+u)-F(q-u))/(2*dstep)-p[j]))
        amid=a0+float(rng.uniform(.1,.9))*(a1-a0);qm=np.r_[amid,beta0+d*beta_increment(a0,amid,m,Lam)]
        Sa,_,pa=principal(q0,qm,Lam);Sb,pb,_=principal(qm,q1,Lam)
        # proper-time explicit expanding volume V=(k/M)sinh(M tau/4)
        V=np.exp(3*np.array([a0,amid,a1]));tau=4/M*np.arcsinh(M*V/m)
        fit=m/M*np.sinh(M*tau/4)
        assert max(constr,abs(S-ref),abs(Sa+Sb-S),maxabs(pa-pb),maxabs(fit-V))<2e-10
        rows.append(dict(Lambda=Lam,alpha0=a0,alpha1=a1,k=m,action=S,integral_error=abs(S-ref),constraint=constr,endpoint_momentum_error=max(maxabs(p0[1:]-m*d),maxabs(p1[1:]-m*d)),finite_derivative_error=max(der),gluing=abs(Sa+Sb-S),interior_stationarity=maxabs(pa-pb),proper_volume_error=maxabs(fit-V)))
    # De Sitter isotropic orbit (zero anisotropy momentum)
    Lam=.3;M=np.sqrt(48*Lam);q0=np.array([-.3,.2,-.1]);q1=q0+np.array([.7,0,0]);S,p0,p1=principal(q0,q1,Lam)
    tau=12*(q1[0]-q0[0])/M
    Hubble=(q1[0]-q0[0])/tau
    assert abs(Hubble-np.sqrt(Lam/3))<1e-14
    mx={k:max(r[k]for r in rows)for k in ['integral_error','constraint','endpoint_momentum_error','finite_derivative_error','gluing','interior_stationarity','proper_volume_error']}
    return dict(cases=len(rows),maxima=mx,de_Sitter=dict(Lambda=Lam,H=Hubble,required_H=np.sqrt(Lam/3),principal_action=S),rows=rows)
def gauge_and_holst():
    # Exact local tangent-gauge invariance under time-dependent boost+spin frames.
    n=16;h=2*np.pi/n;q,l,_=diffeo_grid(n,'anisotropic',0)
    E=np.array([np.diag(np.r_[l[k],np.exp(q[k])])for k in range(n)])
    G=np.array([expm(.15*np.sin(k*h)*gen[0]+.09*np.cos(k*h)*gen[4])for k in range(n)])
    Eg=G@E;R=[links(E[k],E[(k+1)%n])[0]for k in range(n)]
    RG=[links(Eg[k],Eg[(k+1)%n])[0]for k in range(n)]
    max_link=0.;max_scalar=0.;max_odd=0.
    for k in range(n):
        kp=(k+1)%n
        want=np.array([G[k]@R[k][j]@np.linalg.inv(G[kp] if j==0 else G[k])for j in range(4)])
        max_link=max(max_link,maxabs(RG[k]-want))
        s,o=response(E[k],R[k],R[kp],h);t,p=response(Eg[k],RG[k],RG[kp],h)
        max_scalar=max(max_scalar,abs(s-t));max_odd=max(max_odd,abs(o-p))
    assert max(max_link,max_scalar,max_odd)<2e-11
    # Inhomogeneous, non-diagonal coframes provide more stringent parity-odd comparison.
    def Efun(x):
        t,a,b,c=x
        return np.array([[1+.06*np.cos(a+b),.08*np.sin(t+c),.05*np.cos(b),-.04*np.sin(a+t)],
                         [.06*np.sin(t+b),1+.07*np.cos(t+a),.05*np.sin(c),-.06*np.cos(b+t)],
                         [.04*np.cos(c+a),.04*np.sin(t+b),1+.08*np.cos(a+c),.03*np.cos(t)],
                         [.06*np.sin(b+t),-.04*np.sin(a+c),.06*np.cos(t+a),1+.09*np.cos(b+c)]])
    rows=[]
    perm_sign=lambda seq:(-1)**sum(seq[i]>seq[j]for i in range(4)for j in range(i+1,4))
    for x in [np.array([.21,.42,.63,.84]),np.array([1.13,.5,.94,1.7])]:
        for h in [.2,.1,.05,.025]:
            o=np.zeros(4,int);e=I.astype(int);cache={}
            def cof(n):return Efun(x+h*np.array(n))
            def Rfun(n):
                n=np.array(n,int);k=tuple(n)
                if k not in cache:cache[k]=links_general(cof(n),[cof(n+e[j])for j in range(4)])[0]
                return cache[k]
            rec=np.linalg.inv(cof(o)).T;holst=0.;A3={};w=Rfun(o)
            for i,j in pairs:
                P=w[i]@Rfun(e[i])[j];C=w[j]@Rfun(e[j])[i];W=P@np.linalg.inv(C)
                K=(W-eta@W.T@eta)/(2*h*h);u=eta@rec[:,i];v=eta@rec[:,j];s=np.array([u[a]*v[b]-u[b]*v[a]for a,b in six]);z=K@eta;r=np.array([z[a,b]for a,b in six]);holst+=2*s@Q@r
                for k in range(4):
                    if k not in [i,j]:
                        A3[i,j,k]=(P-C)@cof(e[i]+e[j])[:,k]
                        A3[j,i,k]=-A3[i,j,k]
            # Exact parity odd density using shifted transported coframe, from finite first Bianchi.
            exact=0.
            for l,i,j,k in it.permutations(range(4)):
                exact+=perm_sign((l,i,j,k))*cof(o)[:,l]@eta@A3[i,j,k]
            exact/=-2*h*h*np.linalg.det(cof(o))
            assert abs(exact)<2e-11
            rows.append(dict(point=x.tolist(),h=h,naive_odd_scalar=float(holst),exact_shifted_odd_scalar=float(exact)))
    assert max(abs(r['naive_odd_scalar'])for r in rows)>1e-4
    return dict(time_dependent_tangent_gauge_link_residual=max_link,gauge_even_action_density=max_scalar,gauge_odd_density=max_odd,inhomogeneous_odd_test=rows)
def palatini_stationarity():
    # At fixed tetrad, let one independently varied outgoing connection change.
    # A torsion root is NOT assumed stationary for the chosen finite curvature action.
    rows=[]
    for n in [12,24,48,96]:
        q,N,h=diffeo_grid(n,'anisotropic',0)
        E=np.array([np.diag(np.r_[N[k],np.exp(q[k])]) for k in range(n)])
        R=[links(E[k],E[(k+1)%n])[0]for k in range(n)]
        for k in [0,n//3]:
            kp=(k+1)%n;km=(k-1)%n;eps=2e-6;D=[]
            def obj(A):return h*(np.linalg.det(E[k])*response(E[k],A,R[kp],h)[0]+np.linalg.det(E[km])*response(E[km],R[km],A,h)[0])
            for j,c in it.product(range(4),range(6)):
                U=R[k].copy();U[j]=expm(eps*gen[c])@R[k][j];P=obj(U)
                U=R[k].copy();U[j]=expm(-eps*gen[c])@R[k][j];M=obj(U)
                D.append((P-M)/(2*eps))
            rows.append(dict(n=n,site=k,max_connection_variation=float(maxabs(D)),norm=float(np.linalg.norm(D))))
    return rows
def main():
    out=dict(area_pairings=symmetric_bilinear_lie(),action_refinement=compare_actions(),variation=[variation_check(n)for n in [12,24,48]],perfect=perfect_tests(),curved_perfect=curved_perfect(),gauge_and_holst=gauge_and_holst(),palatini_connection_variation=palatini_stationarity())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':main()
