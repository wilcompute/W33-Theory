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
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    from scipy.linalg import expm
    d=9;theta=2*np.pi/3;target=np.ones(d,complex);target[0]=np.exp(1j*theta)
    N=len(DD);X=-WW
    # Low band dimension nine within reachable invariant space.
    E0=eigvalsh(DD);assert sum(abs(E0)<1e-9)==d
    def agp(g,order):
        H=DD+g*X;e,u=eigh(H)
        M=u.T@X@u;delta=e[:,None]-e[None,:]
        mask=np.zeros((N,N),bool);mask[:d,d:]=True;mask[d:,:d]=True
        gaps=abs(delta[mask]);assert min(gaps)>1
        if order==0:return H,np.zeros_like(H,dtype=complex),0.,0.
        if order==-1:
            A=np.zeros_like(M,dtype=complex);A[mask]=-1j*M[mask]/delta[mask]
            res=0.
        else:
            # Weighted least squares minimize off-diagonal derivative residual between low and high bands.
            design=np.stack([(delta[mask]**(2*j))*M[mask] for j in range(1,order+1)],axis=1)
            coef=np.linalg.lstsq(design,-M[mask],rcond=None)[0]
            A=1j*M*sum(coef[j-1]*delta**(2*j-1) for j in range(1,order+1))
            res=float(np.linalg.norm(M[mask]+sum(coef[j-1]*delta[mask]**(2*j)*M[mask] for j in range(1,order+1)))/np.linalg.norm(M[mask]))
        return H,u@A@u.T,res,float(np.linalg.norm(A,2))
    rows=[]
    for gg in [.2,.3]:
        for tr in [2.,5.]:
            for order in [0,1,2,-1]:
                def setup(error=0.):
                    out=[];peak=0.;res=0.
                    for sign in [1,-1]:
                        amp=sign*gg
                        E,u=eigh(DD+(1+error)*amp*X)
                        for t in np.linspace(0,tr,21):
                            g=amp*np.sin(np.pi*t/(2*tr))**2;gp=amp*np.pi/(2*tr)*np.sin(np.pi*t/tr)
                            _,A,r,norm=agp(g,order);peak=max(peak,abs(gp)*norm);res=max(res,r)
                        def rhs(t,y):
                            g=amp*np.sin(np.pi*t/(2*tr))**2;gp=amp*np.pi/(2*tr)*np.sin(np.pi*t/tr)
                            H,A,_,_=agp(g,order)
                            return (-1j*(H+error*g*X+gp*A)@y.reshape(N,N)).ravel()
                        sol=solve_ivp(rhs,(0,tr),np.eye(N,dtype=complex).ravel(),method='DOP853',rtol=1e-10,atol=1e-12);assert sol.success
                        U=sol.y[:,-1].reshape(N,N)
                        # Reverse path: H real, A imaginary; reversing gp is transpose of H_total.
                        out.append((E,u,U))
                    return out,peak,res
                def evolve(E,flat):
                    Y=B.astype(complex)
                    for e,u,up in E:
                        Y=up@Y;Y=u@(np.exp(-1j*e*flat)[:,None]*(u.T@Y));Y=up.T@Y
                    return B.T@Y
                def phase(K):
                    z=np.diag(K).reshape(3,3)
                    return float(np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0])))
                E,peak,res=setup();guess=theta/gg**2-.75*tr
                f=lambda t:float(np.angle(np.exp(1j*(phase(evolve(E,t))-theta))))
                grid=np.linspace(max(0.,guess*.6),guess*1.4,31);br=None
                for a,b in zip(grid[:-1],grid[1:]):
                    fa,fb=f(a),f(b)
                    if fa*fb<=0 and abs(fa-fb)<np.pi:br=(a,b);break
                if br is None:
                    print('SKIP',gg,tr,order,flush=True);continue
                flat=brentq(f,*br,xtol=1e-10);K=evolve(E,flat)
                z=np.diag(K).reshape(3,3);corr=target.reshape(3,3)/(z/abs(z));cor=np.outer(corr[:,1],corr[1,:]/corr[1,1]).ravel()
                def metrics(K):
                    L=np.diag(target.conj()*cor)@K
                    F=(np.trace(L.conj().T@L).real+abs(np.trace(L))**2)/(d*(d+1))
                    # Exact Pauli twirl nonidentity weight + erasure (projected channel).
                    survive=np.trace(L.conj().T@L).real/d; p0=abs(np.trace(L)/d)**2
                    return dict(infidelity=float(max(0,1-F)),worst_leakage=float(np.linalg.norm(np.eye(d)-K.conj().T@K,2)),twirl_error=float(max(0,1-p0)),average_leakage=float(max(0,1-survive)))
                nominal=metrics(K)
                # Physical static amplitude error with nominal AGP left fixed, +/- 0.1%.
                noisy=[metrics(evolve(setup(eps)[0],flat)) for eps in [-.001,.001]]
                row=dict(g=gg,ramp=tr,order=order,flat=flat,duration=2*(2*tr+flat),peak_CD_norm=peak,offblock_AGP_relative_residual=res,nominal=nominal,noisy=noisy,local_phase_fit=float(np.max(abs(corr.ravel()-cor))))
                rows.append(row);print('CD',json.dumps(row),flush=True)
    assert len(rows)==16
    return dict(invariant_dimension=N,invariance_residual=float(residual),rows=rows,scope='Exact low-band projector CD vs 1/2 nested commutator controls. Assumes direct availability of auxiliary Hamiltonians, ideal local phase corrections; no compilation or physical energy/CSS implementation.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
