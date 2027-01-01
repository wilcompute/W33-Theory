"""Two-clock Dirac/Hopf geometry, boost filters and finite-copy proper-time obstruction."""
import itertools,json,math
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh,expm,polar
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import eigsh
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.])
sigma=[X,Y,Z];alpha=[np.kron(Z,x) for x in sigma];beta=np.kron(X,I);gamma=np.kron(Y,I);G=alpha+[beta,gamma];I4=np.eye(4)
rng=np.random.default_rng(3382)
def unit(z):return z/np.linalg.norm(z)
def pure():return unit(rng.normal(size=4)+1j*rng.normal(size=4))
def vec(psi):return np.array([np.vdot(psi,g@psi).real for g in G])
def mat(n):return sum(x*g for x,g in zip(n,G))
def clif():
    r=max(float(np.max(abs(x@y+y@x-2*(i==j)*I4))) for i,x in enumerate(G) for j,y in enumerate(G))
    assert r<1e-12
    prod=G[0]@G[1]@G[2]@G[3]@G[4]
    assert np.max(abs(prod+I4))<1e-12
    return dict(anticommutator_residual=r,gamma_product_trace=float(np.trace(prod).real))

def hopf():
    err=0.;fib=0.;projector=0.;phase=0.;ent=0.;mixed=[]
    for _ in range(512):
        psi=pure();n=vec(psi);u,w=psi[:2],psi[2:]
        overlap=np.vdot(u,w)
        imbalance=float(np.vdot(u,u).real-np.vdot(w,w).real)
        C=2*abs(np.linalg.det(np.column_stack((u,w))))
        ent=max(ent,abs(n[:3]@n[:3]-imbalance*imbalance-C*C),abs(n[3:]@n[3:]+imbalance*imbalance+C*C-1))
        err=max(err,abs(n@n-1),abs(n[3]-2*overlap.real),abs(n[4]-2*overlap.imag),
                abs(1-n[:3]@n[:3]-4*abs(overlap)**2))
        P=(I4+mat(n))/2
        projector=max(projector,float(np.max(abs(P@P-P))),float(np.max(abs(P@psi-psi))),max(float(np.max(abs(P@g@P-c*P))) for c,g in zip(n,G)))
        vals,V=eigh(P);b=V[:,-2:];q=unit(rng.normal(size=2)+1j*rng.normal(size=2));phi=b@q
        fib=max(fib,float(np.max(abs(vec(phi)-n))))
        theta=rng.uniform(-math.pi,math.pi);R=np.diag([np.exp(-1j*theta/2)]*2+[np.exp(1j*theta/2)]*2)
        rot=vec(R@psi);phase=max(phase,float(np.max(abs(rot[:3]-n[:3]))),abs(rot[3]+1j*rot[4]-np.exp(1j*theta)*(n[3]+1j*n[4])))
    for _ in range(100):
        M=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));rho=M@M.conj().T;rho/=np.trace(rho)
        n=np.array([np.trace(rho@g).real for g in G]);mixed.append(1-n@n)
    assert min(mixed)>0 and max(err,fib,projector,phase)<1e-11
    # Mixture of two lightlike opposite velocities has zero mean velocity, zero clock quadratures.
    rho=np.diag([.5,.5,0,0]);n=[float(np.trace(rho@g).real) for g in G]
    return dict(pure_samples=512,max_sphere_overlap_residual=err,max_fiber_residual=fib,
                max_projector_residual=projector,max_clock_phase_rotation_residual=phase,max_entanglement_velocity_identity_residual=ent,
                mixed_samples=100,min_mixed_deficit=min(mixed),max_mixed_deficit=max(mixed),
                null_mixture=dict(current_and_clock_vector=n,mean_velocity_dilation=1.,clock_norm=0.))

def boostS(n,eta):
    return math.cosh(eta/2)*I4+math.sinh(eta/2)*mat(list(n)+[0,0])
def bpred(v,c,n,eta):
    q=float(v@n);N=math.cosh(eta)+math.sinh(eta)*q
    vp=(v-q*n+(q*math.cosh(eta)+math.sinh(eta))*n)/N
    return vp,c/N,N

