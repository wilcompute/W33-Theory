"""Local four-coordinate vacuum-action variation with raw exchange variables."""
import numpy as np,json
from nonlinear import frame,det,einstein_at,terms_at
from ports import V,construct,lift,moments
rng=np.random.default_rng(4421)
wave=rng.integers(-2,3,(7,4))
coeff=rng.normal(size=(7,len(V)))
pt=rng.normal(size=(9,4))
eta=np.array([-1,1,1,1])
directions=[0,1,2,3,4,6,8,10,12,14]
def test(h):
    # nine independent stencils. First axis labels the sample and second the offset
    basis=np.eye(4)
    offsets=[np.zeros(4),*basis,*(-basis)]
    offsets+= [a+b for a in offsets[1:] for b in offsets[1:]]
    offsets=np.unique(offsets,axis=0)
    ind={tuple(v):i for i,v in enumerate(offsets)}
    c=ind[(0.,)*4]
    def d(a,i):
        r=np.zeros_like(a)
        for l,v in enumerate(offsets):
            if abs(v).sum()<=1:
                r[:,l]=(a[:,ind[tuple(v+basis[i])]]-a[:,ind[tuple(v-basis[i])]])/(2*h)
        return r
    def grad(a):return np.stack([d(a,i) for i in range(4)],axis=2)
    x=pt[:,None,:]+h*offsets
    w=np.array([.52]*4+[.08]*12)*np.exp(.08*np.sin(x@wave.T)@coeff)
    s=np.zeros_like(w)
    s[...,0]=.38+.04*np.sin(x[...,2])
    s[...,2]=.06*np.sin(x[...,1])
    p=construct(w,s)
    field=lambda p:lift(*moments(p))
    g=field(p)
    R,Ein=einstein_at(g,d,grad)
    vol=np.sqrt(-det(g))
    # Local EL by differentiating integrated density wrt the central variables.
    # Only center and its eight immediate neighbours depend on the central field.
    def S(q):
        return np.array([-.25,-.5,1])@terms_at(frame(field(q),eta),eta,grad)*len(offsets)*len(pt)
    err=[]; ref=[]
    z=1e-20
    for l in directions:
        q=p.astype(complex)
        q[:,c,l,0]+=1j*z
        q[:,c,l,1]-=1j*z
        dg=field(q).imag/z
        b=-vol[:,c]*np.einsum('nij,nij->n',Ein[:,c],dg[:,c])
        # get each stencil independently via density mean with per-stencil output
        a=terms_local(q,grad).imag/z
        assert abs(a.sum()-S(q).imag/z)<1.e-8
        err.extend(a-b);ref.extend(b)
    return dict(h=h,relative=np.linalg.norm(err)/np.linalg.norm(ref),peak=max(abs(np.array(err))),target_norm=np.linalg.norm(ref))
def terms_local(q,grad):
    return np.array([-.25,-.5,1])@terms_at(frame(lift(*moments(q)),eta),eta,grad,local=True)
if __name__=='__main__':
    out=[test(h) for h in (.08,.04,.02,.01,.005)]
    print(json.dumps(out,indent=2))
    assert out[-1]['relative']<.001
