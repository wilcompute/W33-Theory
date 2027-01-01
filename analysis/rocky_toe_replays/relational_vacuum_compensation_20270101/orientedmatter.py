"""Protected volume to quantized flux record via opposite adiabatic pumps."""
import numpy as np,json,math,itertools
P=[np.eye(2),np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.])]
def kron(seq):
    A=np.array([[1.]])
    for a in seq:A=np.kron(A,a)
    return A

def enc():
    s=np.array([0,1,-1,0])/np.sqrt(2);a=np.kron(s,s);b=np.zeros(16)
    for i,x in [(3,2),(12,2),(5,-1),(6,-1),(9,-1),(10,-1)]:b[i]=x/(2*np.sqrt(3))
    return np.column_stack((a,b))

def perm(q):
    S=np.zeros((16,16))
    for i in range(16):
        b=[i>>(3-j)&1 for j in range(4)];k=sum(b[q[j]]<<(3-j) for j in range(4));S[k,i]=1
    return S
def sign(q):return (-1)**sum(q[i]>q[j] for i in range(4) for j in range(i+1,4))
def volume_test():
    E=enc();V=sum(sign(q)*kron([P[j] for j in q]) for q in itertools.permutations(range(4)))
    C=perm([0,2,1,3])@perm([0,1,3,2])
    assert np.linalg.norm((8j*(C-C.T)-V)@E)<1e-12
    B=V/(8*np.sqrt(3));Y=E.T@B@E
    assert np.linalg.norm(B@E-E@Y)<1e-12
    assert np.linalg.norm(Y@Y-P[0])<1e-12
    vals,U=np.linalg.eigh(Y);assert np.max(abs(vals-[-1,1]))<1e-12
    # Actual 32-dimensional conditional single-cell Hamiltonian in one sample.
    a,b,c=1.1,.7,.3
    H=kron([np.eye(16),a*P[1]+b*P[2]])+kron([B,c*P[3]])
    F=kron([E@U,np.eye(2)])
    M=F.conj().T@H@F
    D=np.zeros((4,4),complex)
    D[:2,:2]=a*P[1]+b*P[2]-c*P[3];D[2:,2:]=a*P[1]+b*P[2]+c*P[3]
    assert np.max(abs(M-D))<1e-12 and np.max(abs(H@F-F@M))<1e-12
    return dict(volume_eigenvalues=np.linalg.eigvalsh(Y).tolist(),conditional_block_error=float(np.max(abs(M-D))),code_leakage_residual=float(np.max(abs(H@F-F@M))))
def dvec(k,theta,s=1):
    t1=1+np.cos(theta);t2=1-np.cos(theta)
    return t1+t2*np.cos(k),t2*np.sin(k),s*np.sin(theta)+0*k
def lower(k,theta,s):
    x,y,z=dvec(k,theta,s);g=np.sqrt(x*x+y*y+z*z)
    a=np.where(z>=0,-x+1j*y,g-z);b=np.where(z>=0,g+z,-x-1j*y)
    Q=np.sqrt(abs(a)**2+abs(b)**2)
    return np.stack([a/Q,b/Q],axis=-1)
def hol(k,s=1,n=2048):
    v0=lower(k,0,s);old=v0;W=np.ones(np.shape(k),complex);minov=1.
    for j in range(1,n+1):
        nxt=v0 if j==n else lower(k,2*np.pi*j/n,s)
        ov=np.sum(nxt.conj()*old,axis=-1);mag=abs(ov);minov=min(minov,float(mag.min()))
        assert mag.min()>.9
        W*=ov/mag;old=nxt
    return W/abs(W),minov

def phase_wind(z):
    steps=np.angle(np.roll(z,-1)*z.conj())
    return float(sum(steps)/(2*np.pi)),float(max(abs(steps)))
