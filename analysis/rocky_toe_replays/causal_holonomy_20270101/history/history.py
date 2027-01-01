"""Gauge-neutral two-axis reference, dynamical quantum link clock and phase transport."""
import itertools,json,math
import numpy as np
from scipy.linalg import eigh,expm
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.])
plus=np.array([[0,1],[0,0]],complex);minus=plus.T
rng=np.random.default_rng(9121)
def cost(q,n,U):n=n%q;return U/2*min(n,q-n)**2

def rotor(q,U,p,m,g,charged,Q):
    iq=np.eye(q);S=np.roll(iq,1,axis=0)
    B=np.kron(plus,S.T)+np.kron(minus,S)
    G=-1j*(np.kron(plus,S.T)-np.kron(minus,S))
    Hc=p*np.kron(Z,iq)+m*B+np.kron(I,np.diag([cost(q,j,U) for j in range(q)]))
    A=np.kron(X,iq) if charged else B
    C=np.kron(Y,iq) if charged else G
    H=np.kron(Hc,I)+g*(np.kron(A,X)+np.kron(C,Y))
    charges=np.array([(N+(1-t)+(1-r if charged else 0))%q for t in range(2) for N in range(q) for r in range(2)])
    assert max(abs(H[charges[:,None]!=charges[None,:]]),default=0)<1e-12
    E=np.zeros((4*q,4),complex)
    for t,r in itertools.product(range(2),repeat=2):
        N=(Q-(1-t)-(1-r if charged else 0))%q
        E[2*(t*q+N)+r,2*t+r]=1
    small=E.T@H@E
    diag=[cost(q,Q-(1-t)-(1-r if charged else 0),U) for t,r in itertools.product(range(2),repeat=2)]
    expect=np.kron(p*Z+m*X,I)+np.diag(diag)+g*(np.kron(X,X)+np.kron(Y,Y))
    assert np.max(abs(small-expect))<1e-12 and np.max(abs(H@E-E@small))<1e-12
    return H,E,small

def evolve(H,v,t):
    x,W=eigh(H);return W@(np.exp(-1j*t*x)*(W.conj().T@v))
def ref_population(v):return float(sum(abs(v.reshape(2,2)[:,1])**2))

def rotor_controls():
    rows=[];maxerr=0.
    # Charged reference Q=1: rest resonance p=0, moving detuning.
    for q in [3,5,7]:
        for U in [0.,.4,1.]:
            delta=U/4;m=.7;kappa=1-delta/math.hypot(m,delta)
            for p in [0.,.5,1.2]:
                for g in [.04,.01,.002]:
                    H,E,h=rotor(q,U,p,m,g,True,1)
                    uc=eigh((p+delta)*Z+m*X)[1][:,-1];v=np.kron(uc,[1.,0.]);T=math.pi/(2*g*kappa)
                    w=evolve(h,v,T);ref=ref_population(w)
                    full=evolve(H,E@v,T);err=float(np.linalg.norm(full-E@w));maxerr=max(maxerr,err)
                    det=math.hypot(m,p+delta)-math.hypot(m,p-delta)
                    gap=min(abs(det),2*math.hypot(m,p+delta),math.hypot(m,p+delta)+math.hypot(m,p-delta))
                    eps=2*g;bd=None
                    if gap>2*eps:bd=min(1.,4*(eps/(gap-eps))**2);assert ref<=bd+1e-9
                    rows.append(dict(q=q,U=U,p=p,g=g,charged_reference=True,rest_matrix_rate=kappa,
                                     moving_detuning=det,time=T,actual_reference_transition=ref,
                                     all_time_off_resonant_bound=bd,full_gauss_intertwining_error=err))
    # Neutral reference Q=N+n_tau. Rotor cost shifts actual p but never splits reference sector.
    for q in [3,5,7]:
        for Q in [0,1,2]:
            for U in [.4,1.]:
                shift=(cost(q,Q-1,U)-cost(q,Q,U))/2;m=.7
                for p_eff in [0.,.5,1.2]:
                    p=p_eff-shift;D=m/math.hypot(m,p_eff)
                    for g in [.04,.002]:
                        H,E,h=rotor(q,U,p,m,g,False,Q)
                        uc=eigh(p_eff*Z+m*X)[1][:,-1];v=np.kron(uc,[1.,0.]);T=math.pi/(2*g*D)
                        w=evolve(h,v,T);ref=ref_population(w);full=evolve(H,E@v,T);err=float(np.linalg.norm(full-E@w));maxerr=max(maxerr,err)
                        shift0=(cost(q,Q-1,U)+cost(q,Q,U))/2
                        ex=np.kron(p_eff*Z+m*X,I)+g*(np.kron(X,X)+np.kron(Y,Y))+shift0*np.eye(4)
                        assert np.max(abs(h-ex))<1e-12
                        rows.append(dict(q=q,Q=Q,U=U,p=p,physical_p_eff=p_eff,g=g,charged_reference=False,
                                         D=D,v=p_eff/math.hypot(m,p_eff),time=T,actual_reference_transition=ref,
                                         full_gauss_intertwining_error=err))
    assert maxerr<1e-9
    return dict(configurations=len(rows),max_full_intertwiner_error=maxerr,rows=rows)

