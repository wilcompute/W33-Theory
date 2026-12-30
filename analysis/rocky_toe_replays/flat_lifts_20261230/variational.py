"""Check the whole spatial variational map, including a non-constant matter contribution."""
from full import solve,np,json
def run(t):
    rng=np.random.default_rng(52)
    b=rng.normal(size=720);b*=.001/np.linalg.norm(b)
    Z,w,info=solve(t,b)
    i,j=w.E.T
    G=Z@Z.T
    l=np.arccos(G[i,j])
    Phi=rng.normal(size=len(Z))
    q=(Phi[i]-Phi[j])**2*1e-5
    # dS/dl for a spherical Regge action plus sum q/l
    grad=w.gap(l)-q/l**2
    J=np.zeros((w.m,len(Z),8))
    for a,c in [(i,j),(j,i)]:
        J[np.arange(w.m),a]=(G[i,j,None]*Z[a]-Z[c])/np.sin(l[:,None])
    J=J.reshape(w.m,-1)
    s=np.linalg.svd(J,compute_uv=False)
    rec=np.linalg.lstsq(J.T,J.T@grad,rcond=None)[0]
    mask=np.zeros_like(G,dtype=bool);mask[i,j]=mask[j,i]=True
    sep=float(min(G[i,j])-np.max(G[~(mask|np.eye(len(G),dtype=bool))]))
    err=np.linalg.norm(grad-rec)/np.linalg.norm(grad)
    assert s[-1]>1e-7 and err<1e-8 and sep>.25
    return dict(t=t,smallest=s[-1],relative_error=err,unmatched_source_norm=np.linalg.norm(grad),separation=sep)
if __name__=='__main__':print(json.dumps([run(.1),run(.05)],indent=2))
