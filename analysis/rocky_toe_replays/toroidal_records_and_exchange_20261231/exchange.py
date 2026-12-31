"""Exact shaped fermionic partial exchange, composite robustness, autonomous clock comparator.
Only NumPy/SciPy/SymPy. JSON printed to stdout.
"""
import math, itertools as it, json
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from sympy import Matrix, sqrt, I, eye, expand_complex, simplify

pi=math.pi
omega=np.exp(2j*pi/3)
def mx(x):return float(np.max(np.abs(x)))
def signed(m):return (m+1)%3-1
def eps(m,J,W,e):
    a,b=3+m,3-m
    return -J*(math.comb(a,2)+math.comb(b,2))+W*(math.comb(a,4)+math.comb(b,4))+e*signed(m)**2/2+6*J
def spin(S):
    ms=np.arange(-S,S+1)
    T=np.zeros((len(ms),len(ms)),complex)
    for j,m in enumerate(ms[:-1]):T[j+1,j]=math.sqrt(S*(S+1)-m*(m+1))
    return ms,T
def rot(S,angle,phi=0):
    m,T=spin(S)
    H=(np.exp(1j*phi)*T+np.exp(-1j*phi)*T.T)/2
    return expm(1j*angle*H)
def hold(S,J=3.,W=3.5,e=1.,tau=pi/3):
    ms,_=spin(S)
    a=[eps(int(m),J,W,e) for m in ms]
    return np.diag(np.exp(-1j*tau*np.array(a)))
def seg_min(a,b):
    # extremum over p in [0,1] of ||b+p(a-b)||^2
    a=np.asarray(a);b=np.asarray(b);d=a-b
    den=float(np.vdot(d,d).real)
    p=float(np.clip(-np.vdot(b,d).real/den if den>1e-30 else 0.,0,1))
    return float(np.vdot(b+p*d,b+p*d).real),p
def rates(amplitudes):
    a0,a1,a2=amplitudes
    s=(2*a0+a2)/3
    a=a1/omega
    f,p=seg_min(s,a)
    ls=1-float(np.vdot(s,s).real);la=1-float(np.vdot(a,a).real)
    return dict(worst_fidelity=f,worst_code_leakage=max(ls,la),sym_leakage=ls,antisym_leakage=la,worst_sym_weight=p)
def symbolic():
    # R=exp(i pi/2 J_x), construct by polynomial projector interpolation
    # over integer eigenvalues r=-S..S, no floating trig.
    checks=0
    for S in (0,1,2):
        ms=list(range(-S,S+1));n=len(ms);J=Matrix.zeros(n)
        for i,m in enumerate(ms[:-1]):
            J[i,i+1]=J[i+1,i]=sqrt(S*(S+1)-m*(m+1))/2
        R=Matrix.zeros(n)
        for r in ms:
            P=eye(n)
            for k in ms:
                if k!=r:P=P*(J-k*eye(n))/(r-k)
            R+=I**r*P
        R=R.applyfunc(simplify);m0=eye(n)[:,S]
        assert (R.conjugate().T*R-eye(n)).applyfunc(simplify)==Matrix.zeros(n)
        v=R*m0
        for i,m in enumerate(ms):
            if (S-m)%2:
                assert simplify(v[i])==0;checks+=1
        z=(1-I*sqrt(3))/2
        D=Matrix.diag(*[z if abs(m)==1 else 1 for m in ms])
        target=(-1+I*sqrt(3))/2 if S==1 else 1
        assert (R*D*R*m0-target*m0).applyfunc(simplify)==Matrix.zeros(n,1)
        checks+=n
    return dict(symbolic_spin_sectors=3,exact_checks=checks)
def affine_code():
    pts=list(it.product(range(3),repeat=2));ix={x:i for i,x in enumerate(pts)}
    dirs=[x for x in pts if any(x) and next(z for z in x if z)!=2]
    triples=list(it.combinations(range(9),3));ti={x:i for i,x in enumerate(triples)}
    C=np.zeros((len(triples),4))
    for j,d in enumerate(dirs):
        unused=set(pts)
        while unused:
            x=min(unused);line=[tuple((x[k]+r*d[k])%3 for k in range(2)) for r in range(3)]
            ls=[ix[x] for x in line];sign=(-1)**sum(a>b for a,b in it.combinations(ls,2))
            C[ti[tuple(sorted(ls))],j]=sign/np.sqrt(3)
            unused.difference_update(line)
    assert mx(C.T@C-np.eye(4))<1e-14
    return C,triples
