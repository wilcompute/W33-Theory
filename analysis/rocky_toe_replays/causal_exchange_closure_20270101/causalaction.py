"""Real proper-time exchange determinant vs strict causal and thermal comparators."""
import json,math
import numpy as np
import scipy.linalg as la
from scipy.special import zeta
from scipy.sparse import diags,eye,kron,csr_matrix
pi=np.pi
# Exact spatial spectra multiplicities (finite truncation).
def S(d,r=1.,N=500):
    l=np.arange(N,dtype=float)
    return l*(l+d-1)/r**2,{1:np.where(l==0,1.,2.),2:2*l+1,3:(l+1)**2}[d]
def flat(V):
    return [S(1,V**(1/3)/(2*pi))]*3
spaces=[("S3",[S(3)],2*pi**2,6),("S2xS1",[S(2),S(1)],8*pi**2,2),
        ("S2xS1unequal",[S(2,1.5),S(1,.7)],8*pi**2*1.5**2*.7,2/1.5**2)]
def heat(parts,t):
    a=np.ones(len(t),complex)
    for E,m in parts:
        M=np.searchsorted(E,42/t.real.min(),side="right")
        a*=np.exp(-t[:,None]*E[None,:M])@m[:M]
    return a
def walk_det(parts,s,eps):
    # Time line, per unit coordinate duration, Wick-damped oscillator spectrum.
    ans=0j
    nmax=int(np.ceil(32/(s*eps)))+1
    for k in range(1,nmax,256):
        n=np.arange(k,min(k+256,nmax),dtype=float)
        tr=heat(parts,s*(eps+1j)*n)-1
        ans-=np.sum(tr/(n*np.sqrt(4*pi*s*(eps-1j)*n)))
    return ans
def thermal(parts,beta):
    # Positive frequency spectrum of local Klein-Gordon with unit lapse.
    E=np.array([0.]);m=np.array([1.])
    cutoff=40/beta
    for e,mm in parts:
        mask=e<=cutoff**2
        E=(E[:,None]+e[None,mask]).ravel()
        m=(m[:,None]*mm[None,mask]).ravel()
    keep=(E>0)&(E<=cutoff**2)
    x=beta*np.sqrt(E[keep])
    return float(-np.dot(m[keep],np.log1p(-np.exp(-x))))
def proper_time():
    rows=[]
    for nm,parts,V,R in spaces:
        for eps in (.3,.7,1.5):
            a=1/((eps+1j)*np.sqrt(1+eps**2));b=1/np.sqrt(1+eps**2)
            for tau in (.04,.02,.01,.005,.0025):
                L=walk_det(parts,tau,eps)
                F=walk_det(flat(V),tau,eps)
                coef=-(L-F)*16*pi**2*tau*6/(V*R*zeta(2))
                volcoef=-F*16*pi**2*tau*tau/(V*zeta(3))
                rows.append(dict(space=nm,epsilon=eps,s=tau,curvature_coefficient=[float(coef.real),float(coef.imag)],curvature_target=float(b),volume_coefficient=[float(volcoef.real),float(volcoef.imag)],volume_target=[float(a.real),float(a.imag)],curvature_error=float(abs(coef-b)),volume_error=float(abs(volcoef-a))))
    return rows
def causal():
    # Retarded recurrence phi_(t+1) = (2I-dt² L)phi_t - phi_(t-1).
    # Fixed initial data give an explicitly triangular operator; sewing time instead gives loops.
    rows=[]
    for nx in (4,6,9):
      L=2*np.eye(nx)-np.roll(np.eye(nx),1,axis=0)-np.roll(np.eye(nx),-1,axis=0)
      for nt in (5,8,12):
        for dt in (.2,.45,.7):
          A=2*np.eye(nx)-dt*dt*(L+.4*np.eye(nx))
          W=np.zeros((nx*nt,nx*nt))
          for t in range(1,nt):
            W[t*nx:(t+1)*nx,(t-1)*nx:t*nx]=A
            if t>=2:W[t*nx:(t+1)*nx,(t-2)*nx:(t-1)*nx]=-np.eye(nx)
          assert np.all(np.linalg.matrix_power(W,nt)==0)
          ret=np.eye(nx*nt)-W
          sign,ld=np.linalg.slogdet(ret)
          assert sign==1 and abs(ld)<1e-9 and np.all(ret.diagonal()==1)
          # Finite-grid retarded influence cannot escape one link per tick.
          response=la.solve_triangular(ret,np.eye(nx*nt)[:,0],lower=True,unit_diagonal=True)
          for t in range(nt):
            for x in range(nx):
              if min(x,nx-x)>t:assert response[t*nx+x]==0
          # A sewn periodic time operator includes backwards wrap links only as a boundary condition.
          Wp=np.zeros_like(W)
          for t in range(nt):
            Wp[t*nx:(t+1)*nx,((t-1)%nt)*nx:((t-1)%nt+1)*nx]=A
            Wp[t*nx:(t+1)*nx,((t-2)%nt)*nx:((t-2)%nt+1)*nx]=-np.eye(nx)
          P=np.eye(nx*nt)-Wp
          sp,lp=np.linalg.slogdet(P)
          # A sewing determinant is a function of oscillator frequencies, not retarded data alone.
          lam=np.linalg.eigvalsh(L+.4*np.eye(nx))
          pred=sum(np.log(abs(2*np.cos(2*pi*k/nt)-(2-dt*dt*lam))) .sum() for k in range(nt))
          assert abs(lp-pred)<1e-6
          rows.append(dict(nx=nx,nt=nt,dt=dt,det_retarded=1,periodic_logabsdet=float(lp),periodic_sign=float(sp),sewn_prediction=float(pred)))
    return rows
