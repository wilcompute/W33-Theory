"""Exact operational proper-time polarization, cubic eikonal defect and integer composite repair."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import linregress
from math import sqrt
import json
I=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]); sig=[X,Y,Z]; I4=np.eye(4);gam=[np.kron(Z,a) for a in sig];beta=np.kron(X,I)
def qprod(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def qsum(k):
    x,y,z=k;c=np.cos(k);s=np.sin(k)
    # W=Rx(x/2)Ry(y/2)Rz(z)Ry(y/2)Rx(x/2)
    a=np.array([c[0]*c[1]*c[2],s[0]*c[1]*c[2],s[1]*c[2],s[2]])
    g=np.array([[-s[0]*c[1]*c[2],c[0]*c[1]*c[2],0,0],[-c[0]*s[1]*c[2],-s[0]*s[1]*c[2],c[1]*c[2],0],[-c[0]*c[1]*s[2],-s[0]*c[1]*s[2],-s[1]*s[2],c[2]]])
    return a,g
def composite(k, coeff):
    a=np.array([1.,0,0,0]);g=np.zeros((3,4))
    for c in coeff:
        b,h=qsum(c*k/sum(coeff)); h*=c/sum(coeff)
        g=np.array([qprod(g[j],b)+qprod(a,h[j]) for j in range(3)])
        a=qprod(a,b)
    return a,g
def qpal(k): return composite(k,[1]*4+[-2]+[1]*4)
def W(a): return a[0]*I-1j*sum((a[j+1]*sig[j] for j in range(3)),np.zeros((2,2),complex))
def metrics(k,mu,fun,verify=True):
    a,g=fun(np.array(k));d=a[0];n=a[1:];c,s=np.cos(mu),np.sin(mu);omega=np.arccos(np.clip(c*d,-1,1)); den=np.sin(omega); v=-c*g[:,0]/den;r=s/den
    U=c*d*I4-1j*(c*sum((n[i]*gam[i] for i in range(3)),np.zeros((4,4),complex))+s*beta)
    if verify:
        assert np.linalg.norm(U.conj().T@U-I4)<1e-12
        P=(I4+(c*sum((n[i]*gam[i] for i in range(3)),np.zeros((4,4)))+s*beta)/den)/2
        assert np.linalg.norm(U@P-np.exp(-1j*omega)*P)<1e-12
        assert np.linalg.norm(P@beta@P-r*P)<1e-12
        dt=1e-5
        Uplus=expm(-1j*dt*beta)@U;Uminus=expm(1j*dt*beta)@U
        om=lambda u: -np.sort(np.angle(np.linalg.eigvals(u)))[:2].mean() # positive omega
        phase=(om(Uplus)-om(Uminus))/(2*dt)
        assert abs(phase-r)<1e-8
    return float(r),v,float(1-d*d-g[:,0]@g[:,0]),float(1-r*r-v@v)
rng=np.random.default_rng(271)
maxres=0.;max_unit=0.;one=0.
for _ in range(300):
    k=rng.uniform(-1.2,1.2,3); mu=rng.uniform(.1,1.1)
    r,v,E,F=metrics(k,mu,qsum)
    p=np.sin(k)**2
    Eprob=sum(p[i]*p[j]*(1-p[3-i-j]) for i,j in [(0,1),(0,2),(1,2)])+np.prod(p)
    maxres=max(maxres,abs(E-Eprob))
    assert abs(E-Eprob)<1e-13
    # axis reduces to 1D
    r0,v0,E0,F0=metrics([k[0],0,0],mu,qsum)
    one=max(one,abs(F0));assert abs(F0)<1e-12
    metrics(k,mu,qpal)
direction=np.array([1,2,3])/sqrt(14)
rows=[]
for r in [.8,.4,.2,.1,.05,.025,.0125]:
    a,b=metrics(r*direction,.3,qsum)[2],metrics(r*direction,.3,qpal)[2]
    rows.append([r,a,b])
slope2=linregress(np.log([x[0] for x in rows[1:5]]),np.log([abs(x[1]) for x in rows[1:5]])).slope
slope4=linregress(np.log([x[0] for x in rows[1:5]]),np.log([abs(x[2]) for x in rows[1:5]])).slope
print(json.dumps({'random_cases':300,'max_eikonal_identity_residual':maxres,'max_axis_clock_residual':one,'slopes':[slope2,slope4],'rows':rows,'compensation_cost':{'coefficients':[1]*4+[-2]+[1]*4,'net':6,'absolute':10,'speed_ratio':.6}},indent=2))
# Coherent clock probe on a packet with equal +/- momentum, not a classical trajectory.
k=.8; mu=.3; eps=1.e-6; N=64
S=[]
for kk in [k,-k]:
    a,_=qsum([kk,0,0]);c,s=np.cos(mu),np.sin(mu);d=a[0];n=a[1:];U=c*d*I4-1j*(c*sum(n[i]*gam[i] for i in range(3))+s*beta)
    om=np.arccos(c*d); A=(1j*(U-c*d*I4)).real # not used for state
    H=(c*sum(n[i]*gam[i] for i in range(3))+s*beta)/np.sin(om)
    P=(I4+H)/2
    vals,vecs=np.linalg.eigh(P);u=vecs[:,-1]
    Uc=expm(-1j*eps*beta)@U
    amp=np.vdot(np.linalg.matrix_power(U,N)@u,np.linalg.matrix_power(Uc,N)@u)
    S.append(amp)
f=np.mean(S); rr,vv,_,_=metrics([k,0,0],mu,qsum)
assert abs(-np.angle(f)/(eps*N)-rr)<1e-5
print(json.dumps({'standing_packet':{'mean_group_velocity':0,'individual_speed':abs(vv[0]),'phase_clock_rate':-np.angle(f)/(eps*N),'predicted_clock_rate':rr,'visibility':abs(f),'ticks':N,'coupling':eps}},indent=2))

# Optimal signed coefficient exchange budget at fixed maximum step magnitude m.
for m in [2,3,4,5]:
    coeff=([1]*(m**3//2)+[-m]+[1]*(m**3//2)) if m%2==0 else ([1]*m**3+[-m,-m]+[1]*m**3)
    assert coeff==coeff[::-1] and sum(n**3 for n in coeff)==0
    cost=sum(abs(n) for n in coeff); net=sum(coeff); assert abs(net/cost-(m*m-1)/(m*m+1))<1e-15
    E=metrics(.2*direction,.3,lambda k:composite(k,coeff))[2]
    print("optimal signed budget",m,"net",net,"cost",cost,"rate",net/cost,"eikonal",E)