def gauge_basis(L,q):
    # Positive composite charge one, static opposite charge at site zero.
    states=[]
    for x in range(L):
        for w in range(q):
            e=[];a=w
            for i in range(L):
                a=(a-int(i==x)+int(i==0))%q;e.append(a)
            assert all((e[i-1]-e[i]-int(i==x)+int(i==0))%q==0 for i in range(L))
            states.append((x,tuple(e)))
    ix={s:i for i,s in enumerate(states)};S=np.zeros((L*q,L*q))
    for j,(x,e) in enumerate(states):
        ef=list(e);ef[x]=(ef[x]+1)%q;S[ix[((x+1)%L,tuple(ef))],j]=1
    assert np.max(abs(S.T@S-np.eye(L*q)))<1e-12
    assert np.max(abs(np.linalg.matrix_power(S,L*q)-np.eye(L*q)))<1e-12
    return states,S

def polar_unitary(U):
    val,W=np.linalg.eig(U);W/=np.linalg.norm(W,axis=0)
    return val,W

def assisted(w,V,U):
    N=len(w)//2;A=w.reshape(2,N);rho=A@A.conj().T
    z=float(np.trace(rho@Z).real);c=complex(np.trace(rho@X).real,np.trace(rho@Y).real)
    D=math.sqrt(max(0.,1-z*z))
    if min(np.linalg.eigvalsh(rho))<1e-9 or D<1e-9:return None
    theta=np.angle(c);shift=math.acos(min(1.,abs(c)/D));ph=[theta+shift,theta-shift]
    states=[np.array([math.sqrt((1+z)/2),np.exp(1j*t)*math.sqrt((1-z)/2)]) for t in ph]
    C=np.column_stack(states)/math.sqrt(2)
    assert np.max(abs(C@C.conj().T-rho))<1e-10
    B=np.linalg.pinv(A)@C;orth=float(np.max(abs(B.conj().T@B-I)))
    assert orth<1e-9
    assert np.max(abs(A@B-C))<1e-9
    # Conditional Z rotations in the purifying gauge basis, preserve directional z.
    fixed=np.column_stack([Rz(theta-t)@C[:,j] for j,t in enumerate(ph)])
    recovered=(fixed@B.conj().T).reshape(-1)
    rr=recovered.reshape(2,N);red=rr@rr.conj().T
    cz=float(np.trace(red@Z).real);cc=complex(np.trace(red@X).real,np.trace(red@Y).real)
    assert abs(cz-z)<1e-9 and abs(abs(cc)-D)<1e-9 and abs(np.trace(red@red)-1)<1e-9
    oldv=float(np.vdot(w,V@w).real);newv=float(np.vdot(recovered,V@recovered).real)
    stat=float(1-abs(np.vdot(recovered,U@recovered))**2)
    return dict(original_clock_norm=abs(c),assisted_max_clock_norm=D,
                directional_z_error=abs(cz-z),purification_basis_residual=orth,
                purity_after=float(np.trace(red@red).real),
                pre_stationary_step_current=oldv,post_recovery_step_current=newv,
                current_change=newv-oldv,nonstationarity_after=stat)

