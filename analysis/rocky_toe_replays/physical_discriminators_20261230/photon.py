#!/usr/bin/env python3
"""Compact neutral dressing, native reciprocal polaritons, and sharp transfer spectral test."""
import numpy as np
import scipy.linalg as la
import json, math
from itertools import product
rng=np.random.default_rng(13152)
# Exact local compact unitary: square plaquette, charge-zero gauge states E=m times its four boundary signs.
def compact(g,Omega,U,K,N,M=8):
    m=np.arange(-M,M+1);d=len(m)
    S=np.diag(np.ones(d-1),-1) # S|m>=|m+1>
    H=2*U*np.diag(m*m)+K*(np.eye(d)-(S+S.T)/2)
    O=(S-S.T)/(2j)
    a=np.diag(np.sqrt(np.arange(1,N)),1)
    X=(a+a.T)/np.sqrt(2*Omega)
    e,V=la.eigh(H)
    # normalized symmetric oscillator X=sum_s x_e/2; each individual neutral link oscillator has frequency Omega.
    D=la.block_diag(*[la.expm(1j*2*g*t*X) for t in m])
    H0=np.kron(H,np.eye(N))+np.kron(np.eye(d),Omega*np.diag(np.arange(N)))
    Hg=D@H0@D.conj().T
    Op=np.kron(O,np.eye(N))
    Od=D.conj().T@Op@D
    Z=Od[::N,::N]
    alpha=np.exp(-g*g/Omega) # mean exp(i*2g X), vacuum variance 1/(2Omega)
    projection=float(np.linalg.norm(Z-alpha*O))
    # compare finite matrix conjugation to independent spectral calculation.
    E,W=la.eigh(Hg)
    err=float(np.max(abs(E-np.sort((e[:,None]+Omega*np.arange(N)).ravel()))))
    g0=np.kron(V[:,0],np.eye(N)[:,0]);G=D@g0
    assert np.linalg.norm(Hg@G-e[0]*G)<2e-10
    fullw=abs(W.conj().T@Op@G)**2
    purew=abs(V.conj().T@O@V[:,0])**2
    # exact below Omega: sector no oscillator excitations; compare several low energy moments, including n=0.
    werr=0.
    for p in [0,1,2,3]:
        ecut=Omega-1e-8
        f=np.sum(fullw[(E-e[0])<ecut]*(E[(E-e[0])<ecut]-e[0])**p)
        h=alpha*alpha*np.sum(purew[(e-e[0])<ecut]*(e[(e-e[0])<ecut]-e[0])**p)
        werr=max(werr,float(abs(f-h)))
    assert projection<2e-7 and err<1e-10 and werr<1e-5
    return dict(g=g,Omega=Omega,U=U,K=K,rotor_dim=d,oscillator_dim=N,projection_residual=projection,unitary_spectrum_residual=err,low_spectral_moment_residual=werr,pure_gap=float(e[1]-e[0]),alpha=float(alpha),pure_visible_weight_below_Omega=float(np.sum(purew[(e-e[0])<Omega-1e-8])),dressed_visible_weight_below_Omega=float(np.sum(fullw[(E-e[0])<Omega-1e-8])))
# Full native 7-edge/12-triangle Freudenthal symbol, copied geometric convention from reciprocal_constraints_20261229.
dirs=np.array([[((i>>j)&1) for j in range(3)] for i in range(1,8)])
pairs=[(a,b,a|b) for a in range(1,8) for b in range(1,8) if (a&b)==0]
S=dirs.T@dirs
def symbol(k):
    C=np.zeros((len(pairs),7),complex)
    for i,(a,b,c) in enumerate(pairs):
        C[i,a-1]=1.;C[i,b-1]=np.exp(1j*k@dirs[a-1]);C[i,c-1]=-1.
    d=np.exp(1j*dirs@k)-1.
    assert np.linalg.norm(C@d)<1e-12
    return np.linalg.eigvalsh(C.conj().T@C)
