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
    e,u=eigh(DD);R=(u*np.exp(-.5j*np.pi*e))@u.T
    E={s:eigh(DD-s*g*WW) for s in (1,-1)}
    def Ustep(t,s):
        e,u=E[s];return (u*np.exp(-1j*t*e))@u.T
    rows=[]
    for k in (0,64,128,256,512,1024,2048,4096,8192,16384,32768):
        Y=B.astype(complex)
        for s in (1,-1):
            if not k:M=Ustep(T,s)
            else:
                h=T/k
                A=Ustep(h/4,s);M=np.linalg.matrix_power(A@R@Ustep(h/2,s)@R.conj().T@A,k)
            Y=M@Y
        K=B.T@Y;z=np.diag(K).reshape(3,3)
        phase=float(np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0])))
        row=dict(subdivisions=k,leakage=float(np.linalg.norm(np.eye(9)-K.conj().T@K,2)),conditional_phase=phase,phase_error=float(abs(np.angle(np.exp(1j*(phase-theta))))),drive_time=2*T,ideal_kicks=4*k)
        rows.append(row);print('FAST',json.dumps(row),flush=True)
    assert abs(rows[-1]['conditional_phase'])<.01 and rows[-1]['leakage']<1e-6
    return dict(invariant_dimension=Z.shape[1],invariance_residual=float(residual),rows=rows,scope='Actual invariant compression of 462D rectangular exchange model; repeated instantaneous Casimir echo kills desired phase in fast limit. Not calibrated smooth schedule.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