def boosts():
    res=0.;rotres=0.;mures=0.;emin=0.;metrics=[];data=[];filterchecks=[]
    for _ in range(256):
        psi=pure();v=vec(psi);n=unit(rng.normal(size=3));eta=float(rng.uniform(-1.4,1.4));S=boostS(n,eta)
        pred,c,N=bpred(v[:3],v[3:],n,eta);w=S@psi
        u=unit(w);actual=vec(u)
        res=max(res,float(np.max(abs(actual-np.r_[pred,c]))),abs(np.vdot(w,w).real-N))
        K=math.exp(-abs(eta)/2)*S
        p=float(np.vdot(K@psi,K@psi).real);assert p<=1+1e-12
        emin=max(emin,abs(p-math.exp(-abs(eta))*N))
        # Velocity metric: round sphere slice rescaled by proper rate equals induced Minkowski hyperboloid metric.
        x=v[:3];d=math.sqrt(1-x@x);dx=rng.normal(size=3)
        ds=-x@dx/d
        round_metric=(dx@dx+ds*ds)/(d*d)
        dg=(x@dx)/(d**3);dpos=dx/d+x*dg
        hyper=-dg*dg+dpos@dpos
        metrics.append(abs(round_metric-hyper)/max(1.,abs(hyper)))
        # Composition and Wigner polar rotation.
        n2=unit(rng.normal(size=3));eta2=float(rng.uniform(-1.2,1.2));S2=boostS(n2,eta2)
        M=S2@S;R,H=polar(M,side='left')  # M=H R
        c1=math.cosh(eta/2);s1=math.sinh(eta/2);c2=math.cosh(eta2/2);s2=math.sinh(eta2/2)
        scalar=c1*c2+s1*s2*(n2@n);cross=s1*s2*np.cross(n2,n)
        R2=(scalar*I+1j*sum(t*g for t,g in zip(cross,sigma)))/math.sqrt(scalar*scalar+cross@cross)
        rotres=max(rotres,float(np.max(abs(R-np.kron(I,R2)))))
        pp,cc,_=bpred(pred,c,n2,eta2);ww=vec(unit(M@psi))
        mures=max(mures,float(np.max(abs(ww-np.r_[pp,cc]))))
        if len(data)<8:data.append(dict(first_eta=eta,second_eta=eta2,wigner_angle=2*math.atan2(np.linalg.norm(cross),scalar),success_probability=p))
    # Trace-distance amplification prohibits a deterministic normalized boost channel.
    for eta in [.2,.6,1.2,2.]:
        theta=.2
        before=math.sin(theta);after=math.sin(math.atan(math.exp(eta)*math.tan(theta)))
        assert after>before
        filterchecks.append(dict(eta=eta,before=before,after=after,amplification=after-before))
    assert max(res,rotres,mures,emin,max(metrics))<1e-9
    return dict(boost_trials=256,max_boost_residual=res,max_polar_rotation_residual=rotres,
                max_two_boost_composition_residual=mures,max_success_probability_residual=emin,
                max_conformal_metric_relative_error=max(metrics),examples=data,trace_distance_amplification=filterchecks)

