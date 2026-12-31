"""Relativistic material mesh and scalar density interaction; local Legendre and stress Ward."""
import json
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1316202)

def data(z,a,m0,k,lam,m,g):
    L=z.size//4;q,y,p,Pi=z.reshape(4,L)
    l=a+np.roll(y,-1)-y; assert min(l)>0
    u=(np.roll(q,-1)-q)/l
    A=(np.roll(l,1)+l)/2; B=-(np.roll(q,-1)-np.roll(q,1))/2
    Cp=k*a*a/2*(1/np.roll(l,1)+1/l)
    I=Cp+np.roll(l,1)*l/(2*(np.roll(l,1)+l))*(np.roll(u,1)-u)**2
    M=a*(m0+lam*q*q/2)
    Q=Pi-B*p/A
    r=np.arcsinh(Q/M)
    for _ in range(18):
        v=np.tanh(r)
        r-=(I*v+M*np.sinh(r)-Q)/(I*(1-v*v)+M*np.cosh(r))
    v=np.tanh(r); gam=np.cosh(r); s=1/gam
    assert np.max(abs(I*v+M*np.sinh(r)-Q))<1e-10 and np.max(abs(v))<1
    w=(p-B*v)/A
    b=w-v*u; c=np.roll(w,-1)-np.roll(v,-1)*u
    vr=np.roll(v,-1); qr=np.roll(q,-1)
    V=m*m*q*q/2+g*q**4/4; Vp=m*m*q+g*q**3
    Z=l*u*u/2+l*(V+np.roll(V,-1))/2+k*a*a/(2*l)
    rr=-u-(v*b+vr*c)/2
    tau=(b*b+c*c)/4+u*(v*b+vr*c)/2+u*u/2-(V+np.roll(V,-1))/2+k*a*a/(4*l*l)*(2-v*v-vr*vr)
    pd=np.roll(rr,1)-rr-A*Vp-lam*a*q*s
    Pid=np.roll(tau,1)-tau
    h=p*p/(2*A)+I*v*v/2+M*gam+(Z+np.roll(Z,1))/2
    fieldP=-l*u*(b+c)/2
    materialP=M*gam*v+Cp*v
    # Independent stress quadrature from Lorentz continuum material and scalar expressions.
    def T(q,b,v,V):
        n=a/l*np.sqrt(1-v*v); mass=m0+lam*q*q/2
        rho=mass*n+k*n*n/2; pr=k*n*n/2; enth=rho+pr
        ef=(b*b+u*u)/2+V; pf=-b*u; sf=(b*b+u*u)/2-V
        em=enth/(1-v*v)-pr; pm=enth*v/(1-v*v); sm=enth*v*v/(1-v*v)+pr
        return np.array([ef+em,pf+pm,sf+sm])
    tl=T(q,b,v,V);tr=T(qr,c,vr,np.roll(V,-1))
    stressP=np.sum(l*(tl[1]+tr[1])/2);stressE=np.sum(l*(tl[0]+tr[0])/2)
    stressTau=(tl[2]-v*tl[1]+tr[2]-vr*tr[1])/2
    return dict(q=q,y=y,p=p,Pi=Pi,l=l,u=u,A=A,B=B,I=I,M=M,v=v,w=w,b=b,c=c,V=V,Vp=Vp,
      Z=Z,tau=tau,pd=pd,Pid=Pid,h=h,fieldP=fieldP,materialP=materialP,stressP=stressP,stressE=stressE,stressTau=stressTau,dz=np.r_[w,v,pd,Pid])

def init(q,y,w,v,a,m0,k,lam):
    l=a+np.roll(y,-1)-y;u=(np.roll(q,-1)-q)/l; A=(np.roll(l,1)+l)/2
    B=-(np.roll(q,-1)-np.roll(q,1))/2
    C=(np.roll(l*u*u,1)+l*u*u)/2+k*a*a/2*(1/np.roll(l,1)+1/l)
    M=a*(m0+lam*q*q/2)
    return np.r_[q,y,A*w+B*v,B*w+C*v+M*v/np.sqrt(1-v*v)]

