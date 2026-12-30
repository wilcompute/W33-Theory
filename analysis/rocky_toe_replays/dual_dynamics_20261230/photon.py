"""Gaussian compactification and Fisher loss.
The retained coordinate frame is essential; not an unflagged compact gauge proof."""
import numpy as np, json
from scipy.special import logsumexp

def two_dim(sig,c):
    S=np.array([[sig,c],[c,sig]])
    Q=np.linalg.inv(S)
    N=240
    x=np.linspace(-np.pi,np.pi,N,endpoint=False)
    a,b=np.meshgrid(x,x,indexing='ij')
    X=np.stack([a,b],-1)
    lifts=np.array([[i,j] for i in range(-5,6) for j in range(-5,6)])*2*np.pi
    Z=X[...,None,:]+lifts
    logw=-.5*np.einsum('...i,ij,...j->...',Z,Q,Z)
    logp=logsumexp(logw,axis=-1)
    post=np.exp(logw-logp[...,None])
    weight=np.exp(logp); weight/=weight.sum()
    K=np.sinh(S)-S
    ans=[]
    for f in [np.array([1,1])/np.sqrt(2),np.array([1,-1])/np.sqrt(2)]:
        score=Z@Q@f
        mu=np.sum(post*score,axis=-1)
        var=np.sum(post*(score-mu[...,None])**2,axis=-1)
        full=float(f@Q@f)
        obs=float(np.sum(weight*mu**2))
        lost=float(np.sum(weight*var))
        bound=float(f@Q@K@Q@f)
        assert abs(full-obs-lost)<1e-10
        assert lost<=bound+1e-10
        ans.append(dict(full=full,wrapped=obs,lost=lost,estimator_risk_bound=bound))
    return dict(sig=sig,c=c,results=ans)

def spectral(L,scale):
    # 3D scalar boundary Gaussian, harmonic mode omitted, (−Δ)^−1/2.
    # Exact covariance and Hermite-corrector error symbol for a fixed frame.
    k=2*np.pi*np.fft.fftfreq(L)
    lam=4*(np.sin(k[:,None,None]/2)**2+np.sin(k[None,:,None]/2)**2+np.sin(k[None,None,:]/2)**2)
    covk=np.zeros_like(lam); mask=lam>0; covk[mask]=scale/np.sqrt(lam[mask])
    cov=np.fft.ifftn(covk).real
    err=np.sinh(cov)-cov
    errk=np.fft.fftn(err).real
    assert errk.min()>-1e-10
    q=1/covk[1,0,0]
    risk=float(errk[1,0,0])
    bound=max(0.,q-q*q*risk)
    return dict(L=L,scale=scale,variance=float(cov[0,0,0]),cube_sum=float(np.sum(abs(cov)**3)),error_row_sum=float(np.sum(abs(err))),mode_risk=risk,full_precision=q,wrapped_lower=bound,retained_fraction=bound/q)

def vector_spectral(L,scale):
    # Full transverse vector covariance in compactified fixed link frame.
    k=2*np.pi*np.fft.fftfreq(L)
    d=[np.exp(1j*k.reshape([-1 if j==i else 1 for j in range(3)]))-1 for i in range(3)]
    lam=sum(abs(z)**2 for z in d)
    mask=lam>0
    q=np.sqrt(lam[1,0,0])/scale
    err_symbol=np.zeros((3,3),complex)
    row=np.zeros(3); diag=[]
    for i in range(3):
        for j in range(3):
            P=np.zeros_like(lam,dtype=complex)
            numerator=np.broadcast_to(d[i]*np.conj(d[j]),lam.shape)
            P[mask]=(float(i==j)-numerator[mask]/lam[mask])*scale/np.sqrt(lam[mask])
            cov=np.fft.ifftn(P).real
            if i==j: diag.append(cov[0,0,0])
            K=np.sinh(cov)-cov
            row[i]+=sum(abs(K).ravel())
            err_symbol[i,j]=np.fft.fftn(K)[1,0,0]
    R=err_symbol[1:,1:]
    assert np.linalg.norm(R-R.conj().T)<1e-10
    assert np.linalg.eigvalsh(R).min()>-1e-10
    maxrisk=float(np.linalg.eigvalsh(R).max())
    return dict(L=L,scale=scale,variance=diag,row_sum=max(row),max_transverse_risk=maxrisk,full_precision=q,retained_fraction=max(0.,1-q*maxrisk))
def gauge_erasure_threshold():
    rows=[]
    for t in [5.,6.,7.,8.,10.,12.]:
        m=np.arange(1,100)
        a=np.exp(-t*m*m/2)
        q=4*a.sum()
        if q>=1: continue
        x=np.linspace(-np.pi,np.pi,10000,endpoint=False)
        w=1+2*np.cos(x[:,None]*m)@a
        wp=-2*np.sin(x[:,None]*m)@(m*a)
        r=(w-1+q)/q
        assert r.min()>=.5-1e-12
        Jr=np.mean((wp/q)**2/r)
        assert Jr<=2*(2*np.sum(m*a))**2/q**2+1e-12
        rows.append(dict(t=t,scale_min=2*np.sqrt(3)*t,q=q,residual_fisher=Jr,subcritical_d3=bool(5*q<1)))
    return rows

def flagged_clusters(L,q,reps=80):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    rng=np.random.default_rng(12+L)
    d=3; V=L**d
    site=np.array(np.unravel_index(np.arange(V),(L,)*d)).T
    u=np.tile(np.arange(V),d); axis=np.repeat(np.arange(d),V)
    target=site[u].copy(); target[np.arange(len(u)),axis]=(target[np.arange(len(u)),axis]+1)%L
    v=np.ravel_multi_index(target.T,(L,)*d)
    k=2*np.pi/L; amp=np.sqrt(2/V)
    f=amp*np.cos(k*site[u,0])*(axis==1)
    vals=[]; wraps=[]
    for z in range(reps):
        active=rng.random(len(u))<q
        uu,vv,aa=u[active],v[active],axis[active]
        M=coo_matrix((np.ones(len(uu)),(uu,vv)),shape=(V,V)).tocsr()
        n,lab=connected_components(M,directed=False)
        root=np.full(n,V); np.minimum.at(root,lab,np.arange(V))
        off=(site-site[root[lab]]+L//2)%L-L//2
        diff=off[vv]-off[uu]
        bad=(np.sum(abs(diff-np.eye(d,dtype=int)[aa]),axis=1)>0)
        wrap=np.zeros(n,bool); wrap[lab[uu[bad]]]=True
        root_f=amp*np.cos(k*site[root[lab[uu]],0])*(aa==1)
        residual=f[active]-root_f*(~wrap[lab[uu]])
        vals.append(float(residual@residual))
        wraps.append(int(wrap.sum()))
    return dict(L=L,q=q,reps=reps,residual=float(np.mean(vals)),residual_over_k2=float(np.mean(vals)/k**2),standard_error=float(np.std(vals,ddof=1)/np.sqrt(reps)),wrapping_components=sum(wraps))
if __name__=='__main__':
    result=dict(gauge_noise=gauge_erasure_threshold(),flagged=[flagged_clusters(L,q) for L in [8,16,32] for q in [.08,.15]],exact_2d=[two_dim(s,c) for s,c in [(0.3,.1),(1.,.5),(2.,1.3),(4.,3.)]],scalar=[spectral(L,s) for L in [8,16,32,64,128] for s in [.5,1.,2.]],vector=[vector_spectral(L,s) for L in [8,16,32,64] for s in [1.,2.]])
    print(json.dumps(result,indent=2))
