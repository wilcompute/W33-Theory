"""Finite boosted-ball curvature tomography and coherent-source control."""
import itertools,json
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
eta=np.diag([-1.,1,1,1])
# Indices R_abcd; R_bd=g^ac R_abcd
def ricci_part(R):
    sc=np.sum(eta*R)
    return .5*(np.einsum('ac,bd->abcd',eta,R)-np.einsum('ad,bc->abcd',eta,R)-np.einsum('bc,ad->abcd',eta,R)+np.einsum('bd,ac->abcd',eta,R))-sc/6*(np.einsum('ac,bd->abcd',eta,eta)-np.einsum('ad,bc->abcd',eta,eta))
def ric(R):
    return np.einsum('ac,abcd->bd',eta,R)
rng=np.random.default_rng(13152)
def rand_weyl():
    forms=[]
    for i,j in itertools.combinations(range(4),2):
        a=np.zeros((4,4));a[i,j]=1;a[j,i]=-1;forms.append(a)
    h=rng.normal(size=(6,6));h=(h+h.T)/2
    r=np.einsum('ij,iab,jcd->abcd',h,forms,forms)
    r-= (r+r.transpose(0,2,3,1)+r.transpose(0,3,1,2))/3
    assert norm(r+r.transpose(0,2,3,1)+r.transpose(0,3,1,2))<1e-12
    w=r-ricci_part(ric(r));assert norm(ric(w))<1e-12
    return w
# Gaussian quadrature over tangent unit sphere and radii.
z,w=leggauss(12);phi=np.arange(24)*2*np.pi/24
dirs=np.array([[np.sqrt(1-x*x)*np.cos(a),np.sqrt(1-x*x)*np.sin(a),x] for x in z for a in phi]);weights=np.repeat(w,24)*2*np.pi/24
rad,rw=leggauss(12);rad=(rad+1)/2;rw=rw/2
def probe(v):
    out=[np.zeros(3)]+[sg*v*np.eye(3)[i] for i in range(3) for sg in [-1,1]]
    out += [v*(np.eye(3)[i]+np.eye(3)[j])/np.sqrt(2) for i,j in itertools.combinations(range(3),2)]
    return out
def frame(v):
    beta=norm(v);ga=1/np.sqrt(1-beta*beta)
    n=v/beta if beta else np.zeros(3)
    u=ga*np.r_[1.,v]
    E=np.vstack([ga*v,np.eye(3)+(ga-1)*np.outer(n,n)])
    assert norm(E.T@eta@E-np.eye(3))<1e-12 and norm(E.T@eta@u)<1e-12
    return u,E
def design(u):
    return np.r_[u*u, [2*u[i]*u[j] for i,j in itertools.combinations(range(4),2)]]
def vec_to_sym(x):
    G=np.diag(x[:4]); 
    for y,(i,j) in zip(x[4:],itertools.combinations(range(4),2)):G[i,j]=G[j,i]=y
    return G
def areas(R,v,r0):
    u,E=frame(v);Rt=np.einsum('ai,bj,ck,dl,abcd->ijkl',E,E,E,E,R,optimize=True)
    C=np.einsum('ikjl,nk,nl->nij',Rt,dirs,dirs)/3
    assert norm(np.einsum('nij,nj->ni',C,dirs))<1e-10
    eig=eigvalsh(C)
    def surf(r):
        return r*r*np.sum(weights*np.sqrt(np.prod(1-r*r*eig,axis=1)))
    def vol(r):
        return r*np.sum(rw*np.array([surf(r*s) for s in rad]))
    v0=4*np.pi*r0**3/3
    r=brentq(lambda x:vol(x)-v0,.8*r0,1.2*r0,xtol=1e-15)
    return -(surf(r)-4*np.pi*r0*r0)*15/(4*np.pi*r0**4)
