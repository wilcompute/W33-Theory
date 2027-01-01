"""Stationary gauge-clock recovery and complementary information.
Run python clock_recovery.py > clock_recovery.json.
Dimensionless finite ring, one charge-one carrier and compact electric field.
"""
import itertools, json, math
import numpy as np

I=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1.,-1.])
def ecost(q,n): n%=q;return min(n,q-n)**2/2
def gauss(L,q):
    states=[]
    for x in range(L):
        for w in range(q):
            e=[];a=w
            for i in range(L):
                a=(a-int(i==x)+int(i==0))%q;e.append(a)
            assert all((e[i-1]-e[i]-int(i==x)+int(i==0))%q==0 for i in range(L))
            states.append((x,tuple(e)))
    idx={s:i for i,s in enumerate(states)}; N=len(states); s=[]
    for x,e in states:
        ef=list(e);ef[x]=(ef[x]+1)%q;s.append(idx[((x+1)%L,tuple(ef))])
    s=np.array(s);order=[0]
    for i in range(N-1):order.append(s[order[-1]])
    assert len(set(order))==N and s[order[-1]]==0
    S=np.eye(N)[:,s]
    assert np.array_equal(S.argmax(0),s)
    return states,S,s,np.array(order)
def create(L,q,eps,a=.35,delta=-.1,k=.137):
    states,S,s,order=gauss(L,q);N=len(states);eye=np.eye(N)
    n=math.cos(a); m=math.sin(a);D=np.exp(-1j*(k+delta))*S
    C=math.cos(delta)*X+math.sin(delta)*Y
    z0=np.zeros_like(D)
    U0=n*np.block([[D,z0],[z0,D.conj().T]])-1j*m*np.kron(C,eye)
    e=np.array([sum(ecost(q,j)for j in ef)for _,ef in states])
    K=np.kron(I,np.diag(np.exp(-1j*eps*e)));U=K@U0
    dU=K@(n*np.block([[-1j*D,z0],[z0,1j*D.conj().T]]))
    V=1j*U.conj().T@dU; zz=np.kron(Z,eye)
    assert np.max(abs(V-(zz+U.conj().T@zz@U)/2))<1e-12
    assert np.max(abs(V@V-n*n*np.eye(2*N)))<1e-12
    return states,s,order,U,V,e,n
def qfi(rho,drho):
    # Standard SLD formula; use full support and nullspace.
    lam,W=np.linalg.eigh(rho);lam=np.maximum(0,lam)
    d=W.conj().T@drho@W;den=lam[:,None]+lam[None,:]
    return float(np.sum(2*abs(d[den>1e-12])**2/den[den>1e-12]))
def info(w):
    a=w.reshape(2,-1);ps=abs(a)**2;p=ps.sum(0);d=ps[0]-ps[1];z=float(d.sum())
    c=2*np.conj(a[0])*a[1];C=abs(c.sum());R=float(np.sum(abs(c)));D0=math.sqrt(max(0,1-z*z))
    zg=np.divide(d,p,out=np.zeros_like(d),where=p>1e-15)
    Dg=np.divide(abs(c),p,out=np.zeros_like(d),where=p>1e-15)
    vg=float(np.sum(p*Dg**2)-R**2)
    IE=float(np.sum(p*zg**2)-z*z)
    rho_g=a.T@a.conj();drho_g=a.T@np.diag([1-z,-1-z])@a.conj()
    FI_g=qfi(rho_g,drho_g)
    rho_t=a@a.conj().T;drho_t=-1j*(Z@rho_t-rho_t@Z)/2
    FI_t=qfi(rho_t,drho_t)
    defect=D0**2-C**2
    res=max(abs(FI_t-C*C),abs(FI_g-defect),abs(defect-(R*R-C*C+IE+vg)),
            abs(D0**2-R**2-IE-vg),abs(defect-2*(1-np.trace(rho_t@rho_t).real)))
    assert res<1e-9
    return dict(z=z,ideal=D0,clock_before=float(C),aligned=R,global_phase_qfi=D0**2,
        local_clock_qfi=FI_t,gauge_complementary_qfi=FI_g,defect=defect,
        electric_fisher=IE,conditional_rate_variance=vg,recoverable_phase_squared_gain=R*R-C*C,
        information_identity_residual=float(res)),c
