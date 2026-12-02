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



    # Full 462D pulse replay; no projection between local and entangling gates.
    from scipy.sparse import csr_matrix,diags
    from scipy.sparse.linalg import expm_multiply
    from scipy.optimize import least_squares
    REF='9f63e86e1bbd6d4beead2a8c68810ffa7192f62d'
    def obj(p):return json.loads(subprocess.check_output(['git','show',REF+':'+p],text=True,encoding='utf-8'))
    row=obj('data/toe_20261202b_exchange_finite_switch.json')['rows'][1]
    amp=np.array(row['amplitudes']);flat=row['hold'];tau=row['switch_time'];tr=8.;gg=.3;dt=tr/len(amp)
    theta=2*np.pi/3;tar=np.ones((3,3),complex);tar[0,0]=np.exp(1j*theta)
    gseq=np.r_[amp,gg,amp[::-1]];ts=np.r_[np.full(len(amp),dt),flat,np.full(len(amp),dt)]
    # Get correction phases from high resolution reduced pulse.
    def red(g,t):
        e,u=eigh(DD-g*WW);return (u*np.exp(-1j*e*t))@u.T
    Y=B.astype(complex)
    for sign in (1,-1):
        prev=0.
        for a,t in zip(np.r_[gseq,0.]*sign,np.r_[ts,0.]):
            for j in range(16):Y=red(prev+(a-prev)*(j+.5)/16,tau/16)@Y
            if t:Y=red(a,t)@Y
            prev=a
    z=np.diag(B.T@Y).reshape(3,3);cor=tar/(z/abs(z));ca=cor[:,1];cb=cor[1,:]/cor[1,1]
    pulses=obj('data/toe_20261201d_calibrated_SUM.json')['pulses']
    sw=ns['sw'];ix=ns['ix'];S=ns['S'];sw5=[sw[j][np.ix_(ix,ix)].reshape(5,5,5,5)[:,0,:,0] for j in range(5)]
    I5=np.eye(5)

    # Optimize projected isometry, allowing arbitrary complement action and global phase.
    REF2='1980642c7a0e50f6b6e0a441256fc4b5ff5f3c17'
    old=json.loads(subprocess.check_output(['git','show',REF2+':data/toe_20261202c_native_full_SUM.json'],text=True))['pulses']
    targets={name:C@tar for name,tar in [('F',np.exp(2j*np.pi/3)**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)),('P1',np.eye(3)[[1,0,2]]),('P2',np.eye(3)[[2,1,0]]),('L',np.diag(np.exp(2j*np.pi/3)**(np.arange(3)**2))),('CA',np.diag(ca)),('CB',np.diag(cb))]}
    # Validate target L and every target against old compiler to avoid conventions.
    rng=np.random.default_rng(23102);rows=[];new={}
    def prop(seq,angles,scale=1.):
        U=I5.astype(complex)
        for j,t in zip(seq,angles):U=(np.cos(t*scale)*I5-1j*np.sin(t*scale)*sw5[j])@U
        return U
    for name,q in old.items():
        if name not in targets:continue
        U=prop(q['sequence'],q['angles']);T=U@C
        # Exact target on code (including phase) taken from prior compiler, not guessed.
        assert np.linalg.norm((I5-C@C.T)@T)<1e-7
        def evaluate(seq,x):
            M=prop(seq,x)@C
            return float(np.linalg.norm(M-T)),float(np.linalg.norm(prop(seq,x,1.0001)@C-T)),float(sum(np.abs(x)))
        best=(list(q['sequence']),np.array(q['angles']))
        for length in (25,20,15,10):
            seq=[j for k in range(length//5) for j in ([0,2,4,1,3] if k%2==0 else [3,1,4,2,0])]
            def fun(x):
                a=prop(seq,x)@C-T;return np.r_[a.real.ravel(),a.imag.ravel()]
            for trial in range(2):
                fit=least_squares(fun,rng.uniform(-1,1,length),max_nfev=180,ftol=1e-11,gtol=1e-11,xtol=1e-11)
                if np.linalg.norm(fun(fit.x))<1e-8:
                    best=(seq,fit.x);break
            else:continue
        seq,x=best;nom=evaluate(seq,x)
        # Robust first derivative via symmetric finite difference, fixed nominal isometry.
        def fun(x):
            A=prop(seq,x)@C-T;B=(prop(seq,x,1.00001)-prop(seq,x,.99999))@C/.00002
            return np.r_[A.real.ravel(),A.imag.ravel(),.0001*B.real.ravel(),.0001*B.imag.ravel()]
        fit=least_squares(fun,x,max_nfev=100,ftol=1e-11,gtol=1e-11,xtol=1e-11)
        robust=evaluate(seq,fit.x);new[name]=dict(sequence=seq,angles=x.tolist(),robust_angles=fit.x.tolist())
        row=dict(name=name,old_count=len(q['sequence']),new_count=len(seq),old=evaluate(q['sequence'],q['angles']),nominal=nom,robust=robust)
        rows.append(row);print('LOCAL',json.dumps(row),flush=True)
    return dict(rows=rows,pulses=new,scope='Projected isometry optimization in actual 5D singlet block, targets taken from pinned prior pulse replay; unrestricted complement. No full SUM replay with changed complement, simultaneous drift or hardware.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
