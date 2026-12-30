"""Coherent lift of actual polar comparison records; reversible scalar wave and phase ambiguity."""
import json,itertools
import numpy as np
from scipy.spatial import ConvexHull
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,eye
from numpy.linalg import norm,eigvalsh
rng=np.random.default_rng(13155)
def sphere(N,seed):
    X=np.random.default_rng(seed).normal(size=(N,4))
    X/=norm(X,axis=1)[:,None]
    for _ in range(60):
        d=X[:,None]-X[None];r=(d*d).sum(2)+np.eye(N)
        X+=.3/N*(d/r[...,None]**2).sum(1)*N**(-2/3)
        X/=norm(X,axis=1)[:,None]
    return X
def polar(X):
    n=len(X);H=ConvexHull(X);assert H.equations[:,-1].max()<0
    T=H.simplices;Y=np.linalg.solve(X[T],np.ones((len(T),4,1)))[...,0]
    stars={}
    for k,t in enumerate(T):
        for i,j in itertools.combinations(sorted(t),2):stars.setdefault((i,j),[]).append(k)
    M=np.zeros((n,n))
    for (i,j),ids in stars.items():
        U=Y[ids];b=np.linalg.svd(U-U.mean(0),full_matrices=False)[2][:2].T
        area=ConvexHull(U@b).volume
        M[i,j]=M[j,i]=area/np.sqrt(1-(X[i]@X[j])**2)
    R=(1-X@X.T)/2;s=M.sum(1);V=2*(M*R).sum(1)/3
    L=np.diag(s)-M;P=M/s[:,None];h=(P*R).sum(1)
    assert norm(L@X-3*V[:,None]*X)/norm(L@X)<1e-12
    eta=.45*min(h)
    P0=np.eye(n)-eta*(np.eye(n)-P)/h[:,None]
    pi=V/V.sum();assert np.max(abs(P0.sum(1)-1))<1e-12
    D=np.sqrt(pi[:,None]/pi[None,:])*P0
    assert norm(D-D.T)<1e-12
    return M,V,L,P,h,eta,P0,pi,D,stars
def arc_walk(P0,phase):
    n=len(P0);arcs=np.argwhere(P0>1e-15);idx={tuple(a):i for i,a in enumerate(arcs)};m=len(arcs);r=np.arange(m)
    V=coo_matrix((np.sqrt(P0[tuple(arcs.T)]),(r,arcs[:,0])),shape=(m,n)).tocsc()
    rev=np.array([idx[(j,i)] for i,j in arcs])
    S=coo_matrix((np.exp(1j*phase[tuple(arcs.T)]),(rev,r)),shape=(m,m)).tocsc()
    U=S@(2*V@V.T-eye(m,format='csc'))
    D=(V.T@S@V).toarray()
    assert norm(D-D.conj().T)<1e-12
    assert abs((U.getH()@U-eye(m)).data).max(initial=0)<1e-12
    return V,S,U,D,arcs
