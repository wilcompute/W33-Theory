"""Search for a regular zero of the three-component quadratic response."""
from contest import np,json
from dual import model
from scipy.linalg import eigh,null_space,solve

def trial(seed=822):
    X,w,l,H,P=model(120,1)
    A=H@P
    K=H-A@np.linalg.pinv(P.T@A,hermitian=True,rcond=1e-10)@A.T
    v,Q=eigh(K)
    Z=Q[:,v< -1e-7]
    B=null_space(np.c_[np.ones(120),X].T)
    i,j=w.E.T
    # Orthonormalize the stress basis using the Frobenius metric
    F=np.zeros((250,120,120))
    F[:,i,j]=F[:,j,i]=-Z.T/(2*np.sin(l))
    ix=np.arange(120)
    F[:,ix,ix]=-np.einsum('aij,ij->ai',F,X@X.T)
    U=(B.T@F@B).reshape(250,-1)
    T=np.linalg.qr(U.T,mode='reduced')[0].T.reshape(250,115,115)
    T=(T+T.transpose(0,2,1))/2
    Y=np.random.default_rng(seed).normal(size=(115,3))
    Y/=np.linalg.norm(Y)
    hist=[]
    for step in range(45):
        J=(2*(T@Y)).reshape(250,-1)
        f=.5*J@Y.ravel()
        r=np.linalg.norm(f)
        hist.append(float(r))
        if r<1e-12:break
        d=(J.T@solve(J@J.T,f,assume_a='pos')).reshape(Y.shape)
        Y-=d
        Y/=np.linalg.norm(Y)
    sv=np.linalg.svd(J,compute_uv=False)
    assert r<1e-10 and sv[-1]>1e-5
    return dict(seed=seed,residuals=hist,smallest=sv[-1],largest=sv[0],
                ball_radius=sv[-1]**2/8-r,rank=int(np.linalg.matrix_rank(Y)))
if __name__=='__main__': print(json.dumps(trial(),indent=2))