def plan(w,s,order,c):
    N=len(s); phase=np.angle(c)
    # f_{Sg} = f_g exp[-i(phi - phase_{Sg})]; h_{Sg}=f_g.
    phi0=np.angle(np.prod(np.exp(1j*phase)))/N
    candidates=[]
    for k in range(N):
        phi=phi0+2*np.pi*k/N; f=np.ones(N,complex)
        for i,j in zip(order[:-1],order[1:]):
            f[j]=f[i]*np.exp(1j*(phase[j]-phi))
        assert abs(f[order[0]]-f[order[-1]]*np.exp(1j*(phase[order[0]]-phi)))<1e-10
        h=np.empty(N,complex);h[s]=f
        assert np.max(abs(h*np.conj(f)-np.exp(1j*(phi-phase))))<1e-10
        u=np.r_[f,h];fidelity=abs(np.vdot(w,u*w))**2
        candidates.append((fidelity,u,float(phi),k))
    best=max(i[0]for i in candidates);r=next(i for i in candidates if i[0]>=best-1e-12)
    return r[1],r[2],r[0],r[3]
def grouped_clock(c,labels):
    out={}
    for j,v in zip(labels,c):out[j]=out.get(j,0)+v
    return float(sum(abs(x)for x in out.values()))
def examine(L,q,eps):
    states,s,order,U,V,e,n=create(L,q,eps);N=len(states)
    val,W=np.linalg.eig(U);W/=np.linalg.norm(W,axis=0)
    mingap=float(min(abs(val[j]-val[k])for j,k in itertools.combinations(range(2*N),2)))
    assert mingap>1e-7
    rows=[];plans=[];amp=[];spectral=[];maxres=0.
    for j in np.argsort(np.angle(val)):
        w=W[:,j];v=float(np.vdot(w,V@w).real)
        rec,c=info(w);assert abs(rec['z']-v)<1e-10
        u,phi,F,k=plan(w,s,order,c)
        r=u*w;after,cnew=info(r)
        # Local implementation: f=exp(i F_x(E_x)); h=exp(i F_(x-1)(E_(x-1)-1)).
        table={(x,ef[x]):u[g] for g,(x,ef)in enumerate(states)}
        assert len(table)==N
        local=np.r_[[table[x,ef[x]]for x,ef in states],
                    [table[(x-1)%L,(ef[(x-1)%L]-1)%q]for x,ef in states]]
        res=max(float(np.max(abs(local-u))),float(np.max(abs(u[:,None]*V-V*u[None,:]))),
                float(np.max(abs(abs(r)**2-abs(w)**2))),
                abs(float(np.vdot(r,V@r).real)-v),
                abs(after['clock_before']-rec['aligned']),
                abs(after['z']-rec['z']))
        assert res<1e-9
        # Complete commutation also preserves cross-term phase and all V moments.
        assert np.max(abs((u[:,None]*V)*u.conj()[None,:]-V))<1e-10
        # Actual update stationarity at original quasiphase need not survive.
        quasiphase_dist=float(np.linalg.norm(U@r-val[j]*r)**2)
        gap=float(min(abs(val[j]-val[i])for i in range(2*N)if i!=j))
        bound=gap*gap*(1-F)
        assert quasiphase_dist+1e-10>=bound
        nonstationary=float(1-abs(np.vdot(r,U@r))**2)
        # One-site homogeneous record reading (no absolute position-dependent table).
        # This is an upper bound for ANY grouped diagonal relative phase correction,
        # even without current preservation and local decomposition restrictions.
        same_link=grouped_clock(c,[ef[x]for x,ef in states])
        both_link=grouped_clock(c,[(ef[x-1],ef[x])for x,ef in states])
        pos=grouped_clock(c,[x for x,ef in states])
        assert same_link<=both_link+1e-10 and both_link<=rec['aligned']+1e-10
        # Isospectral local comparator W U W† with unchanged electric/time-current algebra.
        Up=u[:,None]*U*u.conj()[None,:]
        assert np.max(abs(Up@r-val[j]*r))<1e-10
        # A nontrivial finite time correlator; no conjugation of physical E or V.
        eop=np.kron(I,np.diag(e))
        o1=eop@V; orig=np.vdot(w,o1@w);new=np.vdot(r,o1@r)
        for t in [1,2,4]:
            A0=np.linalg.matrix_power(U,t);A1=np.linalg.matrix_power(Up,t)
            o= A0.conj().T@V@A0@eop
            oo=A1.conj().T@V@A1@eop
            res=max(res,float(abs(np.vdot(w,o@w)-np.vdot(r,oo@r))))
        assert res<1e-8
        maxres=max(maxres,res,rec['information_identity_residual'])
        rows.append(dict(**rec,clock_after=after['clock_before'],directional_current=v,
          quasiphase_residual=quasiphase_dist,quasiphase_lower_bound=bound,return_infidelity=nonstationary,
          fidelity=float(F),same_outgoing_field_clock=same_link,both_adjacent_field_clock=both_link,
          position_only_clock=pos,quasiphase=float(np.angle(val[j]))))
        plans.append(u);amp.append(c)
    # canonical representative among tied largest defects
    largest=max(x['defect']for x in rows)
    ind=next(i for i,x in enumerate(rows)if x['defect']>=largest-1e-10)
    exemplar=rows[ind]
    # state dependence: same chosen W applied to every other eigenstate
    fixed=plans[ind];gains=[]
    for c in amp:gains.append(abs(np.dot(fixed[N:]*fixed[:N].conj(),c))-abs(c.sum()))
    # Bound ANY common fixed diagonal relative-phase profile serving two states:
    # R-normalize coherences a,b, w=|a|+|b| and m=|a||b|/w.
    # max_u (|sum u a|+|sum u b|) <= 2 sqrt(1-sum m+|sum m exp(i delta)|)
    # by weighted Cauchy-Schwarz after aligning global readout phases.
    pairbounds=[]
    for a,b in itertools.combinations(amp,2):
        a=a/np.sum(abs(a));b=b/np.sum(abs(b))
        w=abs(a)+abs(b);m=np.divide(abs(a)*abs(b),w,out=np.zeros_like(w),where=w>1e-15)
        z=np.exp(1j*(np.angle(a)-np.angle(b)))
        upper=math.sqrt(max(0.,1-m.sum()+abs(np.dot(m,z))))
        pairbounds.append(float(upper))
        # Independent phase choices can't beat bound.
        fixed_profile=fixed[N:]*fixed[:N].conj()
        assert (abs(np.dot(fixed_profile,a))+abs(np.dot(fixed_profile,b)))/2<=upper+1e-9
    summary={}
    fields=['defect','clock_before','aligned','clock_after','electric_fisher','conditional_rate_variance',
            'recoverable_phase_squared_gain','return_infidelity','fidelity','same_outgoing_field_clock',
            'both_adjacent_field_clock','position_only_clock']
    for field in fields:
        vals=np.array([x[field]for x in rows]);summary[field]=dict(min=float(vals.min()),mean=float(vals.mean()),max=float(vals.max()))
    return dict(L=L,q=q,electric_kick=eps,dimension=2*N,eigenstates=len(rows),minimum_quasiphase_gap=mingap,
      worst_defect=exemplar,summary=summary,fixed_calibration_worst_gain=float(min(gains)),
      fixed_calibration_mean_gain=float(np.mean(gains)), universal_pair_recovery_upper=min(pairbounds),max_identity_residual=maxres)
def main():
    data=[examine(L,q,e)for L,q in [(3,3),(4,3),(3,5),(5,5),(4,7)]for e in [0.,.02,.1,.4,1.]]
    return dict(cases=data,total_eigenstates=sum(x['eigenstates']for x in data),
                max_replay_residual=max(x['max_identity_residual']for x in data))
if __name__=='__main__':print(json.dumps(main(),indent=2))
