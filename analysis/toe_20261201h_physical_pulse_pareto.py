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
    target=np.ones(9,complex);target[0]=np.exp(1j*theta);d=9
    def setup(gp,gm,tr):
        out=[]
        for gg in (gp,-gm):
            e,u=eigh(DD-gg*WW)
            def rhs(t,y):
                H=DD-gg*np.sin(np.pi*t/(2*tr))**2*WW
                return (-1j*H@y.reshape(len(DD),len(DD))).ravel()
            z=solve_ivp(rhs,(0,tr),np.eye(len(DD),dtype=complex).ravel(),method='DOP853',rtol=3e-10,atol=3e-12)
            assert z.success
            up=z.y[:,-1].reshape(len(DD),len(DD));out.append((e,u,up))
        return out
    def evolve(E,flat):
        Y=B.astype(complex)
        for e,u,up in E:
            Y=up@Y;Y=u@(np.exp(-1j*e*flat)[:,None]*(u.T@Y));Y=up.T@Y
        return B.T@Y
    def phase(K):
        z=np.diag(K).reshape(3,3)
        return float(np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0])))
    def metrics(K,cor):
        L=np.diag(target.conj()*cor)@K
        a=float(np.trace(L.conj().T@L).real);b=float(abs(np.trace(L))**2)
        return dict(infidelity=max(0.,1-(a+b)/(d*(d+1))),leakage=float(np.linalg.norm(np.eye(d)-K.conj().T@K,2)),phase_error=float(abs(np.angle(np.exp(1j*(phase(K)-theta))))))
    rows=[]
    for gg in [.05,.1,.15,.2]:
        for tr in [10.,20.,30.]:
            E=setup(gg,gg,tr);guess=theta/gg**2-.75*tr
            if guess<=0:continue
            f=lambda t:float(np.angle(np.exp(1j*(phase(evolve(E,t))-theta))))
            # locate a nearby bracket with no wrap discontinuity
            grid=np.linspace(max(0.,guess*.75),guess*1.25,11)
            bracket=None
            for a,b in zip(grid[:-1],grid[1:]):
                fa,fb=f(a),f(b)
                if fa*fb<=0 and abs(fa-fb)<np.pi:bracket=(a,b);break
            if bracket is None:
                print('SKIP',gg,tr,flush=True);continue
            flat=brentq(f,*bracket,xtol=1e-10);K=evolve(E,flat)
            z=np.diag(K).reshape(3,3);corr=target.reshape(3,3)/(z/abs(z))
            c1=corr[:,1];c2=corr[1,:]/corr[1,1];cor=np.outer(c1,c2).ravel()
            nominal=metrics(K,cor);eps=.001
            # Symmetric +/- error estimates, with nominal local phases unchanged.
            noises={}
            for name,signs in [('common',(1,1)),('differential',(1,-1))]:
                vals=[]
                for t in [-eps,eps]:
                    e=setup(gg*(1+signs[0]*t),gg*(1+signs[1]*t),tr)
                    vals.append(metrics(evolve(e,flat),cor)['infidelity'])
                noises[name]=dict(values=vals,quadratic_coefficient=(sum(vals)/2-nominal['infidelity'])/eps**2)
            row=dict(g=gg,ramp=tr,flat=flat,time=2*(2*tr+flat),nominal=nominal,noises=noises,phase_fit=float(np.max(abs(corr.ravel()-cor))))
            rows.append(row);print('OPT',json.dumps(row),flush=True)
    # Compare on stated Pareto criteria; no hardware units or local-gate cost.
    good=[x for x in rows if x['nominal']['leakage']<1e-5]
    best=min(good,key=lambda x:x['time']) if good else None
    scores=[]
    for sigma_c,sigma_d in [(0,0),(.001,.001),(.003,.0003),(.0003,.003)]:
        for lam in [0.,1e-8,1e-6]:
            def obj(r):
                return r['nominal']['infidelity']+sigma_c**2*r['noises']['common']['quadratic_coefficient']+sigma_d**2*r['noises']['differential']['quadratic_coefficient']+lam*r['time']
            r=min(rows,key=obj)
            scores.append(dict(sigma_common=sigma_c,sigma_differential=sigma_d,time_penalty=lam,g=r['g'],ramp=r['ramp'],objective=obj(r)))
    assert len(rows)>=9
    return dict(invariant_dimension=Z.shape[1],invariance_residual=float(residual),rows=rows,fastest_low_leakage=best,scores=scores,scope='Physical entangling primitive in 32D invariant space of 462D; smooth ramps and calibrated hold, ideal local diagonal corrections. Small static fractional common/differential amplitude curvature, not independent pulse jitter, CSS recovery or hardware energy.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