def full_car():
    # Complete six-particle sector of 18 physical fermion modes; gauge link
    # fixed by Gauss, E=(N_B-3) mod3, with background three particles per site.
    states=list(it.combinations(range(18),6));n=len(states);loc={s:i for i,s in enumerate(states)}
    m=np.array([sum(i>=9 for i in s)-3 for s in states])
    rr=[];cc=[];vv=[]
    for j,s in enumerate(states):
        st=set(s)
        for u in range(9):
            v=u+9
            if u not in st or v in st:continue
            r=loc[tuple(sorted((st-{u})|{v}))]
            # Exact CAR sign and corresponding shift of compact electric link.
            sign=(-1)**sum(u<i<v for i in st)
            assert m[r]==m[j]+1 and signed(m[r])==signed(m[j]+1)
            rr.append(r);cc.append(j);vv.append(sign)
    T=sp.csr_matrix((vv,(rr,cc)),shape=(n,n),dtype=float)
    K=T+T.T
    comm=T@T.T-T.T@T
    assert (comm-sp.diags(2*m,dtype=float)).nnz==0
    C,tr=affine_code();P=np.zeros((n,16))
    rows=[loc[tuple(a)+tuple(9+i for i in b)] for a in tr for b in tr]
    P[rows]=np.kron(C,C)
    assert mx(P.T@P-np.eye(16))<1e-14
    S=np.eye(16).reshape(4,4,4,4).transpose(0,1,3,2).reshape(16,16)
    Ps=(np.eye(16)+S)/2;Pa=(np.eye(16)-S)/2
    # Show S=3 (F=24) is absent exactly to numerical tolerance.
    F=T.T@T+T@T.T
    P3=F@(F@(F@P-16*P)+48*P)/(24*20*12)
    assert mx(P3)<1e-14
    d1=np.array([eps(int(k),2,1.5,1) for k in m])
    d2=np.array([eps(int(k),3,3.5,1) for k in m])
    assert [eps(k,2,1.5,1) for k in (0,1,2,3)]==[0.,0.,0.,4.5]
    assert [eps(k,3,3.5,1) for k in (0,1,2,3)]==[0.,1.,6.,25.5]
    H=sp.diags(d1)-K
    def pulse(X):
        B=-1j*pi/4*H
        return expm_multiply(B,X,traceA=B.diagonal().sum())
    R=pulse(P);D=np.exp(-1j*pi/3*d2)
    out=pulse(D[:,None]*R)
    want=P@(Ps+omega*Pa)
    residual=mx(out-want)
    assert residual<2e-13
    # Exact physical middle-pulse occupation and expected hold energy on logical
    # symmetric/antisymmetric states; all codewords evolve with group symmetry.
    occ=[]
    for j in range(-3,4):
        A=R[m==j].conj().T@R[m==j]
        p_s=np.trace(Ps@A).real/10;p_a=np.trace(Pa@A).real/6
        assert mx(A-p_s*Ps-p_a*Pa)<1e-13
        occ.append(dict(m=j,sym=float(p_s),antisym=float(p_a)))
    Q=P.conj().T@R
    leak_s=1-float(np.trace(Ps@Q.conj().T@Q).real/10)
    leak_a=1-float(np.trace(Pa@Q.conj().T@Q).real/6)
    W=R.conj().T@(d2[:,None]*R)
    work_s=float(np.trace(Ps@W).real/10);work_a=float(np.trace(Pa@W).real/6)
    assert abs(work_s-1.5)<1e-13 and abs(work_a-1)<1e-13
    return dict(fock_states=n,oriented_hops=T.nnz,total_hop_entries=K.nnz,gauss_checked=T.nnz,
                max_gate_entry_error=residual,gate_operator_norm=float(np.linalg.norm(out-want,ord=2)),
                middle_occupancy=occ,middle_code_leakage_sym=leak_s,middle_code_leakage_antisym=leak_a,
                hold_relative_energy_sym=work_s,hold_relative_energy_antisym=work_a,
                splitter_J=2.,splitter_W=1.5,hold_J=3.,hold_W=3.5,e=1.,hop=1.,
                total_pulse_time=5*pi/6)