def modes(lam,eps,K,g,Omega,v):
    c2=K/eps;Om2=Omega**2+v*v*lam;G=g*g/eps
    s=Om2+c2*lam+G
    xp=(s+np.sqrt(s*s-4*Om2*c2*lam))/2
    xm=Om2*c2*lam/xp # product stable at small momentum
    zminus=(Om2-xm)/(xp-xm);zplus=1-zminus
    # independent canonical linearization on (A,X,E,pX), real mode.
    H=np.diag([K*lam,Om2+G,1/eps,1.])
    H[1,2]=H[2,1]=-g/eps
    J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
    ev=np.linalg.eigvals(J@H)
    frequencies=np.sort(np.abs(ev.imag))[::2]
    err=float(np.max(abs(frequencies-np.sqrt([xm,xp]))))
    assert min(la.eigvalsh(H))>0 and max(abs(ev.real))<1e-10 and err<2e-10
    # magnetic Matsubara kernel direct dielectric vs residue decomposition.
    rerr=0
    for nu in [.001,.03,.2,1.,6.]:
        a=lam/eps/(nu*nu+c2*lam+G*nu*nu/(nu*nu+Om2))
        b=lam/eps*(zminus/(nu*nu+xm)+zplus/(nu*nu+xp))
        rerr=max(rerr,float(abs(a-b)))
    assert rerr<1e-11 and abs(lam/eps*(zminus/xm+zplus/xp)-1/K)<1e-11
    return np.sqrt(np.array([xm,xp])),np.array([zminus,zplus]),err,rerr
# Discrete time transfer spectral data, including an arbitrary nonnegative contact at E=infinity.
def ratio(E,weights,omega,contact=0):
    a=4*np.sinh(E/2)**2
    v=weights/np.tanh(E/2) # w coth(E/2), normalized static susceptibility contributions
    return (np.sum(v*a/(a+4*np.sin(omega/2)**2))+contact)/(np.sum(v)+contact)
def test_ratio(E,weights,omega,rho,contact=0):
    x=4*np.sin(omega/2)**2
    omega2=2*np.arcsin(np.sqrt(rho*x)/2)
    R1,R2=ratio(E,weights,omega,contact),ratio(E,weights,omega2,contact)
    f=lambda z:z/(rho-(rho-1)*z)
    jex=R2-f(R1)
    assert jex>=-5e-14
    a=4*np.sinh(E/2)**2
    z=a/(a+x);v=weights/np.tanh(E/2);W=np.sum(v)+contact
    var=(np.sum(v*(z-R1)**2)+contact*(1-R1)**2)/W
    vb=rho*rho/(rho-1)*max(0.,jex)
    assert var<=vb+5e-13
    delta=1-R1
    gapbound=2*np.arcsinh(abs(np.sin(omega/2))*np.sqrt((1-delta)/delta))
    assert min(E)<=gapbound+2e-12
    # threshold choose m=2*gapbound: guaranteed low static weight.
    threshold=2*gapbound
    b=x/(4*np.sinh(threshold/2)**2+x)
    lowbound=max(0.,(delta-b)/(1-b))
    actuallow=np.sum(v[E<threshold])/W
    assert actuallow+2e-12>=lowbound
    return dict(R1=float(R1),R2=float(R2),Jensen_excess=float(jex),variance=float(var),variance_bound=float(vb),gap_bound=float(gapbound),threshold=float(threshold),static_low_weight_lower=float(lowbound),static_low_weight_actual=float(actuallow))

