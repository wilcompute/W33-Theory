"""Derivative of all 92 log frequencies along horizontal fixed-edge motions."""
import numpy as np,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'quantum_fibre_20261231'))
from memory import solve,combinations
from scipy.linalg import null_space
def blocks(X,w):
    i,j=w.E.T
    V=np.zeros((868,120,8))
    V[np.arange(120),np.arange(120)]=X
    V[np.arange(120,840),i]=X[j];V[np.arange(120,840),j]=X[i]
    for r,(a,b) in enumerate(combinations(range(8),2),840):
        V[r,:,a]=X[:,b];V[r,:,b]=-X[:,a]
    return V.reshape(868,960)

def spectrum(X,w):
    R=blocks(X,w)
    W=null_space(R)
    assert W.shape==(960,92)
    P=np.linalg.pinv(R)
    i,j=w.E.T
    G=X@X.T
    mask=np.eye(120,dtype=bool)
    mask[i,j]=mask[j,i]=True
    u,v=np.where(np.triu((mask@mask)&~mask,1))
    tri=sorted(set(q for tetra in w.T for q in combinations(tetra,3)))
    a,b,c=np.array([q[k:]+q[:k] for q in tri for k in range(3)]).T
    def B(Z,H):return (H.T.reshape(-1,120,8)@Z.T).transpose(1,2,0)
    def probes(M):
        return M[u,v]+M[v,u],-M[a,c]+M[c,a]+2*G[b,c,None]*M[a,b]-2*G[a,b,None]*M[c,b]
    A,L=probes(B(X,W))
    D=L.T@L/3600
    S=np.linalg.cholesky(D)
    e,Y=np.linalg.eigh(S.T@(A.T@A)@S)
    om=np.sqrt(e)
    Q=S@Y/om
    F=np.linalg.solve(S.T,Y)
    def gradient(H,M):
        h=(W@H).T.reshape(92,120,8)
        grad=M.transpose(0,2,1)@h
        dual=((M@X).reshape(92,-1)@P)
        grad-=dual[:,:120,None]*h
        lam=np.zeros_like(M)
        lam[:,i,j]=lam[:,j,i]=dual[:,120:840]
        grad-=lam@h
        for r,(d,f) in enumerate(combinations(range(8),2),840):
            grad[:,:,d]+=dual[:,r,None]*h[:,:,f]
            grad[:,:,f]-=dual[:,r,None]*h[:,:,d]
        return grad.reshape(92,-1)@W
    E=np.zeros((92,120,120))
    E[:,u,v]=E[:,v,u]=(A@Q).T
    J=gradient(Q,E)
    E.fill(0)
    Z=L@F/3600
    for r,s,values in [(a,c,-Z),(c,a,Z),(a,b,2*G[b,c,None]*Z),(c,b,-2*G[a,b,None]*Z)]:
        np.add.at(E.transpose(1,2,0),(r,s),values)
    J+=gradient(F,E)
    return om,J,W,P
def test(t):
    X,w,_=solve(t,np.zeros(720))
    om,J,W,P=spectrum(X,w)
    s=np.linalg.svd(J,compute_uv=False)
    x=np.linalg.solve(J,np.ones(92))
    return dict(t=t,least=s[-1],largest=s[0],min_spacing=min(np.diff(om)),speed=np.linalg.norm(x),
                residual=max(abs(J@x-1)),min_frequency=om[0])
if __name__=='__main__':print(json.dumps([test(t) for t in (.1,.2,.35)],indent=2))
