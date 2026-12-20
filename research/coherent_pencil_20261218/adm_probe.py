"""Off-shell ADM bracket with fields depending on x only, keeping all six metric components."""
import numpy as np,json
def probe(n,kind,seed=42,high=False,speed2=1,lam=.5):
    rng=np.random.default_rng(seed)
    x=np.arange(n)*2*np.pi/n
    def sample(*shape):
        k=high if type(high)==int else (n//4-1 if high else 1)
        F=np.stack([np.ones(n),np.cos(k*x),np.sin(k*x),np.cos((k+1)*x),np.sin((k+1)*x)],1)
        return np.tensordot(F,rng.normal(size=(5,*shape)),axes=1)/3
    def sym():
        y=sample(3,3);return (y+y.transpose(0,2,1))/2
    g=np.eye(3)+.15*sym();p=sym()
    f,r,N,M=[sample() for i in range(4)]
    u,v=sample(3),sample(3)
    def d(a):
        if kind=='fd':return (np.roll(a,-1,0)-np.roll(a,1,0))*n/(4*np.pi)
        k=np.fft.fftfreq(n)*n;k[n//2]=0
        def real(z):return np.fft.ifft((1j*k).reshape((-1,)+(1,)*(a.ndim-1))*np.fft.fft(z,axis=0),axis=0).real
        return real(a.real)+1j*real(a.imag) if np.iscomplexobj(a) else real(a)
    def lie(w,g,f):
        l=np.einsum('ni,nij->nj',d(w),g)
        t=np.zeros_like(g);t[:,0,:]=l
        return w[:,0,None,None]*d(g)+t+t.transpose(0,2,1),w[:,0]*d(f)
    def R(g,b):
        dg=np.zeros((n,3,3,3),dtype=g.dtype);dg[:,0]=d(g)
        G=.5*np.einsum('nkl,nijl->nkij',b,dg+dg.swapaxes(1,2)-dg.transpose(0,2,3,1))
        Ric=d(G[:,0]);Ric[:,0,:]-=d(np.einsum('nkik->ni',G))
        Ric+=np.einsum('nkkl,nlij->nij',G,G)-np.einsum('nkjl,nlik->nij',G,G)
        return np.einsum('nij,nij->n',b,Ric)
    b=np.linalg.inv(g);a=np.sqrt(np.linalg.det(g))
    # Kinetic energy is ultralocal and cancels in HH. Keep it in DH.
    def ham(g,f):
        B=np.linalg.inv(g);A=np.sqrt(np.linalg.det(g));t=p@g
        return (np.trace(t@t,axis1=1,axis2=2)-lam*np.trace(t,axis1=1,axis2=2)**2+.5*r*r)/A+A*(.5*speed2*B[:,0,0]*d(f)**2-R(g,B))
    def mom(w,g,f):
        l,z=lie(w,g,f);return np.mean((p*l).sum((1,2))+r*z)
    def flow(w):
        return w[:,None,None]*(2*g@p@g-2*lam*np.trace(p@g,axis1=1,axis2=2)[:,None,None]*g)/a[:,None,None],w*r/a
    def deriv(fun,vec):
        t=1.e-18
        return fun(g+1j*t*vec[0],f+1j*t*vec[1]).imag/t
    def H(w):return lambda G,F:np.mean(w*ham(G,F))
    def D(w):return lambda G,F:mom(w,G,F)
    def bracket(A,B,va,vb):return deriv(A,vb)-deriv(B,va)
    w=(N*d(M)-M*d(N))[:,None]*b[:,:,0]
    lhs=[bracket(H(N),H(M),flow(N),flow(M)),bracket(D(u),H(N),lie(u,g,f),flow(N)),
         bracket(D(u),D(v),lie(u,g,f),lie(v,g,f))]
    rhs=[mom(w,g,f),H(u[:,0]*d(N))(g,f),mom(u[:,0,None]*d(v)-v[:,0,None]*d(u),g,f)]
    if speed2!=1:
        defect=(speed2-1)*np.mean(r*w[:,0]*d(f))
        assert abs(lhs[0]-rhs[0]-defect)<1e-10
        return defect
    return np.abs(np.subtract(lhs,rhs))
if __name__=='__main__':
    out={}
    for high in (False,True):
        for kind in ['fd','spectral']:
            rows={n:np.max([probe(n,kind,s,high) for s in range(41,46)],axis=0).tolist() for n in [16,32,64,128,256]}
            out[kind+('_high' if high else '')]=rows
    out['padded']={n:np.max([probe(n,'spectral',s,15) for s in range(41,46)],axis=0).tolist() for n in [64,128,256,512]}
    out['speed2_1.1']=[probe(128,'spectral',s,False,1.1) for s in range(41,46)]
    assert max(out['spectral'][128])<1e-10 and max(out['spectral_high'][64])>1
    out['trace_deformation']={str(lam):[probe(128,'spectral',s,lam=lam)[0] for s in range(41,46)] for lam in (.49,.5,.51)}
    for n in (7,11,17):
        D=(np.roll(np.eye(n),-1,0)-np.roll(np.eye(n),1,0))/2
        a=np.diag(np.eye(n)[0])@D
        b=np.diag(np.eye(n)[1])@D
        assert abs((a@b-b@a)[0,2])==.25 and D[0,2]==0
    print(json.dumps(out,indent=2))