def static_check(eps,K,g,Omega,v):
    # Two perpendicular square plaquettes sharing one edge, exact native-style incidence controls.
    cycles=[[(0,0,0),(1,0,0),(1,1,0),(0,1,0)],[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]]
    verts=sorted(set(sum(cycles,[])))
    edges=sorted(set(tuple(sorted((u,w))) for cy in cycles for u,w in zip(cy,cy[1:]+cy[:1])))
    D=np.zeros((len(verts),len(edges)));C=np.zeros((2,len(edges)))
    for j,(u,w) in enumerate(edges):D[verts.index(u),j]=-1;D[verts.index(w),j]=1
    for i,cy in enumerate(cycles):
        for u,w in zip(cy,cy[1:]+cy[:1]):C[i,edges.index(tuple(sorted((u,w))))]=1 if u<w else -1
    assert np.max(abs(D@C.T))==0
    n=len(edges);eps_eff=eps+g*g/Omega**2
    G=np.linalg.pinv(D@D.T)
    T=Omega**2*np.eye(n)+v*v*C.T@C
    H=np.block([[np.eye(n)/eps,-g*np.eye(n)/eps],[-g*np.eye(n)/eps,T+g*g*np.eye(n)/eps]])
    # independent constrained minimization of electric displacement E and polarization X.
    P=np.hstack([D,np.zeros_like(D)])[:-1]
    A=np.block([[H,P.T],[P,np.zeros((len(verts)-1,len(verts)-1))]])
    errs=[];pol=[]
    for _ in range(64):
        q=rng.integers(-4,5,len(verts)).astype(float);q[-1]=-sum(q[:-1])
        ex=np.linalg.solve(A,np.r_[np.zeros(2*n),q[:-1]])[:2*n]
        h=ex@H@ex/2;want=q@G@q/(2*eps_eff)
        errs.append(abs(h-want));pol.append(np.linalg.norm(-g*D@ex[n:]+g*g/(eps*Omega**2+g*g)*q))
    assert max(errs)<1e-10 and max(pol)<1e-10
    return dict(checks=len(errs),energy_residual=float(max(errs)),bound_charge_residual=float(max(pol)),epsilon_static=eps_eff,physical_residual_charge_fraction=eps/eps_eff)

def main():
    comp=[compact(g,Om,U,K,N) for g in [.2,.6,.9] for Om,U,K,N in [(3.,.55,1.4,18),(6.,.7,2.,20)]]
    random=[]
    for _ in range(256):
        E=rng.uniform(.03,4,rng.integers(1,12));w=rng.uniform(.001,1,len(E))
        random.append(test_ratio(E,w,.05+rng.uniform(0,.5),2.,rng.uniform(0,1)))
    eps,K,Omega,g,v=1.4,1.8,1.3,.9,.6
    speed=np.sqrt(K/eps)*Omega/np.sqrt(Omega**2+g*g/eps)
    nat=[];maxe=maxr=0
    for m in [1,2,4,8,16,32,64,128]:
        k=2*np.pi*np.array([1,2,4])/(15*m)
        lamb=symbol(k)[1:]
        qeff=np.sqrt(k@S@k/8)
        for idx,lam in enumerate(lamb):
            E,Z,e,r=modes(lam,eps,K,g,Omega,v);maxe=max(maxe,e);maxr=max(maxr,r)
            if idx<2:
                # exact Hamiltonian transfer at lattice tick a_t=.4; magnetic covariance w=lam Z/(2 eps E).
                tick=.4
                weights=lam*Z/(2*eps*E)
                stats=test_ratio(tick*E,weights,tick*qeff,2.)
                nat.append(dict(m=m,branch=idx,lambda_=float(lam),qeff=float(qeff),energies=E.tolist(),Z=Z.tolist(),acoustic_speed=float(E[0]/qeff),expected_speed=float(speed),sharpness=stats))
    for i in range(200):
        k=rng.uniform(-np.pi,np.pi,3);lamb=symbol(k)[1:]
        for lam in lamb:
            E,Z,e,r=modes(lam,eps,K,g,Omega,v);maxe=max(maxe,e);maxr=max(maxr,r)
    # Higgs visible gap from previous compact theorem, using weakest permitted positive spectral support as extremal single pole.
    higgs=[]
    for w in [.1,.05,.025,.0125]:
        E=np.array([np.log(2)])
        h=test_ratio(E,np.array([1.]),w,2.)
        higgs.append(dict(omega=w,R1=h['R1'],contrast_upper=1-h['R1']))
    assert abs(nat[-1]['acoustic_speed']/speed-1)<1e-4 and nat[-1]['sharpness']['Jensen_excess']<1e-4
    print(json.dumps(dict(static_coupled_charge=static_check(eps,K,g,Omega,v),compact_dressing=comp,random_spectral_checks=len(random),max_random_variance_slack=float(max(x['variance']-x['variance_bound'] for x in random)),native_modes=nat,native_random_modes=1200,max_canonical_residual=maxe,max_kernel_residual=maxr,Higgs_visible_log2_control=higgs,parameters=dict(epsilon=eps,K=K,Omega=Omega,g=g,v=v,c_eff=speed)),indent=2))
if __name__=='__main__':main()
