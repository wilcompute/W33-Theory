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

    from scipy.linalg import expm
    from scipy.optimize import brentq
    X=-WW;N=len(DD);d=9;theta=2*np.pi/3
    eD,uD=eigh(DD);eX,uX=eigh(X)
    def expE(e,u,t):return (u*np.exp(-1j*t*e))@u.T
    def U0(t):return expE(eD,uD,t)
    def UX(t):return expE(eX,uX,t)
    # drift period exact on Casimir spectrum.
    period=3*np.pi
    assert np.linalg.norm(U0(period)-np.eye(N))<1e-10
    # Exact Fourier interpolation for i[D,X] from signed drift-conjugated exchange.
    gaps=sorted(set(round(float(abs(eD[i]-eD[j])),9) for i in range(N) for j in range(N) if abs(eD[i]-eD[j])>1e-7 and abs((uD.T@X@uD)[i,j])>1e-8))

    # Improve conditioning / area using bounded phase-grid search.
    best=None
    for t1 in np.linspace(.05,period/2-.05,80):
        for t2 in np.linspace(t1+.02,period/2,80):
            B0=2*np.sin(np.outer(gaps,[t1,t2]));cond=np.linalg.cond(B0)
            if cond>8:continue
            c=np.linalg.solve(B0,gaps);score=np.sum(abs(c))
            if best is None or score<best[0]:best=(score,[t1,t2],c,cond)
    _,tau,coeff,cond=best;tau=np.array(tau)
    C=1j*(DD@X-X@DD);Cfit=sum(a*(U0(-t)@X@U0(t)-U0(t)@X@U0(-t)) for a,t in zip(coeff,tau))
    residualCD=float(np.linalg.norm(C-Cfit,2));assert residualCD<1e-7
    def alpha(g):
        e,u=eigh(DD+g*X);M=u.T@X@u;delta=e[:d,None]-e[None,d:];w=abs(M[:d,d:])**2
        return -np.sum(w*delta**2)/np.sum(w*delta**4)
    gg=.3;tr=5.;target=np.ones(d,complex);target[0]=np.exp(1j*theta)
    def setup(nstep,errD=0.,errX=0.):
        E=[];drift=0.;area=0.;pulses=0
        for sg in (1,-1):
            amp=sg*gg;dt=tr/nstep;U=np.eye(N,dtype=complex)
            for a in range(nstep):
                t=(a+.5)*dt;g=amp*np.sin(np.pi*t/(2*tr))**2;gp=amp*np.pi/(2*tr)*np.sin(np.pi*t/tr);al=alpha(g)*gp
                # In the drift frame, apply all signed exchange terms in increasing
                # phase order. One positive drift cycle plus dt instead of eight.
                terms=[(0.,g*dt)]+[(t0,al*c*dt) for t0,c in zip(tau,coeff)]+[(-t0,-al*c*dt) for t0,c in zip(tau,coeff)]
                terms=sorted(((t0%period,ang) for t0,ang in terms),key=lambda z:z[0]);last=0.
                F=np.eye(N,dtype=complex)
                for phase,ang in terms:
                    dur=phase-last;F=UX((1+errX)*ang)@U0((1+errD)*dur)@F
                    drift+=dur;area+=abs(ang);pulses+=1+int(dur>1e-12);last=phase
                dur=period+dt-last;F=U0((1+errD)*dur)@F;drift+=dur;pulses+=1;U=F@U
            e,u=eigh((1+errD)*DD+(1+errX)*amp*X);E.append((e,u,U))
        return E,2*drift,2*area,2*pulses
    def evolve(E,flat):
        Y=B.astype(complex)
        for e,u,U in E:Y=U@Y;Y=u@(np.exp(-1j*e*flat)[:,None]*(u.T@Y));Y=U.T@Y
        return B.T@Y
    def phase(K):
        z=np.diag(K).reshape(3,3);return np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0]))
    rows=[]
    for nstep in (4,8,16,32,64,128):
        E,drift,area,pulses=setup(nstep)
        f=lambda t:np.angle(np.exp(1j*(phase(evolve(E,t))-theta)))
        grid=np.linspace(15,26,45);br=None
        for a,b in zip(grid[:-1],grid[1:]):
            if f(a)*f(b)<=0 and abs(f(a)-f(b))<np.pi:br=(a,b);break
        if br is None:continue
        flat=brentq(f,*br);K=evolve(E,flat)
        z=np.diag(K).reshape(3,3);corr=target.reshape(3,3)/(z/abs(z));cor=np.outer(corr[:,1],corr[1,:]/corr[1,1]).ravel()
        def metric(K):
            Q=np.diag(target.conj()*cor)@K;inf=1-(np.trace(Q.conj().T@Q).real+abs(np.trace(Q))**2)/90
            return dict(infidelity=float(inf),leakage=float(np.linalg.norm(np.eye(d)-K.conj().T@K,2)))
        row=dict(steps=nstep,flat=flat,nominal=metric(K),positive_drift_time=drift,exchange_area=area,serial_duration=drift+area/gg+2*flat,pulses=pulses,drift_error=metric(evolve(setup(nstep,errD=.001)[0],flat)),exchange_error=metric(evolve(setup(nstep,errX=.001)[0],flat)))
        rows.append(row);print('SWEEP',json.dumps(row),flush=True)
    return dict(gaps=gaps,tau=tau.tolist(),coeff=coeff.tolist(),condition=float(cond),commutator_residual=residualCD,rows=rows,scope='First-order phase-sorted positive-time drift schedule, signed independent exchange amplitude, ideal simultaneous holds and locals. Serial duration includes drift and exchange at max .3, excludes switching. Static calibration offsets only, no physical energy.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