def curvature():
    # Evaluate Chern density on random oriented tangent frames and local noncommutation.
    maxerr=0.;comm=[]
    for _ in range(64):
        M=rng.normal(size=(5,5));Q,_=np.linalg.qr(M)
        if np.linalg.det(Q)<0:Q[:,-1]*=-1
        n=Q[:,4];P=(I4+mat(n))/2;d=[mat(Q[:,j])/2 for j in range(4)]
        coeff=sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))*np.trace(P@d[p[0]]@d[p[1]]@d[p[2]]@d[p[3]]) for p in itertools.permutations(range(4)))
        maxerr=max(maxerr,abs(coeff+3))
        F12=P@(d[0]@d[1]-d[1]@d[0])@P;F23=P@(d[1]@d[2]-d[2]@d[1])@P
        comm.append(float(np.linalg.norm(F12@F23-F23@F12)))
    assert maxerr<1e-10 and min(comm)>0
    # Berry and boost-transport connection from canonical normalized boost frame.
    rest=np.vstack((I,I))/math.sqrt(2);rows=[];h=1e-6
    for eta in [.2,.6,1.2,2.]:
        n=np.array([0.,0.,1.]);np1=np.array([math.sin(h),0.,math.cos(h)]);nm1=np.array([-math.sin(h),0.,math.cos(h)])
        S=boostS(n,eta);dS=(boostS(np1,eta)-boostS(nm1,eta))/(2*h);gam=math.cosh(eta)
        W=S@rest/math.sqrt(gam);dW=dS@rest/math.sqrt(gam)
        berry=W.conj().T@dW;wigner=rest.conj().T@np.linalg.inv(S)@dS@rest
        targetB=1j*(gam-1)/(2*gam)*Y;targetW=-1j*(gam-1)/2*Y
        err=max(float(np.max(abs(berry-targetB))),float(np.max(abs(wigner-targetW))))
        assert err<1e-8
        rows.append(dict(rapidity=eta,gamma=gam,berry_norm=float(np.linalg.norm(berry)),boost_rotation_norm=float(np.linalg.norm(wigner)),residual=err))
    return dict(tangent_frames=64,chern_density=-3,volume_S4=8*math.pi**2/3,chern_trace_integral=-8*math.pi**2,
                second_chern_antihermitian_convention=1,max_density_residual=maxerr,
                minimum_curvature_commutator_norm=min(comm),berry_vs_boost=rows)

def continuum():
    rows=[];res=0.;finite=0.
    for p in [np.array([0,0,0]),np.array([.3,-.5,.7]),np.array([1.4,.2,-.1])]:
        for m in [.2,.7,1.3]:
            E=math.hypot(float(np.linalg.norm(p)),m);v=p/E;D=m/E
            for theta in np.linspace(0,2*math.pi,17,endpoint=False):
                H=mat(np.r_[p,m*math.cos(theta),m*math.sin(theta)]);P=(I4+H/E)/2
                for g,t in zip(G,np.r_[v,D*math.cos(theta),D*math.sin(theta)]):
                    res=max(res,float(np.max(abs(P@g@P-t*P))))
                delta=.00001
                a=(math.sqrt(E*E+delta*delta+2*m*delta*math.cos(theta))-math.sqrt(E*E+delta*delta-2*m*delta*math.cos(theta)))/(2*delta)
                b=(math.sqrt(E*E+delta*delta+2*m*delta*math.sin(theta))-math.sqrt(E*E+delta*delta-2*m*delta*math.sin(theta)))/(2*delta)
                finite=max(finite,abs(math.hypot(a,b)-D))
                if abs(theta)<1e-12:rows.append(dict(p=list(map(float,p)),m=m,D=D))
    assert res<1e-11 and finite<1e-8
    return dict(samples=3*3*17,max_projected_clock_velocity_residual=res,max_finite_difference_norm_error=finite,examples=rows)

def two_references():
    # Two separate pointers initially |+>_X, sequential weak Z-controlled β then γ.
    p=np.array([1.,1.])/math.sqrt(2);maxerr=0.;back=0.
    for _ in range(200):
        psi=pure();n=vec(psi);g=float(rng.uniform(.01,.55))
        s=np.kron(np.kron(psi,p),p).reshape(4,2,2)
        for i,z in enumerate([1,-1]):s[:,i,:]=(math.cos(g)*I4-1j*z*math.sin(g)*beta)@s[:,i,:]
        for j,z in enumerate([1,-1]):s[:,:,j]=(math.cos(g)*I4-1j*z*math.sin(g)*gamma)@s[:,:,j]
        w=s.reshape(-1)
        y1=np.vdot(w,np.kron(np.kron(I4,Y),I)@w).real
        y2=np.vdot(w,np.kron(np.kron(I4,I),Y)@w).real
        # exp(-ig b Z) rotates |+x> towards +y.
        maxerr=max(maxerr,abs(y1/math.sin(2*g)-n[3]),abs(y2/(math.sin(2*g)*math.cos(2*g))-n[4]))
        back=max(back,abs(y2/math.sin(2*g)-n[4]))
    assert maxerr<1e-11
    return dict(samples=200,max_calibrated_quadrature_residual=maxerr,max_uncorrected_second_pointer_error=back)

