"""Exact finite-mass compact neutral polarization Ward and twist tests.
Single actual square rotor, all electric cutoffs symmetric; neutral oscillator
basis truncated only numerically. Reports residuals and static charge bounds.
"""
import numpy as np, json, itertools
from scipy.linalg import eigh

def run(M,N,eps,g,Om,K):
    m=np.arange(-M,M+1)
    d=np.diag(2.*m)
    T=np.diag(np.ones(2*M),-1)
    sin=(T-T.T)/(2j); cos=(T+T.T)/2
    w=(Om*Om+g*g/eps)**.5
    a=np.diag(np.sqrt(np.arange(1,N)),1)
    x=(a+a.T)/np.sqrt(2*w)
    p=(a-a.T)*(-1j)*np.sqrt(w/2)
    # Oscillator energy is diagonal at frequency Omega_L.
    I=np.eye(2*M+1); J=np.eye(N)
    E=np.kron(d,J); X=np.kron(I,x)
    B=np.kron(sin,J); C=np.kron(cos,J)
    ee=eps+g*g/Om**2
    Hosc=np.diag(w*(np.arange(N)+.5))
    H=np.kron(d@d/(2*eps)+K*(I-cos),J)-g/eps*np.kron(d,x)+np.kron(I,Hosc)
    ev,V=eigh(H);v=V[:,0];delta=ev[1:]-ev[0];VV=V[:,1:]
    e=VV.conj().T@E@v;b=VV.conj().T@B@v;xx=VV.conj().T@X@v
    c=float(np.vdot(v,C@v).real)
    # λ=4 for normalized square curl mode
    lam=4.
    ward=np.linalg.norm(delta*e-1j*K*np.sqrt(lam)*b)
    # x,p commutator has finite-Fock top-state defects; quantify weighted error.
    osc=np.linalg.norm((w*w-delta*delta)*xx-g/eps*e)
    wE=abs(e)**2;wB=abs(b)**2
    chi=lambda nu: float(np.sum(2*delta*wE/(delta**2+nu**2)))
    SB=lambda nu:float(np.sum(2*delta*wB/(delta**2+nu**2)))
    chis=chi(0.)
    nus=[0.,.1,.4,1.,3.]
    resp=[]
    for nu in nus:
        L=w*w+nu**2
        wt=2*delta/(delta**2+nu**2)
        chixx=float(np.sum(wt*abs(xx)**2))
        chixe=float(np.sum(wt*(xx.conj()*e).real))
        goalxe=g/eps*chi(nu)/L
        goalxx=1/L+(g/eps)**2*chi(nu)/L**2
        dielectric=eps+g*g/(Om*Om+nu*nu)
        assert chi(nu)<=dielectric+1e-7
        resp.append(dict(nu=nu,chiE=chi(nu),SB=SB(nu),ward_error=abs(SB(nu)-c/K+nu**2*chi(nu)/(K*K*lam)),chiXE=chixe,chiXX=chixx,chiXE_error=abs(chixe-goalxe),chiXX_error=abs(chixx-goalxx),dynamic_dielectric_upper=dielectric))
    assert ward<1e-9
    # finite rotor shift loses exact unitarity at truncation boundary;
    # Ward commutator retains its constant-eigenvalue step exactly.
    assert max(z["ward_error"] for z in resp)<1e-10
    assert chis<=ee+1e-8
    # electric twist θ enters E+θ. Original basis oscillator is unchanged.
    def twist(th):
        return eigh(H+(th/eps)*(E-g*X)+th*th/(2*eps)*np.eye(len(H)),subset_by_index=(0,0),eigvals_only=True)[0]
    h=.001
    fd=(twist(h)+twist(-h)-2*ev[0])/h**2
    goal=1/ee-chis/ee**2
    twists=[(th,float(twist(th)-ev[0])) for th in (.25,.5,.75,1.)]
    assert min(f for _,f in twists)>-1e-8
    assert all(f<=th**2/(2*ee)+1e-7 for th,f in twists)
    # Ground support at top truncation edges and oscillator levels.
    amp=v.reshape((2*M+1,N))
    rotor_tail=float(np.sum(abs(amp[[0,-1],:])**2));osc_tail=float(np.sum(abs(amp[:,-2:])**2))
    # Adjacent static pair on square E0 one edge: ||E_L||²=3/4, θ=1/2.
    # Diagonal pair E0 two successive edges: ||E_L||²=1, θ=1.
    charge=[]
    for normL,th in ((.75,.5),(1.,1.)):
        eq=normL/(2*ee)+twist(th)-ev[0]
        charge.append(dict(longitudinal_norm2=normL,theta=th,energy=float(eq),lower=normL/(2*ee),upper=(normL+th**2)/(2*ee)))
    return dict(M=M,N=N,eps=eps,g=g,Omega=Om,K=K,eps_eff=ee,ground=float(ev[0]),gap=float(delta[0]),mag_static=SB(0),cos=c,chi_E=chis,chi_fraction=chis/ee,ward_residual=float(ward),osc_residual=float(osc),twist_curvature_fd=float(fd),twist_curvature_ward=float(goal),twist_curvature_error=float(abs(fd-goal)),twists=twists,charge=charge,frequency=resp,rotor_boundary=rotor_tail,osc_boundary=osc_tail)

def main():
    rows=[]
    for eps,g,Om,K in ((1.4,.0,1.3,.3),(1.4,.9,1.3,.3),(1.4,.9,1.3,1.8),(1.4,.9,1.3,6.),(1.4,.9,1.3,20.),(1.4,2.,1.3,1.8),(1.4,2.,.7,1.8),(1.4,.9,3.,1.8)):
        rows.append(run(9,24,eps,g,Om,K))
    # Check selected strongest twist convergence.
    for eps,g,Om,K in ((1.4,2.,.7,1.8),(1.4,.9,1.3,20.)):
        rows.append(run(12,36,eps,g,Om,K))
    # For all frequencies the Ward follows exact [H,E] and f-sum.
    # Oscillator second-derivative equation and twist FD are convergent, not exact under Fock cutoff.
    print(json.dumps(dict(rows=rows,max_ward=max(r['ward_residual'] for r in rows),max_frequency_error=max(z['ward_error'] for r in rows for z in r['frequency']),max_twist_curvature_error=max(r['twist_curvature_error'] for r in rows)),indent=2))

if __name__=='__main__':main()
