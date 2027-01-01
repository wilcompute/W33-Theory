"""Full 3D continuum HDA, exact metric-jet quotient, finite spectral and charged controls."""
import math,itertools as it,json
from pathlib import Path
import numpy as np
import sympy as s

def jet_certificate():
    # Normal-coordinate second metric jets h_ij,kl, and cubic coordinate gauge.
    pairs=list(it.combinations_with_replacement(range(3),2))
    triples=list(it.combinations_with_replacement(range(3),3))
    jets=[(i,j,k,l)for i,j in pairs for k,l in pairs]
    co=[(i,j,k,l)for i in range(3)for j,k,l in triples]
    ji={x:k for k,x in enumerate(jets)};ci={x:k for k,x in enumerate(co)}
    G=s.zeros(36,30)
    for r,(i,j,k,l) in enumerate(jets):
        G[r,ci[(i,*sorted((j,k,l)))]]+=1
        G[r,ci[(j,*sorted((i,k,l)))]]+=1
    Ric2=s.zeros(6,36)
    def index(i,j,k,l):return ji[(*sorted((i,j)),*sorted((k,l)))]
    # 2 Ric_ij = sum_k (h_kj,ki+h_ki,kj-h_ij,kk-h_kk,ij).
    for a,(i,j) in enumerate(pairs):
        for k in range(3):
            for tup,sg in [((k,j,k,i),1),((k,i,k,j),1),((i,j,k,k),-1),((k,k,i,j),-1)]:
                Ric2[a,index(*tup)]+=sg
    assert G.rank()==30 and Ric2.rank()==6 and Ric2*G==s.zeros(6,30)
    # O(3) invariants in the symmetric Ricci quotient: signed coordinate permutations sufficient.
    F=s.symbols('f0:6');R=s.Matrix([[F[pairs.index(tuple(sorted((i,j))))]for j in range(3)]for i in range(3)])
    variables=s.symbols('a0:6');func=sum(a*b for a,b in zip(variables,F));coeq=[]
    for p in it.permutations(range(3)):
        for signs in it.product((-1,1),repeat=3):
            P=s.Matrix(3,3,lambda i,j:signs[i]*int(j==p[i]));R2=P*R*P.T
            ff=sum(variables[k]*R2[i,j]for k,(i,j) in enumerate(pairs))
            coeq+=s.Poly(ff-func,*F).coeffs()
    sol=s.solve(coeq,list(variables),dict=True);assert sol==[{variables[0]:variables[5],variables[1]:0,variables[2]:0,variables[3]:variables[5],variables[4]:0}]
    return dict(jet_dim=36,cubic_gauge_dim=30,cubic_rank=30,Ricci_rank=6,exact_annihilation=True,
                quotient='symmetric Ricci tensor',O3_controls=48,unique_linear_scalar='Ricci trace',
                trace_representative=[int(x)for x in (s.Matrix([[1,0,0,1,0,1]])*Ric2)])

def symbolic_core():
    # arbitrary d contraction trace obstruction, derived in an orthonormal frame.
    d,b=s.symbols('d beta',real=True)
    # Contract (pi - beta pi_trace I) with Hessian(N)-I trace(Hessian).
    coeff=s.simplify(-b-(1-d*b))
    assert coeff==(d-1)*b-1 or s.simplify(coeff-((d-1)*b-1))==0
    # Independent 3D symbolic symmetric momentum and Hessian test.
    p=s.symbols('p0:6');h=s.symbols('h0:6');pairs=list(it.combinations_with_replacement(range(3),2))
    mat=lambda x:s.Matrix([[x[pairs.index(tuple(sorted((i,j))))]for j in range(3)]for i in range(3)])
    P,H=mat(p),mat(h);L=s.expand(s.trace((P-b*s.trace(P)*s.eye(3))*(H-s.trace(H)*s.eye(3))))
    target=s.trace(P*H)+(2*b-1)*s.trace(P)*s.trace(H)
    assert s.expand(L-target)==0
    # full normal-coordinate curvature covariance proof above, no coordinate-dependent terms survive.
    return dict(d_trace_gradient=str(s.expand(coeff)),d3_unique_beta='1/2',c1R_potential='-k sqrt(g) R',
                H_H='D[k g^{-1}(N dM-M dN)]',other_beta_extra='-2 k[(d-1)beta-1] integral W_i g^{ij} nabla_j pi',
                Maxwell='D_cov[U K g^{-1}W]=D_diff[U K g^{-1}W]+Gauss[A·(U K g^-1 W)]',
                common_cone='scalar v²=U K=k',cosmological='unfixed local density')