def pulse_error():
    # Shared fractional error in hopping amplitude only, both splitter pulses.
    # SK1 common error cancellation with same fractional error on all rotations.
    phi=math.acos(-1/8) # cos phi = -theta/(4 pi)
    def sk(S,eta):
        return rot(S,2*pi*(1+eta),-phi)@rot(S,2*pi*(1+eta),phi)@rot(S,pi/2*(1+eta))
    rows=[]
    for eta in (0.,.001,.003,.01,.03,.1):
        rr={"fractional_hop_error":eta}
        for key in ("single","SK1"):
            a=[]
            for S in (0,1,2):
                R=rot(S,pi/2*(1+eta)) if key=="single" else sk(S,eta)
                a.append((R@hold(S)@R)[S,S])
            rr[key]=rates(a)
        rows.append(rr)
    # Known leading-order cancellation checked by high precision small error ratio.
    assert rows[3]["SK1"]["worst_fidelity"]>rows[3]["single"]["worst_fidelity"]
    # Errors from a separate hold duration scale or from J/W detuning during splitter.
    other=[]
    for eta in (.001,.01,.03):
        for mode in ("hold_duration","splitter_J","splitter_W"):
            a=[]
            for S in (0,1,2):
                ms,T=spin(S);J=2*(1+eta if mode=="splitter_J" else 1)
                W=1.5*(1+eta if mode=="splitter_W" else 1)
                R=expm(-1j*pi/4*(np.diag([eps(int(k),J,W,1) for k in ms])-T-T.T))
                D=hold(S,tau=pi/3*(1+eta if mode=="hold_duration" else 1))
                a.append((R@D@R)[S,S])
            other.append(dict(error=eta,mode=mode,**rates(a)))
    return dict(phi=phi,ordinary_total_time=5*pi/6,SK1_total_time=9*pi/2+pi/3,
                shared_hop_error=rows,independent_error_controls=other)
def phase_family():
    out=[]
    for theta in (pi/13,pi/6,pi/3,pi/2,2*pi/3,5*pi/6,pi):
        # Same two forward splitters; tune diagonal hold to any phase theta in (0,pi).
        # Keep e=1, delta_1=.6, J=(r-5)*.6+2, W=J+.1, delta_2=r*.6.
        if theta==pi:tau=0;J=3.;W=3.5
        else:
            alpha=pi-theta;r=2*pi/alpha;d=.6
            J=(r-5)*d+2;W=J+d-.5;tau=alpha/d
            assert J>0 and W>J
        a=[]
        for S in (0,1,2):
            R=rot(S,pi/2)
            a.append((R@hold(S,J,W,1,tau)@R)[S,S])
        err=max(abs(a[0]-1),abs(a[1]-np.exp(1j*theta)),abs(a[2]-1))
        assert err<1e-13
        out.append(dict(target_phase=theta,J=J,W=W,hold_time=tau,error=float(err)))
    return out
def clock_run(v):
    # Autonomous hopping clock traverses two splitter cells and one hold cell.
    # One time-independent H. Round interval length and calibrate physical rates
    # so ideal ballistic clock gives exact areas. Baseline +6J is compensated.
    sigma=max(5,int(round(math.sqrt(v))))
    l1=round(v*pi/4);l2=round(v*pi/3)
    x0=8*sigma;start=16*sigma;end=start+2*l1+l2
    n=end+16*sigma;T=(end+8*sigma-x0)/v
    t0=pi*v/(4*l1);d=pi*v/(3*l2);Jhold=d+2;Whold=2*d+1.5
    assert Whold>Jhold and d>0.5
    x=np.arange(n)
    psi=np.exp(-(x-x0)**2/(4*sigma*sigma)+1j*pi/2*x)
    psi/=np.linalg.norm(psi)
    shift=sp.csr_matrix((np.ones(n),((x+1)%n,x)),shape=(n,n))
    Hc=-v/2*(shift+shift.T)
    a=[];probs=[];norms=[]
    for S in (0,1,2):
        ms,Tplus=spin(S);N=len(ms)
        R=np.diag([eps(int(m),2,1.5,1)for m in ms])-t0*(Tplus+Tplus.T)
        D=np.diag([eps(int(m),Jhold,Whold,1)for m in ms])
        idle=np.diag([eps(int(m),3,3.5,1)for m in ms])
        blocks=[R if start<=i<start+l1 or start+l1+l2<=i<end else D if start+l1<=i<start+l1+l2 else idle for i in x]
        H=sp.kron(Hc,sp.eye(N,format='csr'),format='csr')+sp.block_diag(blocks,format='csr')
        init=np.zeros((n,N),complex);init[:,S]=psi
        A=-1j*T*H
        z=expm_multiply(A,init.ravel(),traceA=A.diagonal().sum()).reshape(n,N)
        norms.append(float(np.linalg.norm(z)))
        probs.append(float(np.sum(abs(z[end:,:])**2)))
        a.append(z[:,S])
    assert max(abs(np.array(norms)-1))<1e-10
    rv=rates(a)
    free=a[0]
    joint=rates([np.vdot(free,q) for q in a])
    # clock/sector backaction in m0 return, normalized conditional comparison
    overlap=[float(abs(np.vdot(free,q))**2/np.vdot(q,q).real) for q in a]
    # the clock spectrum shifted up by v is bounded [0,2v];
    # expectation initial Hc+v essentially v due center k=pi/2.
    Ec=float(np.vdot(psi,Hc@psi).real+v)
    return dict(v=v,clock_sites=n,max_joint_S_sector_dim=5*n,sigma=sigma,
                split_sites=l1,hold_sites=l2,t0=t0,hold_delta1=d,hold_J=Jhold,hold_W=Whold,
                transit_time=T,free_clock_energy=Ec,clock_energy_bandwidth=2*v,
                exit_probs=probs,clock_return_fidelity=overlap,joint_fidelity=joint["worst_fidelity"],**rv)
