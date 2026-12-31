"""Local dynamical material mesh: exact reciprocal field/geometry momentum and energy."""
import json
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1316102)

def data(z,a,M,m,g,K,eta,density=0.):
    L=z.size//4;q,y,p,Pi=z.reshape(4,L)
    l=a+np.roll(y,-1)-y
    assert min(l)>0
    u=(np.roll(q,-1)-q)/l
    A=(np.roll(l,1)+l)/2
    B=-(np.roll(q,-1)-np.roll(q,1))/2
    C=M+(np.roll(l*u*u,1)+l*u*u)/2
    I=M+(np.roll(l,1)*l/(2*(np.roll(l,1)+l)))*(np.roll(u,1)-u)**2
    det=A*C-B*B
    assert min(det)>0 and np.max(np.abs(det/A-I))<1e-8*max(1,np.max(I))
    v=(Pi-B*p/A)/I
    w=(p-B*v)/A
    wl=w-v*u;wr=np.roll(w,-1)-np.roll(v,-1)*u
    V=m*m*q*q/2+g*q**4/4; Vp=m*m*q+g*q**3
    U=K/(2*a)*(l-a)**2+eta*a*(a/l+l/a-2)
    Up=K/a*(l-a)+eta*(1-a*a/l**2)
    Ufield=l*u*u/2+l*(V+np.roll(V,-1))/2
    Z=Ufield+U+density*a*(q*q+np.roll(q,-1)**2)/4
    r=-u-(v*wl+np.roll(v,-1)*wr)/2
    tau=(wl*wl+wr*wr)/4+(v*wl+np.roll(v,-1)*wr)*u/2+u*u/2-(V+np.roll(V,-1))/2-Up
    pd=np.roll(r,1)-r-A*Vp-density*a*q
    Pid=np.roll(tau,1)-tau
    # Hamiltonian h_j=kinetic at node j + half each adjoining bond energy.
    h=(p*w+Pi*v)/2+(Z+np.roll(Z,1))/2
    src=-l*u*(wl+wr)/2
    return dict(q=q,y=y,p=p,Pi=Pi,l=l,u=u,A=A,B=B,C=C,I=I,v=v,w=w,wl=wl,wr=wr,V=V,Vp=Vp,Up=Up,
                Z=Z,r=r,tau=tau,pd=pd,Pid=Pid,h=h,src=src,dz=np.r_[w,v,pd,Pid])

def init(q,y,w,v,a,M):
    l=a+np.roll(y,-1)-y; u=(np.roll(q,-1)-q)/l
    A=(np.roll(l,1)+l)/2; B=-(np.roll(q,-1)-np.roll(q,1))/2
    C=M+(np.roll(l*u*u,1)+l*u*u)/2
    return np.r_[q,y,A*w+B*v,B*w+C*v]

def grad_h(z,a,M,m,g,K,eta,density=0.):
    d=data(z,a,M,m,g,K,eta,density); L=z.size//4
    grad=np.zeros((L,4,L))
    for j in range(L):
        grad[j,2,j]=d["w"][j];grad[j,3,j]=d["v"][j]
        # kinetic differential at fixed p,Pi: each incident cell contributes -1/2 ydot_j^T dG_j ydot_j
        for b in ((j-1)%L,j):
            c=(b+1)%L
            Aleft=d["w"][j]-d["v"][j]*d["u"][b]
            # kinetic contribution to H gradient: -d{l*(w-vu)^2/4}
            d_delta=d["v"][j]*Aleft/2
            d_l=-Aleft*Aleft/4-Aleft*d["v"][j]*d["u"][b]/2
            # half bond energy Z gradient
            d_delta+=d["u"][b]/2
            d_l+=(-d["u"][b]**2/2+(d["V"][b]+d["V"][c])/2+d["Up"][b])/2
            grad[j,0,b]-=d_delta;grad[j,0,c]+=d_delta
            grad[j,1,b]-=d_l;grad[j,1,c]+=d_l
            grad[j,0,b]+=d["l"][b]*d["Vp"][b]/4+density*a*d["q"][b]/4;grad[j,0,c]+=d["l"][b]*d["Vp"][c]/4+density*a*d["q"][c]/4
    return grad