def grad_h(z,a,m0,k,lam,m,g):
    d=data(z,a,m0,k,lam,m,g);L=z.size//4;G=np.zeros((L,4,L))
    for j in range(L):
        G[j,2,j]=d["w"][j];G[j,3,j]=d["v"][j]
        G[j,0,j]+=a*lam*d["q"][j]*np.sqrt(1-d["v"][j]**2)
        for b in ((j-1)%L,j):
            c=(b+1)%L
            w=d["w"][j]-d["v"][j]*d["u"][b];v=d["v"][j]
            dd=v*w/2+d["u"][b]/2
            dl=-w*w/4-w*v*d["u"][b]/2+(-d["u"][b]**2/2+(d["V"][b]+d["V"][c])/2)/2
            dl+=k*a*a*(v*v-1)/(4*d["l"][b]**2)
            G[j,0,b]-=dd;G[j,0,c]+=dd;G[j,1,b]-=dl;G[j,1,c]+=dl
            G[j,0,b]+=d["l"][b]*d["Vp"][b]/4;G[j,0,c]+=d["l"][b]*d["Vp"][c]/4
    return G

runs=[];wards=[]
for L in (7,12,18):
    for a in (.6,1.):
        for lam in (0.,.7):
            args=(a,1.2,.8,lam,.5,.6)
            q,w=rng.normal(size=(2,L))*.3;y=rng.normal(size=L)*.04*a;v=rng.uniform(-.3,.3,L)
            z0=init(q,y,w,v,*args[:4])
            sol=solve_ivp(lambda t,z:data(z,*args)["dz"],(0,4),z0,t_eval=np.linspace(0,4,25),method="DOP853",rtol=2e-10,atol=1e-12)
            assert sol.success
            EE=[];PP=[];PF=[];PM=[];vmax=[];lmin=[]
            for z in sol.y.T:
                d=data(z,*args);EE.append(sum(d["h"]));PP.append(sum(d["Pi"]));PF.append(sum(d["fieldP"]));PM.append(sum(d["materialP"]))
                assert abs(PP[-1]-PF[-1]-PM[-1])<1e-11
                assert abs(PP[-1]-d["stressP"])<1e-11 and abs(EE[-1]-d["stressE"])<1e-11
                assert np.max(abs(d["tau"]-d["stressTau"]))<1e-11
                vmax.append(np.max(abs(d["v"])));lmin.append(min(d["l"]))
            pe=np.max(abs(np.array(PP)-PP[0]));ee=np.max(abs(np.array(EE)-EE[0]));assert pe<1e-9 and ee<1e-7
            runs.append(dict(L=L,a=a,lambda_=lam,energy_error=float(ee),momentum_error=float(pe),max_speed=float(max(vmax)),min_bond=float(min(lmin)),field_exchange=float(np.ptp(PF)),material_exchange=float(np.ptp(PM))))
            for z in sol.y.T[::6]:
                d=data(z,*args);G=grad_h(z,*args);GH=G.sum(0)
                er=max(np.max(abs(GH[0]+d["pd"])),np.max(abs(GH[1]+d["Pid"])),np.max(abs(GH[2]-d["w"])),np.max(abs(GH[3]-d["v"])))
                PB=G[:,0]@G[:,2].T-G[:,2]@G[:,0].T+G[:,1]@G[:,3].T-G[:,3]@G[:,1].T
                ids=np.arange(L);J=-(PB[ids,(ids+1)%L]+PB[(ids-1)%L,(ids+1)%L]+PB[ids,(ids+2)%L])
                hd=np.einsum("ixj,xj->i",G,d["dz"].reshape(4,L));ew=np.max(abs(hd+J-np.roll(J,1)))
                sw=np.max(abs(d["tau"]-d["stressTau"]))
                assert er<1e-10 and ew<1e-10 and sw<1e-10
                wards.append(dict(L=L,lambda_=lam,hamiltonian_gradient_error=float(er),energy_ward=float(ew),momentum_flux_stress_error=float(sw),stressE_error=float(abs(sum(d["h"])-d["stressE"])),stressP_error=float(abs(sum(d["Pi"])-d["stressP"]))))
# Canonical normal bracket continuum pointwise identity on curved spatial metric g_xx=h.
normal=[]
for _ in range(250):
    hx=np.exp(rng.normal());root=np.sqrt(hx);phi=rng.normal();X=rng.uniform(.2,2);s=rng.uniform(-.95,.95)*X/root
    n=np.sqrt(X*X/hx-s*s);mu=1.2+.7*phi*phi/2+.8*n
    p=root*mu*s/n
    h_chix=root*mu*X/(hx*n)
    pf=rng.normal();phix=rng.normal()
    lhs=s*h_chix+(pf/root)*(phix/root)
    rhs=(p*X+pf*phix)/hx
    err=abs(lhs-rhs); assert err<1e-11
    normal.append(err)
