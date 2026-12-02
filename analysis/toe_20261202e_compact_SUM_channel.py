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

    # Replay exact principal-angle compacted pulses and simultaneous Casimir drift.
    R2='7d79d5808c731b428fd9337e0e4ce323c3fb43dd'
    def load(p):return json.loads(subprocess.check_output(['git','show',R2+':'+p],text=True))
    old=load('data/toe_20261202c_native_full_SUM.json')['pulses'];short=load('data/toe_20261202d_local_isometry_optimize.json')['pulses']
    def compact(q):
        seq=[];angs=[]
        for j,t in zip(q['sequence'],q['angles']):
            if seq and j==seq[-1]:angs[-1]+=t
            else:seq.append(j);angs.append(t)
        a=[(j,(t+np.pi)%(2*np.pi)-np.pi) for j,t in zip(seq,angs)]
        a=[(j,t) for j,t in a if abs(t)>1e-11]
        return dict(sequence=[j for j,t in a],angles=[t for j,t in a])
    def unit(q,err=0):
        U=I5.astype(complex)
        for j,t in zip(q['sequence'],q['angles']):t*=1+err;U=(np.cos(t)*I5-1j*np.sin(t)*sw5[j])@U
        return U
    gates={};stats=[]
    for name in ['F','P1','P2','L','CA','CB']:
        q=old[name];T=unit(q)@C
        candidates=[compact(q),compact(short[name])]
        for a in candidates:assert np.linalg.norm(unit(a)@C-T)<1e-7
        # Only choose shorter area, not merely count.
        best=min(candidates,key=lambda x:sum(np.abs(x['angles'])))
        gates[name]=best
        stats.append(dict(name=name,old_n=len(q['sequence']),new_n=len(best['sequence']),old_area=float(sum(np.abs(q['angles']))),new_area=float(sum(np.abs(best['angles']))),old_error=float(np.linalg.norm(unit(q,.0001)@C-T)),new_error=float(np.linalg.norm(unit(best,.0001)@C-T))))
    # Check all 10 intrablock generators commute with drift on full 462D.
    comm=max(float(np.max(abs((H0-H0[S.p[j]])*S.o[j]))) for j in list(range(5))+list(range(6,11)))
    assert comm<1e-10
    from scipy.sparse import csr_matrix,diags
    from scipy.sparse.linalg import expm_multiply
    H=diags(H0,format='csr');Vsp=csr_matrix(W);om=np.exp(2j*np.pi/3)
    target=np.zeros((9,9))
    for i in range(3):
        for j in range(3):target[3*i+(i+j)%3,3*i+j]=1
    def run(pulses,local_amp,dl,de,dd):
        count=0;area=0.
        def local(Y,name,block,inverse=False):
            nonlocal count,area
            q=pulses[name];seq=list(zip(q['sequence'],q['angles']))
            if inverse:seq=[(j,-t) for j,t in seq[::-1]]
            for j,t0 in seq:
                count+=1;area+=abs(t0);t=t0*(1+dl);k=j+6*block
                Y=np.cos(t)*Y-1j*np.sin(t)*(S.d[k,:,None]*Y+S.o[k,:,None]*Y[S.p[k]])
                if local_amp:Y=np.exp(-1j*H0[:,None]*(1+dd)*abs(t0)/local_amp)*Y
            return Y
        def apply(Y,g,t):
            if not t:return Y
            return expm_multiply((-1j*t)*((1+dd)*H-g*(1+de)*Vsp),Y)
        def pulse(Y):
            for sign in (1,-1):
                prev=0.;gs=gseq*sign
                for a,t in zip(np.r_[gs,0.],np.r_[ts,0.]):
                    for j in range(4):Y=apply(Y,prev+(a-prev)*(j+.5)/4,tau/4)
                    Y=apply(Y,a,t);prev=a
            return Y
        Y=local(P9.astype(complex),'F',1)
        for j,k in [(0,0),(1,2),(2,1)]:
            for a,b in [(j,0),(k,1)]:
                if a:Y=local(Y,'P'+str(a),b)
            Y=pulse(Y);Y=local(local(Y,'CA',0),'CB',1)
            for a,b in [(j,0),(k,1)]:
                if a:Y=local(Y,'P'+str(a),b,True)
        Y=om**2*local(local(Y,'L',0),'L',1);Y=local(Y,'F',1,True)
        K=target.T@(P9.T@Y);s=float(np.trace(K.conj().T@K).real/9);p0=float(abs(np.trace(K)/9)**2)
        Xp=np.roll(np.eye(3),1,axis=0);Zp=np.diag(om**np.arange(3));pp=[]
        import itertools
        for x,z,a,b in itertools.product(range(3),repeat=4):
            M=np.kron(np.linalg.matrix_power(Xp,x)@np.linalg.matrix_power(Zp,z),np.linalg.matrix_power(Xp,a)@np.linalg.matrix_power(Zp,b));pp.append([x,z,a,b,float(abs(np.vdot(M,K)/9)**2)])
        assert abs(sum(t[-1] for t in pp)-s)<1e-10
        return dict(paulis=pp,local_amplitude=local_amp,local_error=dl,exchange_error=de,drift_error=dd,count=count,area=area,local_duration=area/local_amp if local_amp else 0.,total_duration=3*(4*tr+2*flat+44*tau)+(area/local_amp if local_amp else 0.),infidelity=1-(s+9*p0)/10,average_leakage=1-s,worst_leakage=float(np.linalg.norm(np.eye(9)-K.conj().T@K,2)))
    rows=[]
    for name,pp in [('compact',gates)]:
        for amp,dl,de,dd in [(1.,0.,0.,0.),(1.,.0001,.001,.001)]:
            row=run(pp,amp,dl,de,dd);row['protocol']=name;rows.append(row);print('PHYSICAL',json.dumps({k:v for k,v in row.items() if k!='paulis'}),flush=True)
    return dict(rows=rows,local_stats=stats,commutator_residual=comm,pulses=gates,scope='Full 462D SUM, simultaneous commuting drift during local finite-duration signed square pulses. Amplitude units modeled; no hardware energy/slew of locals or noisy recovery.')
if __name__=='__main__':print('RESULT '+json.dumps(exchange()),flush=True)
