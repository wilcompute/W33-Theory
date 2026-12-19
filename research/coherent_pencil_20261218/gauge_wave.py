"""First-class staggered tensor waves with a local quartic curvature potential."""
import numpy as np,json,itertools
from scipy.linalg import null_space
E=np.eye(3);dirs=range(3)
B=np.array([np.diag(v) for v in E]+[(np.outer(x,y)+np.outer(y,x))/np.sqrt(2) for x,y in itertools.combinations(E,2)])
def vec(T):return np.einsum('aij,...ij->...a',B,T)
def operators(q):
    a,b,c=q; C=np.array([[0,-c,b],[c,0,-a],[-b,a,0]])
    R=vec(C@B@C.T).T
    D=np.array([vec(np.outer(v,q)+np.outer(q,v)) for v in E]).T
    A=vec(q@q*E-np.outer(q,q))
    M=np.eye(6)-np.outer(vec(E),vec(E))/2
    return R,D,A,M
def test(q):
    R,D,A,M=operators(q)
    assert np.linalg.matrix_rank(D)==3
    assert np.allclose(A@D,0) and np.allclose(R@D,0) and np.allclose(A@M,-q@D.T/2)
    T=null_space(np.vstack([D.T,A]))
    assert T.shape==(6,2)
    assert np.allclose(-R@T,q@q*T) and np.allclose(M@T,T)
    return q@q
# Real periodic grid. Each pair component lives at half offsets along
# the indices occurring an odd number of times. Repeated indices lie at vertices.
def lattice(n):
    rng=np.random.default_rng(n)
    k=np.stack(np.meshgrid(*([2*np.pi*np.fft.fftfreq(n)]*3),indexing='ij'),axis=-1)
    q=2*np.sin(k/2)
    ops=[operators(p) for p in q.reshape(-1,3)]
    R,D,A=[np.stack(x) for x in list(zip(*ops))[:3]]
    phases=np.exp(.5j*k.reshape(-1,3))
    U=np.column_stack([np.ones((len(R),3)),*[phases[:,i]*phases[:,j] for i,j in itertools.combinations(dirs,2)]])
    R=U[:,:,None]*R*U[:,None,:].conj()
    D=1j*U[:,:,None]*D*phases[:,None,:].conj()
    A=A*U.conj()
    def real(y):
        z=np.fft.ifftn(y.reshape((n,n,n,-1)),axes=(0,1,2))
        assert np.max(abs(z.imag))<1e-10
        return z.real
    def ft(x):return np.fft.fftn(x,axes=(0,1,2)).reshape(n**3,-1)
    def act(F,x):return real(np.einsum('nij,nj->ni',F,ft(x)))
    def adj(F):return F.conj().transpose(0,2,1)
    h=rng.normal(size=(n,n,n,6));u=rng.normal(size=(n,n,n,3))
    v=rng.normal(size=(n,n,n,1))
    def kick(h):
        y=act(R,h)
        return y-.001*act(R,y**3)
    p=rng.normal(size=h.shape)
    inv=np.max(abs(kick(h+act(D,u))-kick(h)))
    # Compare nonlinear flow under gauge transformations at both ends.
    M=ops[0][3];A=A[:,None,:]
    def step(h,p):
        p=p+.025*kick(h)
        h=h+.05*p@M
        return h,p+.025*kick(h)
    h1,p1=step(h,p)
    h2,p2=step(h+act(D,u),p+act(adj(A),v))
    z=act(adj(A),v)@M
    assert np.allclose(h2,h1+act(D,u)+.05*z) and np.allclose(p2,p1+act(adj(A),v))
    residual=np.max(abs(act(adj(D),p1-p)))
    assert residual<1e-10 and inv<1e-10
    return dict(size=n,gauge_error=inv,momentum_error=residual,nonlinear_change=np.linalg.norm(kick(h)-act(R,h)))
if __name__=='__main__':
    modes=[test(2*np.sin(np.pi*np.array(x)/8)) for x in itertools.product(range(8),repeat=3) if any(x)]
    print(json.dumps(dict(nonzero=len(modes),minimum=min(modes),tests=[lattice(n) for n in (5,6,9,12)]),indent=2))
