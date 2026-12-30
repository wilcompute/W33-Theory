"""Test what the edge Gram map forgets about a quaternionic lift."""
from full import solve,np,json
def conj(a):
    return a*np.array([1,-1,-1,-1])
def mul(a,b):
    return np.concatenate([(a[...,0]*b[...,0]-(a[...,1:]*b[...,1:]).sum(-1))[...,None],
        a[...,0:1]*b[...,1:]+b[...,0:1]*a[...,1:]+np.cross(a[...,1:],b[...,1:])],axis=-1)
def octprod(x,y):
    a,b=x[...,:4],x[...,4:];c,d=y[...,:4],y[...,4:]
    return np.concatenate([mul(a,c)-mul(conj(d),b),mul(d,a)+mul(b,conj(c))],axis=-1)
def base(z):
    a,b=z[:,:4],z[:,4:]
    return np.c_[2*mul(a,conj(b)),(a*a-b*b).sum(1)]
def qlink(z,i,j):
    q=mul(conj(z[i,:4]),z[j,:4])+mul(conj(z[i,4:]),z[j,4:])
    return q/np.linalg.norm(q,axis=1)[:,None]
def loops(z,w):
    i,j,k=np.unique(np.sort(w.T[:,[0,1,2]],axis=1),axis=0).T
    h=mul(mul(qlink(z,i,j),qlink(z,j,k)),qlink(z,k,i))
    return np.linalg.norm(h-np.eye(4)[0],axis=1)
def run():
    Z,w,info=solve(.1,np.zeros(720))
    rng=np.random.default_rng(302)
    a=rng.normal(size=(120,4));a/=np.linalg.norm(a,axis=1)[:,None]
    Y=np.c_[mul(Z[:,:4],a),mul(Z[:,4:],a)]
    l=loops(Z,w)
    # same graph comparisons even with a different identification of quaternion halves
    R=Z[:,[0,1,2,4,3,5,6,7]]
    m=loops(R,w)
    i,j=w.E.T
    def gram(z):return (z[i]*z[j]).sum(1)
    # Seven left multiplications by imaginary octonion units are real Clifford matrices.
    I=np.eye(8)
    L=np.array([octprod(np.broadcast_to(e,I.shape),I).T for e in I[1:]])
    err=max(np.abs(A@B+B@A+(2*I if i==j else 0)).max() for i,A in enumerate(L) for j,B in enumerate(L))
    norm=abs(np.linalg.norm(octprod(Z,R),axis=1)-1).max()
    assert err==0 and norm<1e-12 and abs(loops(Y,w)-l).max()<1e-12
    assert abs(base(Y)-base(Z)).max()<1e-12 and abs(gram(Z)-gram(R)).max()<1e-12
    return dict(clifford_error=err,octonion_norm_error=norm,hopf_error=abs(base(Y)-base(Z)).max(),
                gauge_gram_change=abs(gram(Y)-gram(Z)).max(),loop_change=abs(m-l).max(),
                gauge_loop_error=abs(loops(Y,w)-l).max(),same_gram_error=abs(gram(Z)-gram(R)).max())
if __name__=='__main__':print(json.dumps(run(),indent=2))