def autonomous_clock():
    rows=[];phaseerr=0.;specerr=0.
    for m in [.2,.7,1.3]:
        for p in [0.,.5,1.4]:
            E=math.hypot(m,p);D=m/E
            for g in [.04,.01,.002]:
                # helicity-resolved carrier; full 3D rotations reduce to p Z for this sector.
                ideal=[];spect=math.sqrt(m*m+g*g)
                ep=math.hypot(p,spect+g);em=math.hypot(p,spect-g);rate=(ep-em)/(2*g)
                assert rate>=D-1e-11
                t=math.pi/(4*g*D) # ideal reference population .5
                for theta in [0.,.7,1.6,2.9]:
                    Hc=p*Z+m*(math.cos(theta)*X+math.sin(theta)*Y)
                    H=np.kron(Hc,I)+g*(np.kron(X,X)+np.kron(Y,Y))
                    val,W=eigh(H);ref=np.array([0.,1.]) # swap initial below: start physical |0>.
                    ref=np.array([1.,0.]);u=eigh(Hc)[1][:,-1]
                    state=np.kron(u,ref);out=W@(np.exp(-1j*t*val)*(W.conj().T@state))
                    prob=float(sum(abs(out.reshape(2,2)[:,1])**2));ideal.append(prob)
                    specerr=max(specerr,float(max(abs(val-[-ep,-em,em,ep]))))
                phaseerr=max(phaseerr,max(ideal)-min(ideal))
                rows.append(dict(m=m,p=p,g=g,D=D,exact_dressed_frequency_rate=rate,
                                 finite_dressed_rate_deficit=rate-D,ideal_probability=.5,actual_probability=ideal[0],
                                 phase_probability_spread=max(ideal)-min(ideal),time=t))
    assert phaseerr<1e-9 and specerr<1e-11
    return dict(settings=len(rows),max_phase_probability_residual=phaseerr,max_spectrum_residual=specerr,rows=rows)

def lift_operator(O,k):
    kept=[i for i in range(3) if i!=k];p,q=kept;A=np.zeros((27,27),complex)
    for ii,x in enumerate(itertools.product(range(3),repeat=3)):
        j=(x[q]-x[p])*pow(q-p,-1,3)%3;a=(x[p]-p*j)%3;b=(a+k*j)%3
        for jj in range(3):
            aa=(b-k*jj)%3;y=list(x);y[p]=(aa+p*jj)%3;y[q]=(aa+q*jj)%3
            o=9*y[0]+3*y[1]+y[2];A[o,ii]=O[jj,j]
    return A

def protected_clock():
    C=np.zeros((27,3),complex)
    for j in range(3):
        for a in range(3):C[9*a+3*((a+j)%3)+(a+2*j)%3,j]=1/math.sqrt(3)
    ex=np.zeros((3,3),complex);ey=ex.copy();ex[:2,:2]=X;ey[:2,:2]=Y
    Lx=[lift_operator(ex,k) for k in range(3)];Ly=[lift_operator(ey,k) for k in range(3)]
    assert max(np.max(abs(A@C-C@B)) for A,B in zip(Lx+Ly,[ex]*3+[ey]*3))<1e-12
    m=.7;p=np.array([.4,-.3,.5]);g=.03;enc=np.kron(I4,C);rows=[]
    for theta in [.0,.7,1.9]:
        Hc=mat(np.r_[p,m*math.cos(theta),m*math.sin(theta)]);u=eigh(Hc)[1][:,-1]
        H=np.kron(Hc,np.eye(3))+g*(np.kron(beta,ex)+np.kron(gamma,ey))
        Hl=[np.kron(Hc,np.eye(27))+g*(np.kron(beta,A)+np.kron(gamma,B)) for A,B in zip(Lx,Ly)]
        Havg=sum(Hl)/3;psi=np.kron(u,[1.,0.,0.]);phys=enc@psi
        for T in [4.,13.]:
            target=enc@expm(-1j*T*H)@psi
            for k in range(3):
                for t in [0.,.4*T,T]:
                    actual=expm(-1j*(T-t)*Hl[k])@expm(-1j*t*Havg)@phys
                    rows.append(float(np.linalg.norm(actual-target)))
    assert max(rows)<1e-10
    return dict(physical_dimension=108,logical_dimension=12,located_loss_checks=len(rows),max_purification_residual=max(rows))

