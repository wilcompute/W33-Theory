"""Finite-depth exchange walk with an exact, signed graph Green response."""
import numpy as np,json
from scipy.linalg import expm
def graph(n=11):
    # Irregular graph. One state at each end of each link.
    edges=[(i,(i+1)%n) for i in range(n)]+[(0,5),(2,7),(3,9)]
    N=2*len(edges)
    B=np.zeros((N,n))
    for i,(u,v) in enumerate(edges):
        B[2*i,u]=B[2*i+1,v]=1.
    B/=np.linalg.norm(B,axis=0)
    swap=np.eye(N)[np.arange(N)^1]
    D=B.T@swap@B
    L=np.eye(n)-D
    # vacuum excluded. Normalized vertex vector plus one on-site auxiliary per site.
    alpha=1.13
    cot=1/np.tan(alpha/2)
    def step(a):
        z=np.exp(-1j*a)
        V=B@B.T
        U=swap@(V+z*(np.eye(N)-V))
        from scipy.linalg import block_diag
        return block_diag(U,z*np.eye(n))
    K=step(alpha)
    assert np.linalg.norm(K.conj().T@K-np.eye(N+n))<1e-12
    W=np.vstack([B,np.eye(n)])/np.sqrt(2*cot)
    G=np.linalg.pinv(L,hermitian=True)
    val,Q=np.linalg.eigh(L)
    source=Q[:,1:]
    R=np.linalg.pinv(np.eye(N+n)-K)
    response=(1j*W.T@(2*R-np.eye(N+n))@W).real
    error=np.max(abs(source.T@(G-response)@source))
    assert error<1.e-11
    # Check with direct vacuum eigenphase shifts and conjugate histories
    f=source[:,0]+.22*source[:,3]
    A=np.zeros((N+n+1,N+n+1))
    A[0,1:]=W@f; A[1:,0]=W@f
    def kick(h,a):
        from scipy.linalg import block_diag
        return expm(-1j*h*A)@block_diag(1,step(a))
    def curvature(h,a):
        e,V=np.linalg.eig(kick(h,a))
        index=np.argmax(abs(V[0])**2)
        return 2*np.angle(e[index])/h**2
    direct=(4*curvature(.001,alpha)-curvature(.002,alpha))/3
    inverse=curvature(.001,-alpha)
    u,v=kick(.12,alpha),kick(.12,-alpha)
    x=y=np.eye(len(u))[0]
    mismatch=[]
    for _ in range(200):
        x=u@x;y=v@y
        mismatch.append(abs(x[0]-y[0].conjugate()))
    assert abs(direct-f@G@f)<1.e-5 and inverse<0 and max(mismatch)<1.e-10
    return dict(nodes=n,edges=len(edges),matrix_error=error,target=f@G@f,kick=direct,
        reversed_finite=inverse,conjugacy_error=max(mismatch))
def dispersion():
    data=[]
    for k in [.2,.1,.05,.025,.0125]:
        d=np.cos(k)
        S=np.array([[d,np.sin(k)],[np.sin(k),-d]])
        def gap(alpha):
            return min(abs(np.angle(np.linalg.eigvals(S@np.diag([1,np.exp(-1j*alpha)])))))
        data.append(dict(k=k,gap=gap(np.pi/2),linear_gap=gap(np.pi),response=1/(1-d)))
    return data
if __name__=='__main__':print(json.dumps(dict(graph=graph(),dispersion=dispersion()),indent=2))
