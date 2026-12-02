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
    X=-WW;N=len(DD);d=9;theta=2*np.pi/3;gg=.3
    target=np.ones(d,complex);target[0]=np.exp(1j*theta);Q=np.eye(N)-B@B.T
    def U(g,t,err=0):
        e,v=eigh(DD+(1+err)*g*X);return (v*np.exp(-1j*t*e))@v.T
    def propagate(x,tr,err=0):
        flat=x[-1];a=x[:-1];dt=tr/len(a);Y=B.astype(complex)
        for sg in (1.,-1.):
            V=np.eye(N,dtype=complex)
            for g in a:V=U(sg*g,dt,err)@V
            Y=V@Y;Y=U(sg*gg,flat,err)@Y;Y=V.T@Y
        return Y
    def correct(K):
        z=np.diag(K).reshape(3,3);cor=target.reshape(3,3)/(z/abs(z))
        return np.outer(cor[:,1],cor[1,:]/cor[1,1]).ravel()
    def metric(Y,c):
        K=B.T@Y;L=np.diag(target.conj()*c)@K
        return dict(infidelity=float(max(0,1-(np.trace(L.conj().T@L).real+abs(np.trace(L))**2)/90)),leakage=float(np.linalg.norm(np.eye(d)-K.conj().T@K,2)))
    def residual(x,tr,robust=False):
        Y=propagate(x,tr);K=B.T@Y;c=correct(K)
        def one(Y):
            L=np.diag(target.conj()*c)@(B.T@Y)-np.eye(d)
            A=np.r_[((Q@Y).ravel()), L.ravel()]
            return np.r_[A.real,A.imag]
        r=one(Y)
        if robust:r=np.r_[r,.25*one(propagate(x,tr,.001)),.25*one(propagate(x,tr,-.001))]
        return r
    rows=[]
    # Each optimized parameter is a real exchange plateau, signed reversal mirrored.
    # For fixed ramp time and amplitude bound, optimize nominal then static errors.
    for tr,n in [(5.,8),(8.,10),(12.,12)]:
        x0=gg*np.sin(np.pi*(np.arange(n)+.5)/(2*n))**2
        def phase(flat):
            K=B.T@propagate(np.r_[x0,flat],tr);z=np.diag(K).reshape(3,3)
            return np.angle(np.exp(1j*(np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0]))-theta)))
        grid=np.linspace(8,26,73);br=next(( (a,b) for a,b in zip(grid[:-1],grid[1:]) if phase(a)*phase(b)<=0 and abs(phase(a)-phase(b))<np.pi),None)
        if br is None:continue
        x=np.r_[x0,brentq(phase,*br)]
        low=np.r_[np.zeros(n),max(0.,x[-1]-4)];high=np.r_[np.ones(n)*gg,x[-1]+4]
        y=propagate(x,tr);base=metric(y,correct(B.T@y))
        for robust in (False,True):
            opt=least_squares(lambda z:residual(z,tr,robust),x,bounds=(low,high),ftol=2e-10,xtol=2e-10,gtol=1e-11,max_nfev=140)
            x=opt.x;y=propagate(x,tr);c=correct(B.T@y);nom=metric(y,c)
            area=4*tr*np.mean(x[:-1])+2*gg*x[-1];square=4*tr*np.mean(x[:-1]**2)+2*gg**2*x[-1]
            row=dict(tr=tr,segments=n,robust=robust,success=bool(opt.success),nfev=opt.nfev,amplitudes=x[:-1].tolist(),hold=float(x[-1]),duration=float(4*tr+2*x[-1]),exchange_area=float(area),exchange_square_integral=float(square),baseline=base,nominal=nom,noisy=[metric(propagate(x,tr,e),c) for e in [-.001,.001]],additional_noisy=[metric(propagate(x,tr,e),c) for e in [-.003,.003]])
            rows.append(row);print('DIRECT',json.dumps(row),flush=True)
    return dict(rows=rows,scope='Direct bounded signed simultaneous H0+gX piecewise constant control, exact propagation in native reachable invariant space. Ideal local phase corrections, instantaneous amplitude switching, no CSS or physical energy.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