def ideals(pred):
    s={0};todo=[0];edges=[]
    while todo:
        I0=todo.pop()
        for k,p in enumerate(pred):
            if I0>>k&1 or I0&p!=p:continue
            J=I0|1<<k;edges.append((I0,J,k))
            if J not in s:s.add(J);todo.append(J)
    return sorted(s,key=lambda x:(x.bit_count(),x)),edges
def lift_poset(pred):
    s,_=ideals(pred)
    return [sum(1<<i for i,x in enumerate(s) if x!=J and x&J==x) for J in s]
def history_operators(pred):
    s,e=ideals(pred);R=len(pred);a={0:1};b={s[-1]:1};ins={I0:[] for I0 in s};out={I0:[] for I0 in s}
    for I0,J,k in e:ins[J].append(I0);out[I0].append(J)
    for I0 in s[1:]:a[I0]=sum(a[J] for J in ins[I0])
    for I0 in s[-2::-1]:b[I0]=sum(b[J] for J in out[I0])
    ix={I0:k for k,I0 in enumerate(s)};E=np.zeros((len(s),len(s)))
    for I0,J,k in e:
        r=I0.bit_count();E[ix[J],ix[I0]]=math.sqrt(float(F((r+1)*(R-r)*a[I0]*b[J],b[I0]*a[J])))/R
    return E+E.T,-1j*(E-E.T),np.array([x.bit_count() for x in s])

def history_processor():
    rect=[sum(1<<k for k,(a,b) in enumerate(itertools.product(range(2),range(3))) if (a,b)!=(i,j) and a<=i and b<=j) for i,j in itertools.product(range(2),range(3))]
    seq=[rect]
    for k in range(4):seq.append(lift_poset(seq[-1]))
    rows=[]
    for pred in [seq[2],seq[4]]:
        A,B,ranks=history_operators(pred);R=len(pred);Ddim=len(ranks)
        m=.7;p=1.1;D=m/math.hypot(m,p)
        for g in [.01,.002,.0005]:
            reference=[]
            for theta in [0.,.9,2.1]:
                Hc=p*Z+m*(math.cos(theta)*X+math.sin(theta)*Y);H=np.kron(Hc,np.eye(Ddim))+g*(np.kron(X,A)+np.kron(Y,B))
                vals,V=eigh(H);u=eigh(Hc)[1][:,-1];psi=np.kron(u,np.eye(Ddim)[:,0]);coef=V.conj().T@psi
                obs=[]
                for t in [math.pi*R/(4*g*D),math.pi*R/(2*g*D)]:
                    z=(V@(np.exp(-1j*t*vals)*coef)).reshape(2,Ddim)
                    dist=np.bincount(ranks,np.sum(abs(z)**2,axis=0),minlength=R+1);p0=math.sin(g*D*t/R)**2
                    ideal=np.array([math.comb(R,k)*p0**k*(1-p0)**(R-k) for k in range(R+1)])
                    obs.append(dict(rank_error=float(max(abs(dist-ideal))),completion=float(dist[-1]),dist=dist))
                reference.append(obs)
            phase_err=max(float(max(abs(reference[0][j]['dist']-r[j]['dist']))) for r in reference[1:] for j in range(2))
            assert phase_err<1e-8
            rows.append(dict(events=R,history_dimension=Ddim,g=g,D=D,
                             half_rank_probability_max_error=reference[0][0]['rank_error'],
                             completion_probability=reference[0][1]['completion'],
                             max_phase_dependence=phase_err))
    return rows

