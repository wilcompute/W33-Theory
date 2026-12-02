"""Native half-frequency refinement charts; physical Casimir-parity and leakage audit.
Run from repository root. Read source from the pinned revision and check imported
native modules/data against that revision. No writes to the primary checkout."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json,subprocess,sys
from pathlib import Path
from scipy.linalg import eigh,eigvalsh
ROOT=Path.cwd();sys.path.insert(0,str(ROOT/'analysis'))
BASE='6a6162bdbc74fce8a879c213f10c8f2563b886c1'
def source(p):return subprocess.check_output(['git','show',BASE+':'+p],text=True,encoding='utf-8')
def blob(p):return subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip()
def check(p):
    p=Path(p).relative_to(ROOT).as_posix()
    actual=subprocess.check_output(['git','hash-object',p],text=True).strip()
    if actual!=blob(p):
        # Git autocrlf can change raw bytes, hash-object applies clean filters.
        raise RuntimeError('Dependency differs from baseline: '+p)
def exchange():
    # Execute only construction, from immutable git objects.
    p='analysis/toe_20261201_virtual_exchange_entangler.py'
    p0='analysis/toe_20261201_native_vm_compiler.py'
    # Replace the one nested local source read with the pinned content.
    src=source(p).split('e,U=eigh(eff);rows=[]')[0]
    src=src.replace("f.read_text().split('out=[]\\nfor n in [6,9,12,15]')[0]","source(p0).split('out=[]\\nfor n in [6,9,12,15]')[0]")
    ns=dict(__file__=str(ROOT/p),source=source,p0=p0)
    exec(compile(src,p,'exec'),ns)
    H0=ns['H0'];P=ns['P'];V=ns['V'];n=len(H0);W=V-2*np.eye(n)/3
    D=np.diag(H0);I=np.eye(n);R=np.exp(-.5j*np.pi*H0)
    # Casimir echo realizes a minus sign specifically on code->adjoint transitions.
    Q=I-P@P.T;leak=Q@W@P;echo=Q@((R[:,None]*W*R.conj()[None,:])+W)@P
    assert np.linalg.norm(echo)<1e-10 and np.linalg.norm(leak)>0
    levels,counts=np.unique(np.round(H0,12),return_counts=True)
    # Full 462D finite duration pulses, no intermediate projection.
    # Compare a conventional echo (no extra parity) to finite physical free-evolution
    # Casimir kicks: two opposite sign drift kicks (negative drift is an assumption).
    g=.05;theta=2*np.pi/3;T=theta/g**2
    # first-order cancellation of virtual leakage also cancels virtual desired interaction
    # in fast echo; test at fixed total drive duration, and compare conditional phase.
    A=ns['A'];a,U=eigh(A.reshape(5,5,5,5)[:,0,:,0]);plus=np.where(a>.5)[0];minus=np.where(a<-.5)[0]
    one,many=(plus,minus) if len(minus)>=2 else (minus,plus)
    C=U[:,np.r_[one[:1],many[:2]]];P9=P@np.kron(C,C)
    from scipy.linalg import svd
    # Krylov invariant subspace of the actual full 462D operators.
    Z=P9.copy()
    while True:
        J=np.c_[D@Z,W@Z];J-=Z@(Z.T@J);J-=Z@(Z.T@J)
        u,ss,_=svd(J,full_matrices=False);u=u[:,ss>1e-9]
        if not u.shape[1]:break
        Z=np.c_[Z,u]
    DD=Z.T@D@Z;WW=Z.T@W@Z;B=Z.T@P9
    residual=max(np.linalg.norm(D@Z-Z@DD),np.linalg.norm(W@Z-Z@WW))
    assert residual<1e-8


    from scipy.optimize import least_squares,brentq
    X=-WW;N=len(DD);d=9;theta=2*np.pi/3;gg=.3;tr=8.
    x0=np.r_[[.014699622634606696,.033728732447308965,.07391211938927633,.10334476272016194,.16011330851898214,.17785688722195853,.2366312721775738,.245284393668021,.2843470067422966,.28702903375921],17.197719022387297]
    target=np.ones(d,complex);target[0]=np.exp(1j*theta);Q=np.eye(N)-B@B.T
    def U(g,t):
        e,v=eigh(DD+g*X);return (v*np.exp(-1j*t*e))@v.T
    def ramp(g0,g1,tau,ns):
        V=np.eye(N,dtype=complex)
        if tau:
            for j in range(ns):
                V=U(g0+(g1-g0)*(j+.5)/ns,tau/ns)@V
        return V
    def Yfun(x,tau,ns=8,noise=None):
        # Each sign has n up plateaus, hold, n down plateaus. Noise independent
        # on physical plateaus, transitions interpolate between actual amplitudes.
        Y=B.astype(complex);dt=tr/(len(x)-1);n=len(x)-1
        for sign in (1.,-1.):
            g=np.r_[x[:-1],gg,x[-2::-1]]*sign;dur=np.r_[np.repeat(dt,n),x[-1],np.repeat(dt,n)]
            if noise is not None:g=g*(1+noise[:len(g)]);noise=noise[len(g):]
            prev=0.
            for a,t in zip(g,dur):
                Y=ramp(prev,a,tau,ns)@Y;Y=U(a,t)@Y;prev=a
            Y=ramp(prev,0.,tau,ns)@Y
        return Y
    def correction(Y):
        z=np.diag(B.T@Y).reshape(3,3);c=target.reshape(3,3)/(z/abs(z));return np.outer(c[:,1],c[1,:]/c[1,1]).ravel()
    def metric(Y,c):
        K=B.T@Y;L=np.diag(target.conj()*c)@K
        survive=np.trace(L.conj().T@L).real/d;p0=abs(np.trace(L)/d)**2
        return dict(infidelity=float(max(0,1-(survive+d*p0)/(d+1))),leakage=float(np.linalg.norm(np.eye(d)-K.conj().T@K,2)),twirl_error=float(max(0,1-p0)),average_leakage=float(max(0,1-survive)))
    def res(x,tau):
        Y=Yfun(x,tau);c=correction(Y);L=np.diag(target.conj()*c)@(B.T@Y)-np.eye(d)
        z=np.r_[(Q@Y).ravel(),L.ravel()];return np.r_[z.real,z.imag]
    def phase(x,tau):
        z=np.diag(B.T@Yfun(x,tau)).reshape(3,3);return np.angle(np.exp(1j*(np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0]))-theta)))
    rows=[];rng=np.random.default_rng(8761);n=len(x0)-1;noise=rng.normal(0,.001,size=(32,2*(2*n+1)))
    def costs(x,tau):
        g=np.r_[0.,x[:-1],gg,x[-2::-1],0.];dt=tr/n
        area=4*tr*np.mean(x[:-1])+2*gg*x[-1]+tau*sum(g[:-1]+g[1:])
        sq=4*tr*np.mean(x[:-1]**2)+2*gg**2*x[-1]+2*tau/3*sum(g[:-1]**2+g[:-1]*g[1:]+g[1:]**2)
        return dict(duration=4*tr+2*x[-1]+2*(2*n+2)*tau,exchange_area=float(area),exchange_square_integral=float(sq))
    for tau in (0,0.02,):
        x=x0.copy()
        x[-1]=brentq(lambda flat:phase(np.r_[x[:-1],flat],tau),x0[-1]-3,x0[-1]+1)
        y=Yfun(x,tau);c=correction(y);before=metric(y,c)
        if tau:
            lo=np.r_[np.zeros(n),x[-1]-2];hi=np.r_[np.full(n,gg),x[-1]+2]
            opt=least_squares(lambda z:res(z,tau),x,bounds=(lo,hi),ftol=1e-9,gtol=1e-10,xtol=1e-9,max_nfev=50)
            x=opt.x
        # finer switch integration for replay; compare midpoint refinement.
        y=Yfun(x,tau,32);c=correction(y);nom=metric(y,c);integ=float(np.linalg.norm(y-Yfun(x,tau,16)))
        noisy=[metric(Yfun(x,tau,8,a.copy()),c) for a in noise]
        row=dict(switch_time=tau,before_reopt=before,nominal=nom,integration_difference=integ,amplitudes=x[:-1].tolist(),hold=float(x[-1]),**costs(x,tau),noise_count=len(noisy),noise_mean={k:float(np.mean([a[k] for a in noisy])) for k in noisy[0]},noise_max={k:float(max(a[k] for a in noisy)) for k in noisy[0]})
        rows.append(row);print('SLEW',json.dumps(row),flush=True)
    return dict(rows=rows,scope='Finite linear switch duration inserted at each transition, native signed H0+gX, exact midpoint product approximation and reoptimized amplitudes. 32 independent Gaussian fractional plateau jitter samples (sigma=.001), ideal local corrections; no hardware energy or physical CSS recovery.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
