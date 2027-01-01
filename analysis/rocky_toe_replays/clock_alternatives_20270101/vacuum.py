"""Trial curvature fit without feeding in any masses. Run with phase 0 or 1."""
import trial as m
from trial import adj,bd,np,sp,g,Z,lamb,samples,sys,json,p
from scipy.optimize import minimize,minimize_scalar
dg=[lamb(g.diff(z)) for z in Z]
def met(D,a):
    z,J,s,G,w,_=D
    t=abs(z)**2
    h=s**2+a*(t*t).sum(1)
    u=2*z*(s[:,None]+a*t)
    A=np.eye(5)*(2*s[:,None]+4*a*t)[:,:,None]+2*z[:,:,None]*z[:,None,:].conj()
    K=(A-u[:,:,None]*u[:,None,:].conj()/h[:,None,None])/(2*h[:,None,None])
    return adj(J)@K@J
def ma(D,a):
    w=D[4]
    y=np.linalg.det(met(D,a)).real/w
    assert y.min()>0
    return np.sqrt(np.average((y/np.average(y,weights=w)-1)**2,weights=w))
def sample(D,a):
    return (*D[:3],met(D,a),*D[4:])
def prepare(D):
    z,J,s,G,w,_=D
    L=np.linalg.cholesky(np.linalg.inv(G))
    U=J@L
    k=np.einsum('ni,nij->nj',z.conj(),U)/s[:,None]
    tr=np.trace(adj(U)@U,axis1=1,axis2=2).real/s-(abs(k)**2).sum(1)
    f=m.ff(z)[:,0]
    b=m.gg(z)[:,:,0]
    def der(funcs):
        return np.stack([v(z).reshape(len(z),6) for v in funcs],axis=2)@U
    df=der(m.grad)+(f*bd)[:,:,None]*k[:,None,:]
    db=der(dg)-(b*bd)[:,:,None]*k[:,None,:]
    def norm(x):
        r=s[:,None]**(bd/2)*np.exp(np.r_[x,0])
        F=f*r
        B=b/r
        nf=np.linalg.norm(F,axis=1)[:,None,None]
        nb=np.linalg.norm(B,axis=1)[:,None,None]
        Y=F.conj()[:,:,None]/nf
        T=B[:,:,None]/nb
        P=np.eye(6)-Y@adj(Y)-T@adj(T)
        V=(df*r[:,:,None]).conj()/nf
        W=db/r[:,:,None]/nb
        E=P@(np.diag(bd)*tr[:,None,None]-V@adj(V)+W@adj(W))@P
        return float(np.sqrt(np.average((abs(E)**2).sum((1,2)),weights=w)))
    return norm
def fit(S):
    A,B=S
    scale=np.sqrt(A.diagonal().real)
    K=A/scale[:,None]/scale[None,:]
    U=-np.linalg.pinv(K[3:,3:],rcond=1e-10,hermitian=True)@K[3:,:3]
    T=np.vstack((np.eye(3),U*scale[None,:3]/scale[3:,None]))
    return adj(T)@B@T
def evaluate(D,a,weights,sign):
    m.weights=np.exp(np.r_[weights,0])
    def half(t):
        A=fit([m.gram(sample(d,a),t)[0] for d in D])
        if sign==0:A=A.real
        if sign<0:A=A.conj()
        w,v=np.linalg.eigh(A)
        assert w.min()>0
        return (v/np.sqrt(w))@v.conj().T
    left=half(0)
    L=[]
    ratios=[]
    for key,t in [('up',3),('down',1)]:
        Y=np.array(m.data['tables'][key],complex)
        if sign<0:Y=Y.conj()
        U,w,_=np.linalg.svd(left.T@Y@half(t))
        ratios.append((w[::-1]/w[0]).tolist())
        L.append(U[:,::-1])
    V=adj(L[0])@L[1]
    return dict(ratios=ratios,V=abs(V).tolist(),J=float((V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()).imag))
def paired(n,k):
    return tuple(np.concatenate([v,v.conj()]) for v in samples(n,k))
if __name__=='__main__':
    phase=int(sys.argv[1])
    A,B=samples(9,533),samples(10,755)
    a=float(minimize_scalar(lambda a:ma(A,a),bounds=(-.45,3),method='bounded').x)
    train=prepare(sample(tuple(v[::4] for v in A),a))
    held=prepare(sample(B,a))
    zero=np.zeros(5)
    res=minimize(train,zero,method='L-BFGS-B',bounds=[(-3,3)]*5,options={'maxiter':50})
    x=res.x
    info=dict(alpha=a,weights=x.tolist(),success=bool(res.success),MA=[ma(B,0),ma(B,a)],HYM=[prepare(B)(zero),held(zero),held(x)])
    print(info,flush=True)
    for n in [8,10,12]:
        D=[paired(n,k) for k in (157,224)]
        info[str(n)]=evaluate(D,a,x,phase)
        if n==12:
            info['base']=evaluate(D,0,zero,phase)
            if phase:info['reverse']=evaluate(D,a,x,-1)
        print(n,info[str(n)],flush=True)
    (p/('vacuum%d.json'%phase)).write_text(json.dumps(info,indent=1)+'\n')