def gauge(L,q,epsilon):
    s,S=gauge_basis(L,q);N=len(s);iq=np.eye(N);a=.35;n=math.cos(a);m=math.sin(a);delta=-.1;twist=.137
    # Dressed rotor mass quadrature phase derives from its onsite number-energy kick.
    C=math.cos(delta)*X+math.sin(delta)*Y
    p=np.exp(-1j*(twist+delta))*S
    U0=n*np.block([[p,np.zeros_like(p)],[np.zeros_like(p),p.conj().T]])-1j*m*np.kron(C,iq)
    e=np.array([sum(cost(q,x,1.) for x in ef) for _,ef in s])
    K=np.kron(I,np.diag(np.exp(-1j*epsilon*e)))
    U=K@U0;dU=K@(n*np.block([[-1j*p,np.zeros_like(p)],[np.zeros_like(p),1j*p.conj().T]]))
    V=1j*U.conj().T@dU;assert np.max(abs(V-V.conj().T))<1e-12 and np.max(abs(U.conj().T@U-np.eye(2*N)))<1e-12
    B=np.kron(X,iq);G=np.kron(Y,iq);ZZ=np.kron(Z,iq)
    avg_err=float(np.max(abs(V-(ZZ+U.conj().T@ZZ@U)/2)));assert avg_err<1e-10
    val,W=polar_unitary(U)
    min_gap=min(abs(val[j]-val[k]) for j,k in itertools.combinations(range(2*N),2))
    assert min_gap>1e-7
    vc=np.array([np.vdot(w,V@w).real for w in W.T]);b=np.array([np.vdot(w,B@w).real for w in W.T]);c=np.array([np.vdot(w,G@w).real for w in W.T])
    deficit=vc*vc+b*b+c*c-1
    eqerr=0.
    for j,w in enumerate(W.T):
        reduced=w.reshape(2,N)@w.reshape(2,N).conj().T
        zz=float(np.trace(reduced@Z).real);linear=2*(1-float(np.trace(reduced@reduced).real))
        eqerr=max(eqerr,abs(zz-vc[j]),abs(-deficit[j]-linear))
    assert eqerr<1e-9
    # Positive quasiphase branch projector and actual projected operator identity.
    P=W[:,np.angle(val)<0];P=P@P.conj().T
    obs=[P@x@P for x in [V,B,G]];opres=float(np.linalg.norm(sum(x@x for x in obs)-P,2))
    if epsilon==0:assert max(abs(deficit))<1e-9 and opres<1e-8
    # Numeric actual eigenphase derivative from infinitesimal onsite reference perturbation, all operators.
    h=1e-6;diff=0.
    for O,expected in [(B,b),(G,c)]:
        Sp=math.cos(h)*np.eye(2*N)-1j*math.sin(h)*O
        Sm=Sp.conj().T
        vp=np.linalg.eigvals(Sp@U);vm=np.linalg.eigvals(Sm@U)
        for j,z in enumerate(val):
            zp=vp[np.argmin(abs(vp-z))];zm=vm[np.argmin(abs(vm-z))]
            d=-np.angle(zp/zm)/(2*h);diff=max(diff,abs(d-expected[j]))
    # Exact shift/electric commutator resource cost.
    M=np.diag(e)@S-S@np.diag(e)
    c_norm=float(np.linalg.norm(M,2));dmax=max(abs(e[np.argmax(S[:,j])]-e[j]) for j in range(N))
    assert abs(c_norm-dmax)<1e-12
    # Several inequivalent eigenstates can attain the same worst defect.
    # Fix a deterministic quasiphase tie-break rather than a floating argmax.
    max_deficit=np.max(abs(deficit)); tied=np.flatnonzero(abs(deficit)>=max_deficit-1e-10)
    i=int(tied[np.argmin(np.angle(val[tied]))])
    return dict(sites=L,clock_order=q,gauss_field_dimension=N,full_dimension=2*N,electric_kick=epsilon,
                min_eigenvalue_separation=float(min_gap),clock_velocity_identity_max_deficit=float(max(abs(deficit))),
                mean_identity_deficit=float(np.mean(deficit)),projected_operator_identity_residual=opres,velocity_pre_post_operator_residual=avg_err,entropy_defect_identity_residual=eqerr,assisted_recovery=assisted(W[:,i],V,U),
                eigenphase_clock_derivative_residual=diff,electric_shift_commutator_norm=c_norm,
                worst_branch=dict(v=float(vc[i]),c1=float(b[i]),c2=float(c[i]),deficit=float(deficit[i])))

