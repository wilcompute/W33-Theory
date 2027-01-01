"""Real-time metric branch influence in a positive harmonic field."""
import itertools as it
import json
import numpy as np
import scipy.linalg as la

def run():
    nside=3
    coords=list(it.product(range(nside),repeat=3));N=len(coords);lookup={x:i for i,x in enumerate(coords)}
    eye=np.eye(N);zero=np.zeros((N,N));mass2=.7
    edges=[];Ds=[]
    for a in range(3):
        D=np.zeros((N,N))
        for x in coords:
            xx=list(x);xx[a]=(xx[a]+1)%nside;i,j=lookup[x],lookup[tuple(xx)]
            D[i,i]=-1;D[i,j]=1
            edges.append((i,j,a,eye[i]-eye[j]))
        Ds.append(D)
    Om=np.block([[zero,eye],[-eye,zero]])
    def block(K,M):return la.block_diag(K,M)
    def local(eps,nu,S,der=0):
        tr=S.sum(1)
        if der==0:
            M=np.diag(np.exp(eps*(nu-tr)));K=mass2*np.diag(np.exp(eps*(nu+tr)))
        else:
            M=np.diag((nu-tr)**der);K=mass2*np.diag((nu+tr)**der)
        for i,j,a,d in edges:
            alpha=(tr[i]+tr[j])/2-S[i,a]-S[j,a]
            c=(np.exp(eps*(alpha+nu[i]))+np.exp(eps*(alpha+nu[j])))/2 if der==0 else ((alpha+nu[i])**der+(alpha+nu[j])**der)/2
            K+=c*np.outer(d,d)
        return block(K,M)
    def global_(eps,nu,S,der=0):
        tr=np.trace(S)
        C=(nu+tr)*np.eye(3)-2*S
        if der==0:
            M=np.exp(eps*(nu-tr))*eye;K=mass2*np.exp(eps*(nu+tr))*eye;A=la.expm(eps*C)
        else:
            M=(nu-tr)**der*eye;K=mass2*(nu+tr)**der*eye;A=np.linalg.matrix_power(C,der)
        K+=sum(A[i,j]*Ds[i].T@Ds[j] for i in range(3) for j in range(3))
        return block(K,M)
    H0=local(0,np.zeros(N),np.zeros((N,3)))
    A0=Om@H0
    lam,Q=np.linalg.eigh(H0[:N,:N]);w=np.sqrt(lam)
    cov0=block((Q/(2*w))@Q.T,(Q*(w/2))@Q.T)
    Fc=np.vstack((Q/np.sqrt(2*w),1j*Q*np.sqrt(w/2)))
    pairs=list(it.combinations_with_replacement(range(N),2));Delta=np.array([w[i]+w[j] for i,j in pairs])
    def amp(O):
        B=Fc.T@O@Fc
        return np.array([B[i,j]/(np.sqrt(2) if i==j else 1) for i,j in pairs])
    def mean(O,C=cov0):return .5*float(np.trace(O@C))
    def evolve(H,t):
        S=la.expm(Om@H*t)
        assert np.max(abs(S@Om@S.T-Om))<1e-9
        return S@cov0@S.T
    def K0(a,b):return -2*np.real(np.vdot(a,b/Delta))
    def Kt(a,b,t):
        return 2*np.imag(np.vdot(a,b*(1-np.exp(-1j*Delta*t))/(1j*Delta)))
    def E0(H):
        k,m=H[:N,:N],H[N:,N:]
        M=np.sqrt(m.diagonal())
        return .5*np.sqrt(np.linalg.eigvalsh((M[:,None]*k)*M[None,:])).sum()
    zeroS=np.zeros((N,3));zeroNu=np.zeros(N)
    hs=[local(0,eye[x],zeroS,1) for x in range(N)]
    assert np.max(abs(sum(hs)-H0))<1e-12
    # Energy current divergence, full quadratic operator Ward.
    div=[np.zeros_like(H0) for _ in range(N)]
    for i,j,a,d in edges:
        B=.5*np.outer(d,eye[i]+eye[j])
        J=np.block([[zero,B],[B.T,zero]])
        div[i]+=J;div[j]-=J
    operator_error=max(np.max(abs(A0.T@h+h@A0+J)) for h,J in zip(hs,div))
    spectral_error=max(np.max(abs(amp(J)+1j*Delta*amp(h))) for h,J in zip(hs,div))
    assert operator_error<1e-12 and spectral_error<1e-11
    # Probe contact and retarded Ward for all energy sites with six homogeneous stresses.
    names=[];sources=[]
    def add(name,fn):
        names.append(name);sources.append(fn)
    add('uniform_lapse',lambda eps,der=0:global_(eps,1,np.zeros((3,3)),der))
    for i,j in it.combinations_with_replacement(range(3),2):
        S=np.zeros((3,3));S[i,j]=S[j,i]=1 if i==j else 1/np.sqrt(2)
        add(f'strain_{i}{j}',lambda eps,der=0,S=S:global_(eps,0,S,der))
    add('local_lapse',lambda eps,der=0:local(eps,eye[0],zeroS,der))
    S=zeroS.copy();S[0,0]=1;S[0,1]=-1
    add('local_shear',lambda eps,der=0:local(eps,zeroNu,S,der))
    S2=zeroS.copy();S2[:,0]=np.cos(2*np.pi*np.array(coords)[:,0]/nside)
    add('periodic_strain',lambda eps,der=0:local(eps,zeroNu,S2,der))
    add('mixed_local',lambda eps,der=0:local(eps,.3*eye[0],.7*S,der))
    ops=[fn(0,1) for fn in sources];amps=[amp(O) for O in ops]
    hm=[amp(h) for h in hs];jm=[amp(J) for J in div]
    ward_count=0;ward_error=0.;contact_max=0.
    for t in (.07,.3,.8,1.7):
      for h,j in zip(hm,jm):
       for b in amps:
        dt=2*np.imag(np.vdot(h,b*(-1j*Delta)*np.exp(-1j*Delta*t)))
        jd=2*np.imag(np.vdot(j,b*np.exp(-1j*Delta*t)))
        ward_error=max(ward_error,abs(dt+jd))
        contact_max=max(contact_max,abs(2*np.imag(np.vdot(h,b))))
        ward_count+=1
    assert ward_error<1e-10
    # Mixed energy-density/current response with nonzero contact commutator:
    # use current divergence as a probe (its amplitudes are complex).
    h,b=hm[0],jm[0]; contact=2*np.imag(np.vdot(h,b))
    assert abs(contact)>1e-4
    comm=mean(hs[0]@Om@div[0]-div[0]@Om@hs[0])
    assert abs(comm-contact)<1e-12
    integrated=[]
    for t in (.1,.3,.8,1.7):
        boundary=2*np.imag(np.vdot(h,b*np.exp(-1j*Delta*t)))
        integral=Kt(jm[0],b,t)
        assert abs(boundary+integral-contact)<1e-10
        integrated.append(float(abs(boundary+integral-contact)))
    # Static vacuum Hessian includes second metric derivative (contact/seagull).
    static=[]
    eps=2e-3
    for name,fn,O,a in zip(names,sources,ops,amps):
        seagull=mean(fn(0,2))
        pair=K0(a,a)
        predicted=seagull+pair
        # Fourth-order centered Richardson derivative reduces cancellation
        # from dividing an energy subtraction by the square of a tiny step.
        def d2(h):
            return (E0(fn(h))+E0(fn(-h))-2*E0(H0))/h**2
        fd=(4*d2(eps/2)-d2(eps))/3
        assert abs(fd-predicted)<2e-5*max(1,abs(predicted))
        static.append(dict(name=name,contact=seagull,pair=pair,predicted=predicted,finite_difference=float(fd),error=float(abs(fd-predicted))))
    # Actual real-time Gaussian common branch under metric perturbation;
    # derivative of difference-probe phase equals stress expectation on that branch.
    dyn=[];step=1e-4;maxerror=0.
    for name,fn,a in zip(names,sources,amps):
      for t in (.15,.5,1.2):
        Cplus=evolve(fn(step),t);Cminus=evolve(fn(-step),t)
        for dst in (1,2,3,6,7,8,9,10):
          response=(mean(ops[dst],Cplus)-mean(ops[dst],Cminus))/(2*step)
          pred=Kt(amps[dst],a,t)
          err=abs(response-pred);maxerror=max(maxerror,err)
          assert err<3e-5*max(1,abs(pred))
          dyn.append(dict(src=name,dst=names[dst],t=t,response=response,predicted=pred,error=err))
    for t in (.3,.7,1.1):
        assert np.max(abs(evolve(global_(.4,1,np.zeros((3,3))),t)-cov0))<1e-10
    # The even-frequency adiabatic inertial kernel is a Gram matrix.
    allM=np.array([[2*np.real(np.vdot(a,b/Delta**3)) for b in amps] for a in amps])
    assert np.linalg.eigvalsh(allM).min()>-1e-12
    M=allM[1:7,1:7];G=np.eye(6);trace=np.array([1.,0,0,1,0,1]);G-=np.outer(trace,trace)
    volume=trace/np.sqrt(3);shear=np.array([1.,0,0,-1,0,0])/np.sqrt(2)
    assert volume@M@volume>0 and shear@M@shear>0 and volume@G@volume<0
    # Independently extract the low-frequency coefficient from actual spectral susceptibility.
    freq=[]
    for nu in (.01,.03,.1,.2):
        Knu=np.array([[-2*np.real(np.vdot(a,b*Delta/(Delta**2-nu**2))) for b in amps[1:7]] for a in amps[1:7]])
        Kzero=np.array([[K0(a,b) for b in amps[1:7]] for a in amps[1:7]])
        measured=-(Knu-Kzero)/nu**2
        freq.append(dict(nu=nu,error=float(np.max(abs(measured-M)))))
    # Test a literal discrete spatial deformation against the metric tangent.
    # On 1D slices the centred field Lie generator does not obey Leibniz.
    # Use fixed length 2pi and compare cutoff operator vs smooth Fourier subspace.
    spatial=[]
    for n in (9,17,33,65,129):
        a=2*np.pi/n;x=np.arange(n)*a
        I=np.eye(n);D=(np.roll(I,-1,axis=1)-np.roll(I,1,axis=1))/(2*a)
        F=(np.roll(I,-1,axis=1)-I)/a
        K=mass2*I+F.T@F
        v=np.sin(x);slope=D@v
        B=np.diag(v)@D
        # metric strain in one spatial dimension: kinetic weight exp(-s),
        # mass weight exp(s), link gradient exp(-average s).
        Mfield=-B-B.T;Kfield=B.T@K+K@B
        Mgeom=-np.diag(slope)
        Kgeom=mass2*np.diag(slope)-F.T@np.diag((slope+np.roll(slope,-1))/2)@F
        # same-sign pullback of fields and metric should leave H invariant.
        Rm=Mfield+Mgeom;Rk=Kfield+Kgeom
        # Invariant generator convention delta p=-B^T p, mass variation cancels.
        u=np.exp(1j*x[:,None]*np.arange(-2,3)[None,:])/np.sqrt(n)
        smooth_m=np.linalg.norm(u.conj().T@Rm@u)
        smooth_k=np.linalg.norm(u.conj().T@Rk@u)
        full_m=np.linalg.norm(Rm,2)
        assert full_m>.5
        spatial.append(dict(n=n,full_kinetic_mismatch=float(full_m),smooth_kinetic=float(smooth_m),smooth_potential=float(smooth_k)))
    return dict(spatial_sites=N,two_particle_transitions=len(pairs),energy_ward_operator_error=operator_error,energy_ward_spectral_error=spectral_error,ward_tests=ward_count,ward_error=ward_error,contact_current_probe=float(contact),contact_commutator=float(comm),integrated_contact_errors=integrated,spatial_deformation=spatial,static=static,dynamic=dyn,max_dynamic_error=maxerror,inertial_eigenvalues=np.linalg.eigvalsh(M).tolist(),inertial_all_min=float(np.linalg.eigvalsh(allM).min()),inertial_volume=float(volume@M@volume),inertial_shear=float(shear@M@shear),deWitt_volume=float(volume@G@volume),deWitt_shear=float(shear@G@shear),matrix=M.tolist(),frequency=freq,uniform_lapse_norm=float(np.linalg.norm(amps[0])))
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