# Linear lattice stability threshold and continuum match for supplied double-well potential.
linear=[]
for L in (8,12,21,64,128):
    for lam in (.4,1.3,1.8):
        a=.3; k=.8; beta=1.; q0=.75;mu=1.2+k+lam*q0*q0/2
        me2=2*beta*q0*q0;cs2=k/mu;mix=lam*q0/np.sqrt(mu)
        kk=2*np.pi*np.fft.fftfreq(L)/a; Q=2*np.sin(kk*a/2)/a;K=np.sin(kk*a)/a
        mats=np.array([[[q*q+me2,1j*mix*kc],[-1j*mix*kc,cs2*q*q]] for q,kc in zip(Q,K)])
        vals=np.linalg.eigvalsh(mats)
        # independent real-space quadratic Hamiltonian Hessian, normalized.
        D=np.zeros((L,L));Lap=np.eye(L)*2/a**2
        for j in range(L):
            D[j,(j+1)%L]+=1/(2*a);D[j,(j-1)%L]-=1/(2*a)
            Lap[j,(j+1)%L]-=1/a**2;Lap[j,(j-1)%L]-=1/a**2
        H=np.block([[Lap+me2*np.eye(L),mix*D],[-mix*D,cs2*Lap]])
        err=np.max(abs(np.sort(vals.ravel())-np.linalg.eigvalsh(H)))
        assert err<1e-10
        thresh=k*(Q[1]**2+me2)-lam**2*q0*q0*np.cos(kk[1]*a/2)**2
        assert (np.min(vals[1:,0])>=-1e-10)==(thresh>=0)
        linear.append(dict(L=L,lambda_=lam,continuum_stable=bool(lam*lam<=2*k*beta),lattice_stable=bool(thresh>=0),min_nonzero_mode_sq=float(np.min(vals[1:,0])),material_front_speed=float(np.sqrt(cs2)),spectral_error=float(err)))
# Smooth Lorentz stress comparison from moving samples, including nonzero v.
conv=[]
ss=np.linspace(0,2*np.pi,100001); dx=.12*np.cos(ss)+1;x=ss+.12*np.sin(ss);vs=.45*np.sin(ss)+.15
phi=lambda x:.8+.3*np.sin(x)+.2*np.cos(2*x)
px=lambda x:.3*np.cos(x)-.4*np.sin(2*x)
pt=lambda x:.2*np.cos(x)-.3*np.sin(2*x)
a0=1.2;k=.8;lam=.7;m=.5;g=.6
def fullstress(x,n,v):
    q=phi(x);b=pt(x);u=px(x)
    rho=(a0+lam*q*q/2)*n+k*n*n/2;pr=k*n*n/2
    return (b*b+u*u+m*m*q*q)/2+g*q**4/4+(rho+pr)/(1-v*v)-pr,-b*u+(rho+pr)*v/(1-v*v)
trE,trP=fullstress(x,np.sqrt(1-vs*vs)/dx,vs)
Etrue=np.trapezoid(trE*dx,ss);Ptrue=np.trapezoid(trP*dx,ss)
for L in (16,32,64,128,256):
    a=2*np.pi/L;ss1=np.arange(L)*a;y=.12*np.sin(ss1);x1=ss1+y;v=.45*np.sin(ss1)+.15
    q=phi(x1);w=pt(x1)+v*px(x1)
    args=(a,a0,k,lam,m,g);z=init(q,y,w,v,*args[:4]);d=data(z,*args)
    G=grad_h(z,*args);PB=G[:,0]@G[:,2].T-G[:,2]@G[:,0].T+G[:,1]@G[:,3].T-G[:,3]@G[:,1].T
    ids=np.arange(L);J=-(PB[ids,(ids+1)%L]+PB[(ids-1)%L,(ids+1)%L]+PB[ids,(ids+2)%L])
    integrated_energy_flux=np.dot(d["v"],d["h"])+np.dot(d["l"],J)
    conv.append(dict(L=L,energy_flux=float(integrated_energy_flux),momentum=float(sum(d["Pi"])),integrated_flux_mismatch=float(abs(integrated_energy_flux-sum(d["Pi"]))),energy_error=float(abs(sum(d["h"])-Etrue)),momentum_error=float(abs(sum(d["Pi"])-Ptrue)),stressE_identity=float(abs(sum(d["h"])-d["stressE"])),stressP_identity=float(abs(sum(d["Pi"])-d["stressP"]))))
assert conv[-1]["energy_error"]<conv[0]["energy_error"]/100 and conv[-1]["momentum_error"]<conv[0]["momentum_error"]/100
print(json.dumps(dict(runs=runs,wards=wards,normal_bracket_controls=len(normal),normal_max=max(normal),linear=linear,convergence=conv),indent=2))