def dx(A,k):
    n=A.shape[k];ff=np.fft.fftfreq(n,1/n)
    # odd grids preferred; on even n, derivative of Nyquist mode set zero to keep real skew adjoint.
    if n%2==0:ff[n//2]=0.
    shape=[1]*A.ndim;shape[k]=n
    return np.fft.ifft(1j*ff.reshape(shape)*np.fft.fft(A,axis=k),axis=k).real

def gradient(g):return np.stack([dx(g,k) for k in range(3)],axis=-1)

def metric_geometry(g):
    inv=np.linalg.inv(g);vol=np.sqrt(np.linalg.det(g));dg=gradient(g)
    B=np.empty(g.shape[:-2]+(3,3,3))
    for a,j,k in it.product(range(3),repeat=3):B[...,a,j,k]=dg[...,a,k,j]+dg[...,a,j,k]-dg[...,j,k,a]
    G=.5*np.einsum('...ia,...ajk->...ijk',inv,B)
    Ric=np.zeros(g.shape)
    for j,k in it.product(range(3),repeat=2):
        for i in range(3):
            Ric[...,j,k]+=dx(G[...,i,j,k],i)-dx(G[...,i,j,i],k)
            for a in range(3):Ric[...,j,k]+=G[...,i,i,a]*G[...,a,j,k]-G[...,i,k,a]*G[...,a,j,i]
    R=np.einsum('...ij,...ij->...',inv,Ric)
    return inv,vol,B,G,Ric,R
def tangent_R(g,v,data):
    inv,vol,B,G,Ric,R=data
    di=-inv@v@inv;dv=vol*.5*np.einsum('...ij,...ij->...',inv,v)
    dg=gradient(v);B1=np.empty(B.shape)
    for a,j,k in it.product(range(3),repeat=3):B1[...,a,j,k]=dg[...,a,k,j]+dg[...,a,j,k]-dg[...,j,k,a]
    G1=.5*(np.einsum('...ia,...ajk->...ijk',di,B)+np.einsum('...ia,...ajk->...ijk',inv,B1))
    Ric1=np.zeros(g.shape)
    for j,k in it.product(range(3),repeat=2):
        for i in range(3):
            Ric1[...,j,k]+=dx(G1[...,i,j,k],i)-dx(G1[...,i,j,i],k)
            for a in range(3):
                Ric1[...,j,k]+=G1[...,i,i,a]*G[...,a,j,k]+G[...,i,i,a]*G1[...,a,j,k]-G1[...,i,k,a]*G[...,a,j,i]-G[...,i,k,a]*G1[...,a,j,i]
    R1=np.einsum('...ij,...ij->...',di,Ric)+np.einsum('...ij,...ij->...',inv,Ric1)
    return dv*R+vol*R1
def hess(N,G):
    grad=np.stack([dx(N,i)for i in range(3)],axis=-1)
    Hess=np.stack([np.stack([dx(grad[...,j],i)for j in range(3)],axis=-1)for i in range(3)],axis=-2)
    return grad,Hess-np.einsum('...kij,...k->...ij',G,grad)
def curl(v):
    out=np.stack([dx(v[...,2],1)-dx(v[...,1],2),dx(v[...,0],2)-dx(v[...,2],0),dx(v[...,1],0)-dx(v[...,0],1)],axis=-1)
    return out
def fields(n,rough=False):
    x,y,z=np.meshgrid(*[2*np.pi*np.arange(n)/n]*3,indexing='ij')
    m=(n-1)//2 if rough else 1
    g=np.zeros(x.shape+(3,3))
    g[...,0,0]=1.2+.14*np.cos(m*x)+.07*np.sin(y+z)
    g[...,1,1]=.95+.18*np.sin(m*y+x)+.05*np.cos(2*z)
    g[...,2,2]=1.1+.12*np.cos(m*z+y)+.06*np.sin(2*x+y)
    g[...,0,1]=g[...,1,0]=.13*np.sin(m*x+y)+.03*np.cos(z)
    g[...,0,2]=g[...,2,0]=.11*np.cos(m*y+z)+.03*np.sin(x+y)
    g[...,1,2]=g[...,2,1]=.08*np.sin(m*z+x)+.05*np.cos(y-z)
    p=np.zeros(g.shape)
    p[...,0,0]=.75+.13*np.sin(x+y);p[...,1,1]=-.45+.16*np.cos(y+z)
    p[...,2,2]=.31+.17*np.sin(z+x);p[...,0,1]=p[...,1,0]=.14*np.cos(x-z)
    p[...,0,2]=p[...,2,0]=.19*np.sin(y+x);p[...,1,2]=p[...,2,1]=.21*np.cos(z+y)
    N=1+.27*np.sin(x+z)+.12*np.cos(y+2*z)+.06*np.sin(m*x)
    M=.9+.32*np.cos(y+x)-.19*np.sin(z+2*x)+.09*np.cos(m*y)
    return g,p,N,M,x,y,z

def full_numeric(n,beta=.5,rough=False,gauss=True,include_matter=True):
    k=1.7;U=1.3;K=k/U
    g,p,N,M,x,y,z=fields(n,rough);data=metric_geometry(g);inv,vol,B,G,Ric,R=data
    integ=lambda A:float((2*np.pi)**3*np.mean(A))
    gradN,hn=hess(N,G);gradM,hm=hess(M,G);W=N[...,None]*gradM-M[...,None]*gradN
    shift=np.einsum('...ij,...j->...i',inv,W)
    pi=np.einsum('...ij,...ij->...',g,p);pl=g@p@g
    vel=2*(pl-beta*pi[...,None,None]*g)/vol[...,None,None]
    Kval=(np.einsum('...ij,...ij->...',pl,p)-beta*pi*pi)/vol
    kg=(2*p@g@p-2*beta*pi[...,None,None]*p)/vol[...,None,None]-.5*Kval[...,None,None]*inv
    Ricup=inv@Ric@inv
    vg0=-k*vol[...,None,None]*(.5*inv*R[...,None,None]-Ricup)
    def dV(L,h):
        hup=inv@h@inv;ht=np.einsum('...ij,...ij->...',inv,h)
        return L[...,None,None]*vg0-k*vol[...,None,None]*(hup-inv*ht[...,None,None])
    vn=dV(N,hn);vm=dV(M,hm)
    dN=N[...,None,None]*kg+vn;dM=M[...,None,None]*kg+vm
    ctr=lambda a,b:np.einsum('...ij,...ij->...',a,b)
    bracket_grav=integ(ctr(dN,M[...,None,None]*vel)-ctr(dM,N[...,None,None]*vel))
    # D_i=-2g_ij(∂k pi^jk + Γ^j_kl pi^kl) for density weight1.
    div=np.stack([sum(dx(p[...,j,l],l)for l in range(3))for j in range(3)],axis=-1)+np.einsum('...jkl,...kl->...j',G,p)
    DG=-2*np.einsum('...ij,...j->...i',g,div)
    target_grav=k*integ(np.einsum('...i,...i->...',DG,shift))
    trgrad=np.stack([dx(pi,i)-pi*sum(G[...,j,j,i]for j in range(3))for i in range(3)],axis=-1)
    trace_ob=-2*k*(2*beta-1)*integ(np.einsum('...i,...i->...',shift,trgrad))
    # Exact finite discrete tangent variation cross bracket of the sampled curvature functional.
    V_Ndot_M=-k*integ(N*tangent_R(g,M[...,None,None]*vel,data))
    V_Mdot_N=-k*integ(M*tangent_R(g,N[...,None,None]*vel,data))
    disc=V_Ndot_M-V_Mdot_N
    # independent central differences, five-point derivative of actual sampled R functional.
    def vh(gg,L):
        md=metric_geometry(gg);return -k*integ(L*md[1]*md[5])
    def dfd(v,L):
        e=1e-4/(max(1.,np.max(abs(v))))
        return (-vh(g+2*e*v,L)+8*vh(g+e*v,L)-8*vh(g-e*v,L)+vh(g-2*e*v,L))/(12*e)
    # independent direct finite-difference only at small n to limit runtime
    fd=None
    if n==9 and not rough and beta==.5:fd=dfd(M[...,None,None]*vel,N)-dfd(N[...,None,None]*vel,M)
    res=dict(n=n,beta=beta,rough=rough,min_metric_eigen=float(np.min(np.linalg.eigvalsh(g))),ricci_symmetry=float(np.max(abs(Ric-Ric.swapaxes(-1,-2)))),
             gravity_bracket=bracket_grav,gravity_target=target_grav,trace_obstruction=trace_ob,
             gravity_residual=abs(bracket_grav-target_grav),trace_corrected_residual=abs(bracket_grav-target_grav-trace_ob),
             discrete_exact_bracket=disc,discrete_HDA_residual=abs(disc-target_grav-trace_ob),independent_discrete_finite_diff=fd,
             independent_discrete_finite_diff_residual=None if fd is None else abs(disc-fd))
    if not include_matter:return res
    # Full scalar + Maxwell fields.
    phi=.18*np.sin(x+y)+.27*np.cos(y+z);pp=.24+.17*np.cos(x-z)
    dphi=np.stack([dx(phi,i)for i in range(3)],axis=-1)
    dphiu=np.einsum('...ij,...j->...i',inv,dphi)
    A=np.stack([.18*np.sin(y+z)+.11*np.cos(x),.22*np.cos(z+x),.21*np.sin(x+y)],axis=-1)
    pre=np.stack([.21*np.cos(y+z),.19*np.sin(x+z),.14*np.cos(x+y)],axis=-1)
    E=curl(pre)+np.array([.35,-.17,.11])
    if not gauss:
        ga=.13*np.sin(x+y+z);E+=np.stack([dx(ga,i)for i in range(3)],axis=-1)
    F=np.stack([np.stack([dx(A[...,j],i)-dx(A[...,i],j)for j in range(3)],axis=-1)for i in range(3)],axis=-2)
    Fu=inv@F@inv;El=np.einsum('...ij,...j->...i',g,E)
    # local metric derivatives included in total, cross terms should cancel.
    sk=pp*pp/(2*vol);sv=k*vol*.5*np.einsum('...i,...i->...',dphi,dphiu);sp=vol*(.23*phi**2+.07*phi**4)
    sgm=-.5*sk[...,None,None]*inv+.5*(sv+sp)[...,None,None]*inv-k*vol[...,None,None]*.5*dphiu[...,None]*dphiu[...,None,:]
    ek=U*.5*np.einsum('...i,...i->...',El,E)/vol
    bk=K*.25*vol*ctr(Fu,F)
    emg=-.5*ek[...,None,None]*inv+U*.5/vol[...,None,None]*E[...,None]*E[...,None,:]+.5*bk[...,None,None]*inv-K*.5*vol[...,None,None]*(Fu@g@Fu.swapaxes(-1,-2))
    vn_tot=dN+N[...,None,None]*(sgm+emg);vm_tot=dM+M[...,None,None]*(sgm+emg)
    brg=integ(ctr(vn_tot,M[...,None,None]*vel)-ctr(vm_tot,N[...,None,None]*vel))
    qphi=pp/vol;vp=k*vol[...,None]*dphiu
    fp=vol*(.46*phi+.28*phi**3)
    def dphiH(L):return L*fp-sum(dx(L*vp[...,i],i)for i in range(3))
    brs=integ(dphiH(N)*M*qphi-dphiH(M)*N*qphi)
    va=U*El/vol[...,None]
    def dAH(L):
        return -K*np.stack([sum(dx(L*vol*Fu[...,j,i],j)for j in range(3))for i in range(3)],axis=-1)
    bre=integ(np.einsum('...i,...i->...',dAH(N),M[...,None]*va)-np.einsum('...i,...i->...',dAH(M),N[...,None]*va))
    Ds=pp[...,None]*dphi;De=np.einsum('...ij,...j->...i',F,E)
    gaussv=sum(dx(E[...,i],i)for i in range(3))
    total=brg+brs+bre;tgt=k*integ(np.einsum('...i,...i->...',DG+Ds+De,shift))+trace_ob
    gauss_correction=k*integ(gaussv*np.einsum('...i,...i->...',A,shift))
    difftgt=tgt-gauss_correction
    res.update(total_bracket=total,total_target=tgt,total_residual=abs(total-tgt),metric_cross_cancellation=abs(brg-bracket_grav),
               scalar_residual=abs(brs-k*integ(np.einsum('...i,...i->...',Ds,shift))),
               EM_residual=abs(bre-k*integ(np.einsum('...i,...i->...',De,shift))),
               max_gauss=float(np.max(abs(gaussv))),strict_diff_target=difftgt,Gauss_correction=gauss_correction,
               gauge_corrected_residual=abs(total-difftgt-gauss_correction))
    return res

def charged_control():
    # Previous exact north-pole q-brackets: q0/1 component = -mu1/2.
    x,y,z=s.symbols('x y z',real=True);k,c=s.symbols('k c',positive=True)
    N=s.cos(x);M=s.cos(y);E0=s.diag(1,-1,0)/s.sqrt(2);E1=s.diag(1,1,-2)/s.sqrt(6)
    HN=s.hessian(N,(x,y,z));HM=s.hessian(M,(x,y,z))
    A0=-k*s.trace(E0*HN);A1=-k*s.trace(E1*HN);B0=-k*s.trace(E0*HM);B1=-k*s.trace(E1*HM)
    mu1=c*s.cos(x)*s.cos(y);br=s.simplify(-mu1*(A0*B1-A1*B0)/2)
    integ=s.integrate(br,(x,0,2*s.pi),(y,0,2*s.pi),(z,0,2*s.pi))
    assert s.simplify(integ+k*k*c*s.pi**3/s.sqrt(3))==0
    # Explicit fixed coadjoint sphere and north Hopf point from previous exact reduction.
    # z=e0, horizontal momentum=0, vertical pi=(0,mu1,mu2,0,0,0,0,0).
    # p=(0,0,0,0,1), p_alpha=sqrt(6): kinetic zero at flat metric.
    n=17;xv,yv,zv=np.meshgrid(*[2*np.pi*np.arange(n)/n]*3,indexing='ij')
    mu=.2*np.cos(xv)*np.cos(yv);mu2=np.sqrt(1-mu*mu);assert np.max(abs(mu*mu+mu2*mu2-1))<1e-12
    rr=(2*np.pi)**3*np.mean(-mu*np.cos(xv)*np.cos(yv)/(2*np.sqrt(3)))
    target=-.2*np.pi**3/np.sqrt(3)
    assert abs(rr-target)<1e-12
    return dict(north_p=[0,0,0,0,1],trace_momentum='sqrt(6)',ordinary_H_D='zero',
                fixed_charge_norm=1,mu1='c cos(x) cos(y)',mu2='sqrt(1-mu1²)',bracket_density=str(br),
                exact_anomaly=str(integ),numeric_c=.2,numeric_anomaly=float(rr),numeric_target=float(target),
                caveat='assumes charged Hopf shape coordinates themselves are physical metric logs; additional connection/orbit terms or Darboux metric may alter closure')

def diffeo_controls(n,rough=False):
    k=1.7;g,p,N,M,x,y,z=fields(n,rough);data=metric_geometry(g);inv,vol,B,G,Ric,R=data
    m=(n-1)//2 if rough else 1
    v=np.stack([.2*np.sin(m*x+y)+.15*np.cos(z),.17*np.cos(m*y+z),.21*np.sin(z+x)],axis=-1)
    w=np.stack([.16*np.cos(y+z),.27*np.sin(x+z),.22*np.cos(m*z+x+y)],axis=-1)
    integ=lambda A:float((2*np.pi)**3*np.mean(A))
    ctr=lambda a,b:np.einsum('...ij,...ij->...',a,b)
    def Lie_g(v):
        L=sum(v[...,k,None,None]*dx(g,k)for k in range(3))
        dv=gradient(v) # vector index, derivative index
        return L+dv.swapaxes(-1,-2)@g+g@dv
    def Dgrad(v):
        # Exact finite functional derivative of sampled D[v]=sum pi L_v g.
        dv=gradient(v)
        return -sum(dx(v[...,k,None,None]*p,k)for k in range(3))+dv@p+p@dv.swapaxes(-1,-2)
    Lv,Lw=Lie_g(v),Lie_g(w);Dv,Dw=Dgrad(v),Dgrad(w)
    DD=integ(ctr(Dv,Lw)-ctr(Lv,Dw))
    comm=sum(v[...,k,None]*dx(w,k)-w[...,k,None]*dx(v,k)for k in range(3))
    target_DD=integ(ctr(p,Lie_g(comm)))
    beta=.5;pi=np.einsum('...ij,...ij->...',g,p);pl=g@p@g
    vel=2*(pl-beta*pi[...,None,None]*g)/vol[...,None,None]
    Kval=(ctr(pl,p)-beta*pi*pi)/vol
    kg=(2*p@g@p-2*beta*pi[...,None,None]*p)/vol[...,None,None]-.5*Kval[...,None,None]*inv
    # Actual discrete curvature derivative along Lie_g(v)
    DH=integ(ctr(Dv,N[...,None,None]*vel)-N*ctr(Lv,kg))+k*integ(N*tangent_R(g,Lv,data))
    target_DH=integ(sum(v[...,i]*dx(N,i)for i in range(3))*(Kval-k*vol*R))
    return dict(n=n,rough=rough,DD=DD,DD_target=target_DD,DD_residual=abs(DD-target_DD),
                DH=DH,DH_target=target_DH,DH_residual=abs(DH-target_DH))

def finite_derivation_no_go():
    # Any derivation of the finite sitewise commutative algebra is zero:
    # use basis idempotents. Exact linear system verifies N up to 9.
    rows=[]
    for n in range(2,10):
        D=s.Matrix(n,n,lambda i,j:s.symbols(f'd{i}_{j}'))
        # D e_j - 2 e_j*(D e_j)=0 sitewise
        eqs=[D[i,j]*(1-2*int(i==j))for i,j in it.product(range(n),repeat=2)]
        assert s.linear_eq_to_matrix(eqs,list(D))[0].rank()==n*n
        rows.append(dict(n=n,unknowns=n*n,rank=n*n))
    return rows

def Fourier_alias():
    # Exact modes for finite pseudospectral scalar Lie derivative L_v f=v Df.
    # v=e^{ix}, w=1, f=e^{imx}; m=(q−1)/2 hits wrap when L_v acts.
    rows=[]
    for q in (5,9,13,17,21):
        m=(q-1)//2;wrap=lambda a:(a+m)%q-m
        left=-m*(wrap(m)-wrap(m+1))
        right=m # [v,1]= -i v, L_[v,1] f=m v f
        assert left-right==-m*q
        # Independently evaluate actual complex Fourier-grid commutator.
        x=2*np.pi*np.arange(q)/q;freq=np.fft.fftfreq(q,1/q)
        D=lambda f:np.fft.ifft(1j*freq*np.fft.fft(f))
        v=np.exp(1j*x);w=np.ones(q);f=np.exp(1j*m*x)
        actual=v*D(w*D(f))-w*D(v*D(f))-(v*D(w)-w*D(v))*D(f)
        resid=float(np.max(abs(actual+(m*q)*np.exp(1j*(m+1)*x))))
        assert resid<1e-10
        rows.append(dict(q=q,m=m,commutator_coefficient=left,expected=right,difference=left-right,DFT_residual=resid))
    return rows

def spectral_vacuum_control():
    # Static vacuum coefficient of a SUPPLIED scalar Laplace-type syndrome field.
    # Radius r=1 S3, equal volume cubic T3. One real scalar trace normalization.
    from scipy.integrate import quad
    from scipy.special import exp1
    V=2*np.pi**2;L=V**(1/3);R=6.;B=2*np.pi/L**2
    def theta_circle(t):
        a=4*np.pi**2*t/L**2
        # direct spectrum for ordinary t, Poisson-resummed for small t
        if a<.8:
            b=np.pi**2/a;n=np.arange(1,max(2,int(np.ceil(np.sqrt(40/b)))+1))
            return np.sqrt(np.pi/a)*(1+2*np.exp(-b*n*n).sum())
        n=np.arange(1,max(2,int(np.ceil(np.sqrt(40/a)))+1))
        return 1+2*np.exp(-a*n*n).sum()
    def sphere(t,xi):
        if t<.8:
            b=np.pi**2/t;n=np.arange(1,max(2,int(np.ceil(np.sqrt(40/b)))+1))
            return np.sqrt(np.pi)/(4*t**1.5)*np.exp(t*(1-xi*R))*(1+2*((1-2*b*n*n)*np.exp(-b*n*n)).sum())
        n=np.arange(1,max(3,int(np.ceil(np.sqrt(40/t)))+2))
        return np.sum(n*n*np.exp(-t*(n*n-1+xi*R)))
    def torus(t):return theta_circle(t)**3
    def magnet(t):
        # unit flux qB L^2=2pi; exact Landau levels degeneracy one per flux
        bt=B*t
        return theta_circle(t)*np.exp(-bt)/(-np.expm1(-2*bt))
    mass=2.;rows=[];mrows=[]
    for eps in (.1,.03,.01,.003,.001,.0003):
        J1=np.exp(-mass*mass*eps)/eps-mass*mass*exp1(mass*mass*eps)
        J2=exp1(mass*mass*eps)
        for xi in (0.,1/6,.25):
            E=quad(lambda t:-np.exp(-mass*mass*t)*t**(-1.5)*(sphere(t,xi)-torus(t))/(4*np.sqrt(np.pi)),eps,15,
                   epsabs=1e-10,epsrel=1e-10,limit=200)[0]
            lead=-(1/6-xi)*V*R/(4*np.sqrt(np.pi)*(4*np.pi)**1.5)*J1
            rows.append(dict(epsilon=eps,xi=xi,exact_spectral_difference=E,leading_curvature=lead,ratio=None if lead==0 else E/lead))
        Em=quad(lambda t:-np.exp(-mass*mass*t)*t**(-1.5)*(magnet(t)-torus(t))/(4*np.sqrt(np.pi)),eps,15,
                   epsabs=1e-10,epsrel=1e-10,limit=200)[0]
        leadm=V*B**2/(24*np.sqrt(np.pi)*(4*np.pi)**1.5)*J2
        mrows.append(dict(epsilon=eps,one_flux_B=B,spectral_difference=Em,leading_magnetic=leadm,ratio=Em/leadm))
    assert rows[-3]['exact_spectral_difference']<0 and rows[-1]['exact_spectral_difference']>0
    assert abs(rows[-3]['ratio']-1)<.03 and abs(rows[-1]['ratio']-1)<.03
    assert mrows[-1]['spectral_difference']>0 and abs(mrows[-1]['ratio']-1)<.1
    return dict(mass=mass,volume=V,scalar_curvature=R,torus_length=L,S3_vs_T3=rows,magnetic_flux=mrows,
                note='supplied scalar Laplace-type syndrome field and proper-time UV cutoff; real trace prefactor, charged complex scalar doubles both coefficients')

if __name__=='__main__':
    jet=jet_certificate();print('jet exact pass',flush=True)
    base=[]
    for n in (9,13,17,21):
        r=full_numeric(n);base.append(r);print('full',n,r['gravity_residual'],r['total_residual'],r['discrete_HDA_residual'],flush=True)
    wrong=full_numeric(21,beta=.42);print('wrong',wrong['gravity_residual'],wrong['trace_corrected_residual'],flush=True)
    ga=full_numeric(21,gauss=False)
    rough=[full_numeric(n,rough=True,include_matter=False)for n in (9,13,17)]
    assert base[-1]['total_residual']<1e-7 and wrong['trace_corrected_residual']<1e-7 and wrong['gravity_residual']>1e-4
    assert ga['gauge_corrected_residual']<1e-7 and abs(ga['Gauss_correction'])>1e-5
    z=dict(status='PASS',normal_jet=jet,symbolic=symbolic_core(),full_periodic=base,wrong_trace=wrong,nonzero_Gauss=ga,
           rough_finite=rough,charged_Hopf_anomaly=charged_control(),diffeo=[diffeo_controls(n) for n in (9,13,17,21)]+[diffeo_controls(n,True)for n in (9,13,17)],finite_Leibniz_no_go=finite_derivation_no_go(),alias_modes=Fourier_alias(),spectral_vacuum=spectral_vacuum_control())
    Path(__file__).with_suffix('.json').write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