def wave_check(X,geo):
    n=len(X);M,V0,L,P,h,eta,P0,pi,D,stars=geo;phase=np.zeros_like(P0)
    v,S,U,T,arcs=arc_walk(P0,phase)
    assert norm(T-D)<1e-12
    a=v.toarray();p0=np.eye(n);p1=T
    direct=a.copy();err=0;ret=0
    for t in range(25):
        target=p0
        if t==0:pnext=p1
        else:pnext=2*T@p1-p0
        if t>0:target=p1
        err=max(err,float(np.max(abs(v.T@direct-target))))
        if t>=1:p0,p1=p1,pnext
        direct=U@direct
    assert err<1e-11
    # Exact Abel-regulated retarded inverse. Independent full resolvent for small test.
    e,Q=eigh(T);pi0=Q[:,-1];f=rng.normal(size=n).astype(complex);f-=pi0*(pi0@f)
    B=(np.eye(n)-T)/eta
    exact=np.linalg.solve(B+np.outer(pi0,pi0),f)
    zel=[]
    for z in [.5,.9,.99,.999]:
        # evaluate return resolvent from direct unitary series at z=.5; otherwise exact via two-dimensional decomposition.
        G=np.linalg.solve(np.eye(n)-2*z*T+z*z*np.eye(n),f)
        R=np.linalg.solve(np.eye(n)-2*z*T+z*z*np.eye(n),(np.eye(n)-z*T)@f)
        ident=(2*R-f)/(1-z*z)
        ret=max(ret,norm(G-ident)/norm(G))
        if z==.5:
            q=v@f;u=q.copy();s=q.copy().astype(complex)
            for j in range(1,55):
                u=U@u;s+=z**j*u
            assert norm(v.T@s-R)<1e-11
        zel.append(dict(z=z,poisson_relative_error=float(norm(2*eta*G-exact)/norm(exact))))
    # Full matrix spectrum vs Joukowsky with dark sector.
    dark={}
    if n<=24:
        spec=np.linalg.eigvals(U.toarray())
        pos=sum(abs(spec-1)<1e-7);neg=sum(abs(spec+1)<1e-7)
        m=len(stars);assert pos==m-n+2 and neg==m
        dark=dict(full_dim=len(arcs),positive_flat=int(pos),negative_flat=int(neg),known_injected_constant=1,invisible_positive=m-n+1,invisible_negative=m)
        actual=np.sort(np.angle(spec)[(np.angle(spec)>1e-7)&(np.angle(spec)<np.pi-1e-7)])
        pred=np.sort(np.arccos(np.clip(e[:-1],-1,1)));assert len(actual)==len(pred) and norm(actual-pred)<1e-10
        dark['spectral_residual']=float(norm(actual-pred))
    # Phase data not in P. Twist a single nonbridge edge; same local probabilities.
    i,j=next(iter(stars));phase[i,j]=.8;phase[j,i]=-.8
    vm,Sm,Um,Tm,arcs=arc_walk(P0,phase)
    em=eigvalsh(Tm);mag=float(np.arccos(np.clip(em[-1],-1,1)))
    assert mag>1e-4 and np.max(abs(abs(Tm)-T.real))<1e-12
    # trace changes first occur at triangle order; compare trace powers 1,2 and 3.
    tdiff=[float((np.trace(np.linalg.matrix_power(T,k))-np.trace(np.linalg.matrix_power(Tm,k))).real) for k in [1,2,3]]
    assert abs(tdiff[0])+abs(tdiff[1])<1e-10 and tdiff[2]>0
    # Opposite flux orientation: all real position instruments are conjugation blind.
    vneg,Sneg,Uneg,Tneg,_=arc_walk(P0,-phase)
    assert abs((Um.conjugate()-Uneg).data).max(initial=0)<1e-14
    cmax=0.
    for _ in range(24):
        psi=vm[:,[rng.integers(n)]].toarray().ravel().astype(complex)
        neg=psi.copy()
        prob1=prob2=1.
        for k in range(4):
            psi=Um@psi;neg=Uneg@neg
            pos=int(rng.integers(n));mask=(arcs[:,0]==pos)
            psi=psi*mask;neg=neg*mask
        cmax=max(cmax,abs(norm(psi)**2-norm(neg)**2))
    assert cmax<1e-12
    return dict(n=n,arcs=len(arcs),eta=eta,return_error=err,retarded_error=ret,abel=zel,dark=dark,twist_phase_gap=mag,trace_moment_differences=tdiff,opposite_flux_history_residual=cmax)
def refinement():
    out=[];small=[]
    for n in [24,60,100,200,400,800]:
        X=sphere(n,1);geo=polar(X);M,V,L,P,h,eta,P0,pi,D,stars=geo
        # B = 2/3 sum weighted metric; if tau=sqrt(4 eta/3), phase/tau tends to sphere wave frequencies.
        b=(np.eye(n)-D)/eta;be=eigvalsh(b);th=np.arccos(np.clip(1-eta*be,-1,1));tau=np.sqrt(4*eta/3)
        assert np.max(abs(be[1:5]-2))<1e-8
        row=dict(n=n,edges=len(stars),eta=eta,mesh_scaled_tick=tau,min_h=min(h),b1=be[1:5].tolist(),b2_mean=float(np.mean(be[5:14])),b2_range=[be[5],be[13]],frequency1=float(th[1]/tau),frequency1_continuum=np.sqrt(3),frequency2_mean=float(np.mean(th[5:14]/tau)),frequency2_continuum=np.sqrt(8))
        out.append(row)
        if n<=60:small.append(wave_check(X,geo))
    return dict(refinement=out,coherent_replays=small)
if __name__=='__main__':print(json.dumps(refinement(),indent=2))