def adiabatic():
    M=180;phi=2*np.pi*np.arange(M)/M;rows=[]
    k=np.linspace(0,2*np.pi,361,endpoint=False)
    W,ov=hol(k,1);Wr,ovr=hol(k,-1)
    assert np.max(abs(Wr-W.conj()))<1e-11
    C,maxstep=phase_wind(W)
    assert abs(abs(C)-1)<1e-10
    C=int(round(C))
    for L in [1,2,3,4,6,8,12,16,24,32,64]:
        k=(2*np.pi*np.arange(L)[:,None]+phi[None,:])/L
        W0,_=hol(k);Wl=W0.prod(axis=0);Wl/=abs(Wl)
        wind,mp=phase_wind(Wl);assert abs(wind-C)<1e-10
        # remove a constant phase; test closeness to exact flux translation
        Z=Wl/Wl[0]*np.exp(-1j*C*phi)
        err=float(max(abs(Z-1))); rms=float(np.sqrt(np.mean(abs(Z-1)**2)))
        res=[]
        for q in [1,2,3,5,9,180]:
            v=Wl[::M//q]/np.sqrt(q);u=v.conj();eta=np.vdot(u,v)
            electric=np.fft.fft(v)/np.sqrt(q)
            D=np.sqrt(max(0.,1-abs(eta)**2))
            if q<=2:
                assert abs(abs(eta)-1)<1e-10
                D=0. # exact blind result, not a square-root roundoff diagnostic
            res.append(dict(q=q,coherence=float(abs(eta)),sign_trace_distance=float(D),
                            probability_target_shift=float(abs(electric[C%q])**2)))
        rows.append(dict(L=L,wind=wind,max_phase_translation_error=err,rms_phase_translation_error=rms,flux=res))
    return dict(single_band_wind=C,conjugate_error=float(max(abs(Wr-W.conj()))),minimum_link_overlap=ov,
                max_k_phase_step=maxstep,rows=rows)
def finite_evolve(L,q,T,nstep):
    phi=2*np.pi*np.arange(q)/q;k=(2*np.pi*np.arange(L)[None,:]+phi[:,None])/L
    states=[]
    dt=T/nstep
    initial=lower(k,0,1)
    for s in [1,-1]:
        v=initial.copy()
        for n in range(nstep):
            theta=2*np.pi*(n+.5)/nstep
            x,y,z=dvec(k,theta,s);g=np.sqrt(x*x+y*y+z*z)
            Hv=np.stack([z*v[...,0]+(x-1j*y)*v[...,1],(x+1j*y)*v[...,0]-z*v[...,1]],axis=-1)
            v=np.cos(dt*g)[...,None]*v-1j*(np.sin(dt*g)/g)[...,None]*Hv
        assert np.max(abs(np.sum(abs(v)**2,axis=-1)-1))<1e-10
        states.append(v)
    a,b=states
    # Fermionic occupied modes factor since each k sector has one particle.
    etas=np.prod(np.sum(b.conj()*a,axis=-1),axis=-1)
    eta=np.mean(etas)
    # Scalar amplitude in the common endpoint ground state, all momenta.
    aa=np.prod(np.sum(initial.conj()*a,axis=-1),axis=-1);bb=np.prod(np.sum(initial.conj()*b,axis=-1),axis=-1)
    fplus=np.mean(abs(aa)**2);fminus=np.mean(abs(bb)**2)
    ad,_=hol(k,1);W=np.prod(ad,axis=-1);etaa=np.mean(W*W)
    ereturn=np.mean(bb.conj()*aa)
    bound=float(np.sqrt(max(0.,(1-fplus)*(1-fminus))))
    assert abs(eta-ereturn)<=bound+1e-10
    pureD=np.sqrt(max(0.,1-abs(ereturn)**2/(fplus*fminus)))
    ptr=[np.prod(np.einsum("ikb,jkb->ijk",v,v.conj()),axis=-1)/q for v in (a,b)]
    dflux=float(np.sum(abs(np.linalg.eigvalsh(ptr[0]-ptr[1])))/2)
    dflo=max(0.,pureD-np.sqrt(max(0.,1-fplus))-np.sqrt(max(0.,1-fminus)))
    assert dflo<=dflux+1e-10
    return dict(L=L,q=q,T=T,steps=nstep,coherence=float(abs(eta)),adiabatic_coherence=float(abs(etaa)),
                return_overlap=float(abs(ereturn)),residual_matter_overlap_bound=bound,
                actual_flux_trace_distance=dflux,flux_trace_distance_lower=dflo,
                return_probabilities=[float(fplus),float(fminus)],
                orientation_environment_distinguishability=float(np.sqrt(max(0,1-abs(eta)**2))))
def analytic_bounds():
    a=.25; # complex k strip
    Dmin=1-2*(np.exp(a)-1)
    dn=np.sqrt((2+2*np.exp(a))**2+(2*np.exp(a))**2+1)
    dk=np.sqrt(2)*2*np.exp(a)
    dt=np.sqrt((1+np.exp(a))**2+np.exp(2*a)+1)
    Fmax=dn*dk*dt/(2*Dmin**1.5);M=2*np.pi*Fmax
    rows=[]
    for L in (8,16,32,64,128):
        # derivative-holonomy bound on Fourier coefficients, difference at
        # phi and zero doubles the max absolute periodic correction.
        E=4*M*(-np.log1p(-np.exp(-a*L)))
        rows.append(dict(L=L,translation_error_bound=float(E)))
    return dict(strip=a,min_complex_gap_squared=float(Dmin),curvature_bound=float(Fmax),phase_derivative_bound=float(M),rows=rows)
def main():
    a=adiabatic();b=analytic_bounds();r=[]
    # Dynamic evolutions at same time for binary/ternary/fixed-phi controls.
    for L,q in [(4,1),(4,2),(4,3),(8,3),(16,3),(8,5)]:
        for T in (8.,24.,80.,240.):
            r.append(finite_evolve(L,q,T,int(40*T)))
    for data in a["rows"]:
        if data["L"] in [8,16,32,64]:
            expected=next(j["translation_error_bound"] for j in b["rows"] if j["L"]==data["L"])
            assert data["max_phase_translation_error"]<=expected+1e-10
    # Independent half-step control on strongest ternary finite-time example.
    half=finite_evolve(16,3,240.,19200)
    coarse=next(z for z in r if z["L"]==16 and z["q"]==3 and z["T"]==240)
    assert abs(half["coherence"]-coarse["coherence"])<1e-5
    assert abs(half["actual_flux_trace_distance"]-coarse["actual_flux_trace_distance"])<1e-5
    return dict(volume=volume_test(),adiabatic=a,analytic=b,exact_dynamics=r,half_step_control=half)
if __name__=='__main__':print(json.dumps(main(),indent=2))