# Full dynamics and exact local continuity checks by independent Hamiltonian derivatives.
runs=[]; wards=[]
for L in (7,10,16):
    for a in (.7,1.2):
        for g in (0.,.8):
            M=2*a; m=.6;K=2.;eta=.2;density=.7 if g else 0.;args=(a,M,m,g,K,eta,density)
            q,w=rng.normal(size=(2,L))*.35; y=np.zeros(L);v=np.zeros(L)
            z0=init(q,y,w,v,a,M)
            d0=data(z0,*args)
            assert abs(np.sum(d0["Pi"])+np.sum(d0["p"]*(np.roll(q,-1)-np.roll(q,1))/(2*a)))<1e-12
            sol=solve_ivp(lambda t,z:data(z,*args)["dz"],(0,5),z0,t_eval=np.linspace(0,5,31),method="DOP853",atol=1e-12,rtol=1e-10)
            assert sol.success
            E=[];P=[];Pf=[];Pg=[];mins=[];maxwell=[]
            for z in sol.y.T:
                d=data(z,*args)
                E.append(sum(d["h"]));P.append(sum(d["Pi"]));Pf.append(sum(d["src"]));Pg.append(M*sum(d["v"]));mins.append(min(d["l"]))
                assert abs(P[-1]-Pf[-1]-Pg[-1])<1e-12
            ee=max(abs(np.array(E)-E[0]));pe=max(abs(np.array(P)-P[0]));ex=np.ptp(Pf)
            assert ee<2e-7 and pe<1e-8 and min(mins)>0
            runs.append(dict(L=L,a=a,g=g,min_bond=min(mins),energy_error=float(ee),momentum_error=float(pe),field_momentum_excursion=float(ex),mesh_momentum_excursion=float(np.ptp(Pg)),mesh_shift=float(np.max(abs(sol.y[L:2*L])))))
            for z in sol.y.T[::5]:
                d=data(z,*args); G=grad_h(z,*args); GH=G.sum(axis=0)
                err=max(np.max(abs(GH[0]+d["pd"])),np.max(abs(GH[1]+d["Pid"])),np.max(abs(GH[2]-d["w"])),np.max(abs(GH[3]-d["v"])))
                # Pairs {h_i,h_j}, orientations; bond current telescopes range <=2.
                PB=(G[:,0]@G[:,2].T-G[:,2]@G[:,0].T+G[:,1]@G[:,3].T-G[:,3]@G[:,1].T)
                idx=np.arange(L)
                J=-(PB[idx,(idx+1)%L]+PB[(idx-1)%L,(idx+1)%L]+PB[idx,(idx+2)%L])
                hd=np.einsum("ixj,xj->i",G,d["dz"].reshape(4,L))
                eward=np.max(abs(hd+J-np.roll(J,1)))
                pward=np.max(abs(d["Pid"]+d["tau"]-np.roll(d["tau"],1)))
                # Numerical gradient for independent check of analytic derivative.
                if len(wards)%7==0:
                    vtest=rng.normal(size=z.shape); eps=1e-6
                    fd=(data(z+eps*vtest,*args)["h"]-data(z-eps*vtest,*args)["h"])/(2*eps)
                    ge=np.max(abs(fd-G.reshape(L,-1)@vtest))
                    assert ge<1e-7
                else:ge=0.
                assert err<1e-10 and eward<1e-10 and pward<1e-10
                wards.append(dict(L=L,a=a,g=g,hamiltonian_gradient_error=float(err),energy_ward=float(eward),momentum_ward=float(pward),finite_difference_gradient=float(ge)))

# Frozen-lattice quartic witness and heavy mesh reaction force.
heavy=[]
for L in (4,7,10):
    q=np.r_[0.,1.,np.full(L-2,2.)];p=np.zeros(L);Pi=np.zeros(L)
    for M in (1.,10.,100.,1e4,1e7):
        z=np.r_[q,np.zeros(L),p,Pi];args=(1.,M,.3,1.,1.,.2)
        d=data(z,*args)
        vd=(d["Pid"]-d["B"]*d["pd"]/d["A"])/d["I"]
        geo=M*sum(vd)
        target=-sum(d["B"]*d["pd"]/d["A"])
        assert abs(target-3)<1e-12
        heavy.append(dict(L=L,M=M,mesh_force=float(geo),field_force=float(-geo),frozen_reaction=float(target),max_velocity_derivative=float(np.max(abs(vd)))))

# Given q,p and total C, minimizing mesh recoil kinetic exactly gives uniform v and E_recoil.
recoil=[]
for L in (7,12,24):
    for a in (.2,.8):
        M=1.4*a; q=rng.normal(size=L);y=.05*a*rng.normal(size=L);w=rng.normal(size=L);v=np.zeros(L);args=(a,M,.7,.3,1.,.2)
        z=init(q,y,w,v,a,M);d=data(z,*args)
        base=d["B"]*d["p"]/d["A"]; pref=sum(base)
        for delta in (-4,-1,0,2):
            Vuniform=delta/sum(d["I"]);pi=base+d["I"]*Vuniform;zz=z.copy();zz[3*L:]=pi
            dd=data(zz,*args);expect=delta**2/(2*sum(d["I"]))
            e=sum(dd["h"])-sum(d["h"])
            assert abs(e-expect)<1e-10 and np.max(abs(dd["v"]-Vuniform))<1e-12
            recoil.append(dict(L=L,a=a,delta=delta,effective_inertia=float(sum(d["I"])),energy=float(e),formula=float(expect)))