def observer_test():
    G=np.array([[.30,.07,-.046,.021],[.07,.09,.031,-.025],[-.046,.031,-.05,.017],[.021,-.025,.017,.02]])
    Ric=G-.5*eta*np.sum(eta*G)
    R=ricci_part(Ric)+.032*rand_weyl()
    assert norm(ric(R)-Ric)<1e-12
    tests=[]
    for v in [.35,.70]:
        U=[frame(x)[0] for x in probe(v)];A=np.array([design(u) for u in U])
        actual=np.array([u@G@u for u in U]);assert norm(vec_to_sym(np.linalg.solve(A,actual))-G)<1e-12
        # Constant measured residual gives -c eta, not arbitrary tensor.
        assert norm(vec_to_sym(np.linalg.solve(A,np.ones(10)))+eta)<1e-12
        for r0 in [.08,.04,.02]:
            vals=np.array([areas(R,p,r0) for p in probe(v)])
            g=vec_to_sym(np.linalg.solve(A,vals));vv=.53
            verify=np.array([areas(R,p,r0) for p in probe(vv)])
            pred=np.array([frame(p)[0]@g@frame(p)[0] for p in probe(vv)])
            err=norm(g-G);cross=np.max(abs(pred-verify))
            assert err<.003 and cross<.003
            tests.append(dict(speed=v,radius=r0,condition=float(np.linalg.cond(A)),tensor_error=err,heldout_speed=vv,heldout_error=float(cross),max_single_error=float(np.max(abs(vals-actual)))))
    # Signed trace quadrature from symmetric six boosts plus rest.
    for v in [.1,.3,.7,.9]:
        ga=1/np.sqrt(1-v*v)
        us=[frame(x)[0] for x in probe(v)[:7]]
        M=sum(np.outer(u,u)/(2*ga*ga*v*v) for u in us[1:])-(1+3/v**2)*np.outer(us[0],us[0])
        assert norm(M-eta)<1e-12
    return dict(target_G=G.tolist(),tensor_checks=60,two_speed_tests=tests,signed_trace_checks=4)
def roots(M):
    e,U=eigh(M);assert min(e)>0
    return (U*np.sqrt(e))@U.T,(U/np.sqrt(e))@U.T
def modular(X,P):
    Xh,Xi=roots(X)
    ev,Q=eigh(Xh@P@Xh);nu=np.sqrt(ev)
    # In these regions all symplectic eigenvalues are safely above 1/2.
    assert np.min(nu)>.5
    eps=np.log((nu+.5)/(nu-.5))
    # Modular mode coordinates q' = D^1/2 Q^T X^-1/2 q, p' converse.
    Wq=Xi@Q@np.diag(nu*eps)@Q.T@Xi
    Wp=Xh@Q@np.diag(eps/nu)@Q.T@Xh
    S=np.sum((nu+.5)*np.log(nu+.5)-(nu-.5)*np.log(nu-.5))
    return S,Wq,Wp,nu
def coherent():
    rows=[]
    L=7;coords=np.array(list(np.ndindex(L,L,L)));n=len(coords)
    ind=lambda y:np.ravel_multi_index(tuple(y%L),(L,L,L))
    K=np.eye(n)*(.25**2+6)
    for i,x in enumerate(coords):
        for a in np.eye(3,dtype=int):
            K[i,ind(x+a)]-=1;K[i,ind(x-a)]-=1
    Kh,Ki=roots(K);X=Ki/2;P=Kh/2
    z=(coords-L//2)
    # Wave packet centered on the box, opposite initial momenta.
    q=np.exp(-np.sum(z*z,axis=1)/3)*np.cos(.9*z[:,0])
    p=np.exp(-np.sum(z*z,axis=1)/3)*np.sin(.9*z[:,0])
    E=.5*(p@p+q@K@q);grad=np.array([(q[ind(x+np.array([1,0,0]))]-q[ind(x-np.array([1,0,0]))])/2 for x in coords]);J=p@grad
    assert abs(J)>.1
    # All reduced Gaussian covariances unchanged by displacement, hence S unchanged.
    for r in [1.,1.45,1.75,2.01]:
        I=np.flatnonzero(norm(z,axis=1)<=r)
        S,Wq,Wp,nu=modular(X[np.ix_(I,I)],P[np.ix_(I,I)])
        dK=.5*(q[I]@Wq@q[I]+p[I]@Wp@p[I])
        assert dK>0
        for a in [.125,.5,1.,2.]:
            # First law is derivative at a=0. Delta K and relative entropy both quadratic.
            rows.append(dict(radius=r,sites=len(I),amplitude=a,entropy=S,entropy_change=0.,modular_energy=a*a*dK,relative_entropy=a*a*dK,energy=a*a*E,momentum_plus=a*a*J,momentum_minus=-a*a*J,min_symplectic_eigenvalue=float(np.min(nu))))
    return dict(lattice_sites=n,rows=rows,global_energy=E,momentum_proxy=J)
if __name__=='__main__':
    print(json.dumps(dict(observer=observer_test(),coherent=coherent()),indent=2))
