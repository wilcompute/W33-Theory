"""Curvature from one center and otherwise unlabeled pair projection probabilities."""
import numpy as np,json
def gram(x,b):
    u,v,w=x.T
    z=np.stack([np.ones_like(u),u+.5j*(u*u+v*v+w*w),v+.5j*v*v,w+.5j*w*w,
        b[0]*u*v+1j*b[1]*u*w,b[2]*v*w],axis=1)
    z/=np.linalg.norm(z,axis=1)[:,None]
    return abs(z@z.conj().T)**2

def infer(F):
    # Translate P/sqrt(2) by its first point. No coordinates or complex phases used.
    G=(F[1:,1:]-F[1:,0,None]-F[None,0,1:]+F[0,0])/2
    val,Q=np.linalg.eigh(G)
    t=Q[:,-3:]*np.sqrt(val[-3:])
    u,v,w=t.T
    X=np.column_stack([t,u*u/2,v*v/2,w*w/2,u*v,u*w,v*w])
    L=np.linalg.pinv(X,rcond=1.e-12)
    H=L@G@L.T
    H=(H+H.T)/2
    g=H[:3,:3];inv=np.linalg.inv(g)
    B=H[3:,3:]-H[3:,:3]@inv@H[:3,3:]
    index=np.array([[0,3,4],[3,1,5],[4,5,2]])
    Z=B[index[:,:,None,None],index[None,None,:,:]]
    R=Z.transpose(0,2,1,3)-Z.transpose(0,2,3,1)
    Ric=np.einsum('ik,ijkl->jl',inv,R)
    eig=np.linalg.eigvalsh(np.linalg.cholesky(inv).T@Ric@np.linalg.cholesky(inv))
    return eig,float(val[-4]/val[-3])
def trial(seed,n,h,b,shots=0):
    rng=np.random.default_rng(seed)
    X=rng.normal(size=(n,3));X/=np.linalg.norm(X,axis=1)[:,None]
    X*=rng.uniform(.35,1,(n,1))
    x=h*np.vstack([np.zeros(3),X,-X])
    F=gram(x,b)
    if shots:
        r=np.triu(rng.binomial(shots,np.round(np.clip(1-F,0,1),10))/shots,1)
        F=1-r-r.T
    eig,gap=infer(F)
    K=2-np.array(b)**2
    expected=np.sort(K.sum()-K)
    return dict(scale=h,target=float(expected.sum()),scalar=float(eig.sum()),ricci=eig.tolist(),
        spectrum_error=float(max(abs(eig-expected))),ratio=gap)
if __name__=='__main__':
    rows=[trial(17,50,h,b) for b in ([1]*3,[np.sqrt(2)]*3,[2]*3,[.7,1.4,2.1]) for h in (.1,.05,.025,.0125)]
    print(json.dumps(rows,indent=2))