def thermal_rows():
    rows=[]
    # Use S3 exactly and product spaces; equal-volume flat removes Stefan term.
    for nm,parts,V,R in [("S3",[S(3,N=10000)],2*pi*pi,6),("S3r2",[S(3,2,N=20000)],16*pi*pi,1.5),("S2xS1",[S(2,N=2200),S(1,N=2200)],8*pi*pi,2)]:
      for b in ((.16,.08,.04,.02,.01,.005) if nm.startswith("S3") else (.16,.08,.04,.02)):
        T=thermal(parts,b);F=V*zeta(4)/(pi*pi*b**3)
        coefficient=(T-F)*24*pi*pi*b/(V*R*zeta(2))
        rows.append(dict(space=nm,beta=b,curvature_ratio=float(coefficient),curvature_target=1.,free_energy_curvature_scaled=float(-(T-F)*b/(V*R)),free_energy_target=-1/144))
    return rows
def in_in():
    # Exact two-history coherent-state influence generating functional.
    # Verify with actual truncation of the oscillator raising/lowering matrices.
    rows=[]
    N=24
    annih=np.diag(np.sqrt(np.arange(1,N)),1)
    vac=np.zeros(N,complex);vac[0]=1
    nx=6;L=2*np.eye(nx)-np.roll(np.eye(nx),1,axis=0)-np.roll(np.eye(nx),-1,axis=0)+.7*np.eye(nx)
    lam,Q=np.linalg.eigh(L);omega=np.sqrt(lam)
    for t in (.25,1.,2.):
      for src,dst in ((0,0),(0,1),(0,3),(2,5)):
       for f,delta in ((.3,.11),(-.5,.2)):
        earlier=1.+0j;future=1.+0j;equal=1.+0j
        for m,w in enumerate(omega):
          q=(annih+annih.T)/np.sqrt(2*w)
          qt=(np.exp(-1j*w*t)*annih+np.exp(1j*w*t)*annih.T)/np.sqrt(2*w)
          U=la.expm(1j*f*Q[src,m]*q)
          V=la.expm(1j*delta*Q[dst,m]*qt)
          # Earlier common source, later branch difference.
          earlier*=np.vdot(vac,U.conj().T@V@U@vac)
          # Future common source appears identically on both branches, cancels.
          Ulate=la.expm(1j*f*Q[src,m]*qt)
          Vearly=la.expm(1j*delta*Q[dst,m]*q)
          future*=np.vdot(vac,Ulate.conj().T@Ulate@Vearly@vac)
          equal*=np.vdot(vac,(V@U).conj().T@(V@U)@vac)
        ret=float(np.dot(Q[src]*Q[dst],np.sin(omega*t)/omega))
        noise=float(np.dot(Q[dst]**2,1/(4*omega)))
        pred=np.exp(1j*delta*f*ret-delta**2*noise)
        pred_future=np.exp(-delta**2*noise)
        assert abs(earlier-pred)<1e-11 and abs(future-pred_future)<1e-11 and abs(equal-1)<1e-11
        rows.append(dict(t=t,src=src,dst=dst,f=f,delta=delta,retarded=ret,phase=float(np.angle(earlier)),predicted_phase=float(delta*f*ret),future_phase=float(np.angle(future)),equal_residual=float(abs(equal-1)),amplitude_error=float(abs(earlier-pred))))
    return rows
def run():
    return dict(noncausal_proper_time_rows=proper_time(),strict_causal_rows=causal(),thermal_rows=thermal_rows(),in_in_rows=in_in(),causal_constraint='strict forward transfer is nilpotent; no closed determinant terms')
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