def smooth_clock_run(v):
    length=16;n=length*v;T=12.;x=np.arange(n);s=x/v
    def bump(s,a,L):
        y=(s-a)/L
        return np.where((y>=0)&(y<=1),np.sin(pi*y)**4,0.)
    f=bump(s,1,2)/math.sqrt(2*35/128)
    psi=f/np.sqrt(v)*np.exp(1j*pi/2*x);norm0=np.linalg.norm(psi);psi/=norm0
    assert abs(norm0-1)<1e-13
    target=bump(s,13,2)/math.sqrt(2*35/128)/math.sqrt(v)*np.exp(1j*pi/2*x)
    target/=norm0;assert abs(np.linalg.norm(target)-1)<1e-13
    tmax=pi/(4*2.5*(3/8));dmax=pi/(3*3*(3/8))
    t=tmax*(bump(s,4,2.5)+bump(s,9.5,2.5));d=dmax*bump(s,6.5,3)
    shift=sp.csr_matrix((np.ones(n),((x+1)%n,x)),shape=(n,n))
    Hc=-v/2*(shift+shift.T)
    out=[];exitp=[];ref_errors=[]
    for S in (0,1,2):
        ms,Tplus=spin(S);N=len(ms)
        blocks=[np.diag([eps(int(m),2+u,1.5+2*u,1) for m in ms])-w*(Tplus+Tplus.T)for u,w in zip(d,t)]
        H=sp.kron(Hc,sp.eye(N,format='csr'),format='csr')+sp.block_diag(blocks,format='csr')
        init=np.zeros((n,N),complex);init[:,S]=psi;A=-1j*T*H
        z=expm_multiply(A,init.ravel(),traceA=A.diagonal().sum()).reshape(n,N)
        target_S=np.zeros((n,N),complex);target_S[:,S]=target*(omega if S==1 else 1.)
        ref_errors.append(float(np.linalg.norm(z-target_S)))
        out.append(z[:,S]);exitp.append(float(np.sum(abs(z[s>=12,:])**2)))
    # Derivative sup bound for reference exact transport: ||U'||≤2B, etc.
    def gd(k,L):
        return (4*(2*pi/L)**k+(4*pi/L)**k)/8 if k else 1.
    fs=[gd(k,2)/math.sqrt(2*35/128)for k in range(4)]
    bs=[max(4*tmax*gd(k,2.5),6*dmax*gd(k,3))for k in range(3)]
    B,B1,B2=bs
    u1=2*B;u2=2*B1+4*B*B;u3=2*B2+12*B*B1+8*B**3
    d3=fs[3]+3*fs[2]*u1+3*fs[1]*u2+fs[0]*u3
    # residual on support length 2+2h, at most 2v+3 sample sites, norm normalized by exact initial discrete norm.
    bound=float(T*math.sqrt(2+3/v)*d3/(6*v*v*norm0))
    assert max(ref_errors)<bound+1e-12
    return dict(v=v,clock_sites=n,max_joint_S_sector_dim=5*n,total_time=T,clock_width=2,clock_energy_bandwidth=2*v,free_clock_energy=float(np.vdot(psi,Hc@psi).real+v),peak_hop=tmax,peak_hold_delta=dmax,exact_target_joint_error=ref_errors,
                rigorous_joint_norm_error_bound=bound,reference_target_joint_fidelity=rates([np.vdot(target,q)for q in out])['worst_fidelity'],
                clock_exit_probability=exitp,**rates(out))

def main():
    out=dict(exact_symbolic=symbolic(),actual_car=full_car(),robustness=pulse_error(),phase_family=phase_family(),finite_autonomous_clock=[clock_run(v) for v in (16,32,64,128,256)],smooth_autonomous_clock=[smooth_clock_run(v) for v in (8,16,32,64,128,256)])
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