# Smooth continuum consistency: moving samples of analytic Eulerian field and velocity.
# Total exact momentum of linearly interpolated scalar equals endpoint-lumped field charge.
conv=[]
grid=np.linspace(0,2*np.pi,200001)
field=lambda x: .7*np.sin(x)+.2*np.cos(3*x)
deriv=lambda x: .7*np.cos(x)-.6*np.sin(3*x)
etime=lambda x: .3*np.cos(2*x)-.4*np.sin(x)+.25*np.cos(x)
m=.6;g=.8
Etrue=np.trapezoid((etime(grid)**2+deriv(grid)**2+m*m*field(grid)**2)/2+g*field(grid)**4/4,grid)
Ptrue=np.trapezoid(-etime(grid)*deriv(grid),grid)
for L in (16,32,64,128,256):
    a=2*np.pi/L;s=np.arange(L)*a;y=.12*np.sin(s);x=s+y
    q=field(x);v=.2*np.cos(s);w=etime(x)+v*deriv(x)
    M=1.5*a;z=init(q,y,w,v,a,M)
    d=data(z,a,M,m,g,1.,.2)
    kinetic=np.sum(d["l"]*(d["wl"]**2+d["wr"]**2)/4)
    gl=np.sum(d["l"]*d["u"]**2/2)
    pot=np.sum(d["A"]*d["V"])
    P=sum(d["src"])
    E=kinetic+gl+pot
    # Exact Eulerian interpolant kinetic and momentum by Gauss-Legendre.
    xi,wi=np.polynomial.legendre.leggauss(4); t=(xi+1)/2;wi=wi/2
    f=(1-t[None,:])*d["wl"][:,None]+t[None,:]*d["wr"][:,None]
    qi=(1-t[None,:])*q[:,None]+t[None,:]*np.roll(q,-1)[:,None]
    integP=np.sum(-d["l"][:,None]*d["u"][:,None]*f*wi)
    integK=np.sum(d["l"][:,None]*f*f*wi/2)
    trapbias=np.sum(d["l"]*(d["wl"]-d["wr"])**2/12)
    assert abs(P-integP)<1e-12 and abs(kinetic-integK-trapbias)<1e-12
    conv.append(dict(L=L,a=a,field_energy=float(E),physical_energy_error=float(abs(E-Etrue)),field_momentum=float(P),physical_momentum_error=float(abs(P-Ptrue)),exact_interpolant_P_error=float(abs(P-integP)),kinetic_trapezoid_bias=float(trapbias),mesh_field_inertia=float(sum(d["I"]-M))))
assert conv[-1]["physical_energy_error"]<conv[0]["physical_energy_error"]/100
assert conv[-1]["physical_momentum_error"]<conv[0]["physical_momentum_error"]/100
# Genuine continuum density coupling: gamma*a*sum q_j^2/2 (potential per reference material).
density=[]
for L in (16,32,64,128,256):
    a=2*np.pi/L;s=np.arange(L)*a
    y=.25*np.sin(s); x=s+y
    # Asymmetric q and reference density chosen for nonzero net force.
    q=.9+.6*np.cos(x)+.25*np.sin(2*x)
    dphi=lambda xx:-.6*np.sin(xx)+.5*np.cos(2*xx)
    qf=lambda xx:.9+.6*np.cos(xx)+.25*np.sin(2*xx)
    gamma=.8;M=1.5*a;z=init(q,y,np.zeros(L),np.zeros(L),a,M);args=(a,M,.7,.3,1.,.2)
    d0=data(z,*args);d1=data(z,*args,gamma)
    va0=(d0["Pid"]-d0["B"]*d0["pd"]/d0["A"])/d0["I"]
    va1=(d1["Pid"]-d1["B"]*d1["pd"]/d1["A"])/d1["I"]
    xd=grid+.25*np.sin(grid)
    true=np.trapezoid(-gamma*qf(xd)*dphi(xd),grid)
    frc=M*np.sum(va1-va0)
    base=M*np.sum(va0)
    target_node=-gamma*a*q*dphi(x)
    err=np.linalg.norm(M*(va1-va0)-target_node)/np.linalg.norm(target_node)
    density.append(dict(L=L,mesh_density_force=float(frc),reference_force=float(true),force_error=float(abs(frc-true)),relative_local_force_error=float(err),undressed_mesh_force=float(base)))
assert density[-1]["force_error"]<density[0]["force_error"]/100
print(json.dumps(dict(runs=runs,wards=wards,heavy=heavy,recoil=recoil,continuum=conv,density_coupling=density),indent=2))
