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
def native():
    from w33_pass11970_native_wilson_dirac import construction
    from w33_pass11977_native_overlap import clifford
    ed,vol,J,*_=construction();g,g5=clifford();vol=np.asarray(vol,int)
    check(ROOT/'data/w33_pass11956_local_electric_metric.json')
    for mod in list(sys.modules.values()):
        f=getattr(mod,'__file__',None)
        if f and str(ROOT/'analysis').lower() in str(f).lower() and str(f).endswith('.py'):check(Path(f))
    Rspin=1j*g[3]@g5
    sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    rng=np.random.default_rng(6812)
    links=[]
    for e in ed:
        U=np.eye(2,dtype=complex)
        for a,b in zip(rng.uniform(-.003,.003,3),sig):U=U@(np.cos(a)*np.eye(2)+1j*np.sin(a)*b)
        links.append(U)
    assert np.linalg.norm(links[0]@links[1]-links[1]@links[0])>1e-8
    def mats(ax,k,om,dc):
        n=320*dc;I=np.eye(dc);F=np.kron(np.eye(80),np.kron(g5,I))
        fine=np.kron(np.eye(160),np.kron((41-1.5)*g5,I)).astype(complex)
        coarse=np.kron(np.eye(80),np.kron((41-1.5)*g5,I)).astype(complex)
        for c in range(2):
            for e,(v,w) in enumerate(ed):
                z=vol[e].copy();dest=(c+z[ax])%2;z[ax]=(c+z[ax])//2
                T=np.kron(g5@(-10*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))),links[e] if dc==2 else I)*np.exp(1j*k@z)
                a=slice(4*dc*(v+80*c),4*dc*(v+80*c+1));b=slice(4*dc*(w+80*dest),4*dc*(w+80*dest+1))
                fine[a,b]+=T;fine[b,a]+=T.conj().T
                if c==0:
                    a=slice(4*dc*v,4*dc*(v+1));b=slice(4*dc*w,4*dc*(w+1))
                    coarse[a,b]+=T;coarse[b,a]+=T.conj().T
        time=np.kron(np.eye(80),np.kron(g5@(-np.eye(4)+g[3])/2,I))*np.exp(1j*om)
        fine+=np.kron(np.eye(2),time+time.conj().T);coarse+=time+time.conj().T
        A=(fine[:n,:n]+fine[:n,n:]+fine[n:,:n]+fine[n:,n:])/2
        B=(fine[:n,:n]-fine[:n,n:]+fine[n:,:n]-fine[n:,n:])/2
        D=(fine[:n,:n]-fine[:n,n:]-fine[n:,:n]+fine[n:,n:])/2
        return np.block([[A,B],[B.conj().T,D]]),np.block([[coarse,np.zeros_like(F)],[np.zeros_like(F),F]])
    rows=[]
    for dc,ax,k,om in [(1,0,[np.pi,0,0],0.),(1,0,[np.pi,0,0],.84445875),(1,1,[.7,-1.2,2.1],-1.1),(2,0,[np.pi,0,0],.84445875),(2,2,[.3,-.7,2.],-.5)]:
        A,B=mats(ax,np.array(k),om,dc);N=len(A);R=np.kron(np.eye(160),np.kron(Rspin,np.eye(dc)))
        C=R*(-1 if np.sin(om)>=0 else 1)
        H0=np.zeros_like(A);H0[:N//2,:N//2]=np.eye(N//2)
        def pair(H,Q):return H@Q+Q@H
        res=max(np.max(abs(pair(A,C)-2*abs(np.sin(om))*np.eye(N))),np.max(abs(pair(B,C)-2*abs(np.sin(om))*H0)))
        assert res<1e-10
        def gap(H):
            z=eigvalsh(H,subset_by_index=[N//2-1,N//2],check_finite=False);assert z[0]<0<z[1];return float(min(abs(z)))
        ga,gb=gap(A),gap(B)
        bound=min(ga/np.sqrt(1+ga*ga),gb/np.sqrt(1+gb*gb))
        gaps=[gap((1-t)*H+t*C) for H in (A,B) for t in (.25,.5,.75)]
        assert min(gaps)>=bound-1e-8
        row=dict(color=dc,axis=ax,k=k,omega=om,endpoint_gaps=[ga,gb],anticommutator_residual=float(res),conditional_path_gap=float(bound),sample_min=min(gaps))
        rows.append(row);print('NATIVE',json.dumps(row),flush=True)
    return rows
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
    E={s:eigh(D-s*g*W) for s in (1,-1)}
    def Ustep(Y,t,s):
        e,u=E[s];return u@(np.exp(-1j*t*e)[:,None]*(u.T@Y))
    rows=[]
    for k in (0,1,2,4,8,16,32,64,128):
        Y=P9.astype(complex)
        for s in (1,-1):
            if not k:Y=Ustep(Y,T,s)
            else:
                h=T/k
                for j in range(k):
                    Y=Ustep(Y,h/4,s);Y=R.conj()[:,None]*Y
                    Y=Ustep(Y,h/2,s);Y=R[:,None]*Y;Y=Ustep(Y,h/4,s)
        K=P9.T@Y;z=np.diag(K).reshape(3,3)
        phase=float(np.angle(z[0,0]*z[1,1]/(z[0,1]*z[1,0])))
        row=dict(subdivisions=k,leakage=float(np.linalg.norm(np.eye(9)-K.conj().T@K,2)),conditional_phase=phase,phase_error=float(abs(np.angle(np.exp(1j*(phase-theta))))),drive_time=2*T,ideal_kicks=4*k)
        rows.append(row);print('EXCHANGE',json.dumps(row),flush=True)
    return dict(levels=levels.tolist(),counts=counts.tolist(),code_leakage_cancellation=float(np.linalg.norm(echo)),raw_coupling=float(np.linalg.norm(leak)),rows=rows,scope='Actual 462D exchange with rectangular drives and ideal +/- Casimir drift kicks; not calibrated smooth pulses, CSS recovery or energy. Fast toggling may erase virtual entangler.')
if __name__=='__main__':
    a=exchange();print('EXCHANGE_RESULT',json.dumps(a),flush=True)
    b=native();print('RESULT',json.dumps(dict(exchange=a,native=b)),flush=True)