def Rz(theta):return np.diag([np.exp(-1j*theta/2),np.exp(1j*theta/2)])
def Raxis(angle,theta):return math.cos(angle)*I-1j*math.sin(angle)*(math.cos(theta)*X+math.sin(theta)*Y)
def transport():
    errors=[];rows=[];raw=[]
    for _ in range(200):
        n=int(rng.integers(2,11));th=rng.uniform(-math.pi,math.pi,size=n);a=rng.uniform(.01,.25,size=n)
        v=np.array([1.,0.],complex);w=v.copy()
        for t in range(n):
            if t:
                v=Rz(th[t]-th[t-1])@v
            v=Raxis(a[t],th[t])@v
            w=Raxis(a[t],th[t])@w
        target=math.sin(sum(a))**2
        errors.append(abs(abs(v[1])**2-target));raw.append(abs(abs(w[1])**2-target))
    assert max(errors)<1e-12
    # Two intervals and gauge link residual orientation, clock measures Wilson cosine.
    for q in [3,5,7]:
        for phase in range(q):
            d=2*math.pi*phase/q
            for a,b in [(math.pi/4,math.pi/4),(.3,.4),(.5,.2)]:
                # axes initial theta1=0, theta2=d; transporter zero/mismatch d
                z=Raxis(b,d)@Raxis(a,0.)@np.array([1.,0.])
                target=math.sin(b)**2*math.cos(a)**2+math.cos(b)**2*math.sin(a)**2+2*math.sin(a)*math.cos(a)*math.sin(b)*math.cos(b)*math.cos(d)
                assert abs(abs(z[1])**2-target)<1e-12
                rows.append(dict(q=q,phase=phase,angles=[a,b],completion=float(abs(z[1])**2),analytic=target))
    # Coherent phase register superposition: preserve relative path amplitudes, trace only clock at readout.
    q=5;weights=np.array([.1,.2,.3,.25,.15]);a=math.pi/4
    joint=np.array([math.sqrt(w)*(Raxis(a,2*math.pi*j/q)@Raxis(a,0.)@np.array([1.,0.])) for j,w in enumerate(weights)])
    prob=float(np.sum(abs(joint[:,1])**2));hol=np.dot(weights,np.exp(2j*np.pi*np.arange(q)/q))
    assert abs(prob-(1+hol.real)/2)<1e-12
    repaired=np.array([math.sqrt(w)*(Raxis(a,2*math.pi*j/q)@Rz(2*math.pi*j/q)@Raxis(a,0.)@np.array([1.,0.])) for j,w in enumerate(weights)])
    assert abs(np.sum(abs(repaired[:,1])**2)-1)<1e-12
    return dict(random_paths=200,max_covariant_transport_error=max(errors),max_without_transport_error=max(raw),
                two_interval_checks=rows,quantum_link_example=dict(weights=weights.tolist(),clock_completion=prob,Wilson_real=float(hol.real),Wilson_imag=float(hol.imag),repaired_completion=float(np.sum(abs(repaired[:,1])**2))))

def main():
    data=[]
    for L,q in [(3,3),(4,3),(3,5),(5,5),(4,7)]:
        for e in [0.,.02,.1,.4,1.]:
            data.append(gauge(L,q,e))
    return dict(rotor=rotor_controls(),quantum_gauge_shift=data,clock_transport=transport())
if __name__=='__main__':print(json.dumps(main(),indent=2))