def channel():
    # Choi of Φ_-(ρ)=Trρ I−ρ, normalized convention.
    om=np.array([1.,0.,0.,1.])/math.sqrt(2);J=np.eye(4)/2-np.outer(om,om)
    vals=np.linalg.eigvalsh(J);assert np.allclose(vals,[-.5,.5,.5,.5])
    return dict(negative_chirality_choi_eigenvalues=vals.tolist(),cp=False)

def occupations(N):
    return [(a,b,c,N-a-b-c) for a in range(N+1) for b in range(N-a+1) for c in range(N-a-b+1)]
def collect(N,A,states,ix):
    ii=[];jj=[];ww=[]
    for j,x in enumerate(states):
        for a,b in itertools.product(range(4),repeat=2):
            if not A[a,b] or not x[b]:continue
            y=list(x);y[b]-=1;v=math.sqrt(x[b])*math.sqrt(y[a]+1);y[a]+=1
            ii.append(ix[tuple(y)]);jj.append(j);ww.append(A[a,b]*v)
    return coo_matrix((ww,(ii,jj)),shape=(len(states),len(states))).tocsr()

def spectra():
    rows=[]
    for N in range(2,19):
        # j± are fixed fully symmetric spins within each chirality occupation sector.
        spec=[]
        for np1 in range(N+1):
            nm=N-np1;jp=F(np1,2);jm=F(nm,2)
            K=abs(jp-jm)
            while K<=jp+jm:
                A=2*jp*(jp+1)+2*jm*(jm+1)-K*(K+1)
                Q=(1-F(4*A-3*N,N*(N-1)))/4
                spec.extend([Q]*int(2*K+1));K+=1
        assert len(spec)==math.comb(N+3,3)
        expect=-F(1,2*(N-1 if N%2==0 else N))
        assert min(spec)==expect and max(spec)<=1
        s=occupations(N);ix={x:i for i,x in enumerate(s)}
        m=[collect(N,A,s,ix) for A in alpha]
        Q=(eye(len(s),dtype=complex)-(sum(A@A for A in m)-3*N*eye(len(s)))/(N*(N-1)))/4
        if N<=10:
            vals=np.linalg.eigvalsh(Q.toarray());err=float(max(abs(vals-np.array(sorted(map(float,spec))))))
            # Null spinor (|+↑> + |−↓>)/sqrt2, exact v_z=1.
            # In symmetric occupation basis, its coefficients are sqrt(C(N,k)/2^N).
            u=np.array([math.sqrt(math.comb(N,x[0])/2**N) if x[1]==x[2]==0 else 0. for x in s])
            lam,V=eigh(Q.toarray());weights=abs(V.conj().T@u)**2
            clipped=float(np.dot(np.maximum(lam,0),weights));negative=float(sum(weights[lam<-1e-9]))
            mean=float(np.vdot(u,Q@u).real);assert abs(mean)<1e-10 and clipped<=-float(expect)+1e-10
        else:
            err=abs(float(eigsh(Q,k=1,which='SA',return_eigenvectors=False,tol=1e-10)[0])-float(expect));clipped=None;negative=None;mean=None
        assert err<1e-8
        rows.append(dict(copies=N,symmetric_dimension=len(s),exact_min=str(expect),exact_max=str(max(spec)),
                         max_numeric_spectrum_or_minimum_residual=err,
                         minimum_bias_shift=str(-expect),uniform_sqrt_clock_error_bound=2*math.sqrt(-float(expect)),
                         null_example_clipped_false_probability=clipped,null_example_negative_probability=negative))
    return rows

def main():
    return dict(clifford=clif(),hopf=hopf(),boosts=boosts(),curvature=curvature(),continuum=continuum(),
                two_references=two_references(),autonomous_clock=autonomous_clock(),protected_clock=protected_clock(),history_processor=history_processor(),channel=channel(),finite_copy=spectra())
if __name__=='__main__':print(json.dumps(main(),indent=2))
