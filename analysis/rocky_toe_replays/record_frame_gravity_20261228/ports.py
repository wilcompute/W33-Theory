"""Raw exchange amplitudes to all ten gravitational variations. Uses local current time."""
import numpy as np,json
from itertools import combinations,combinations_with_replacement
from bonds import signed,response
from nonlinear import frame,inv,tr,det,terms_at,einstein_at
eye=np.eye(4)
V=np.stack([*eye,*[eye[i]+s*eye[j] for i,j in combinations(range(4),2) for s in (1,-1)]])
def moments(p,read=False):
    a=(signed(p) if read else p).sum(-1)
    b=(response(p) if read else p*p).sum(-1)
    return np.einsum('...d,di,dj->...ij',b,V,V),a@V
def construct(w,s):
    gap=np.sqrt(2*w-s*s)
    return np.stack([(s+gap)/2,(s-gap)/2],-1)
def lift(K,J):
    U=inv(K)
    b=np.einsum('...i,...ij,...j->...',J,U,J)
    W=K-2*np.einsum('...i,...j->...ij',J,J)/b[...,None,None]
    return np.sqrt(-det(W))[...,None,None]*inv(W)
def experiment(n):
    x,y=np.indices((n,n))*2*np.pi/n
    eta=np.array([-1,1,1,1])
    rng=np.random.default_rng(441)
    w=np.array([.52]*4+[.08]*12)*(1+.14*sum(z[...,None]*a for z,a in zip(
        [np.sin(x),np.cos(2*y),np.sin(x-y),np.cos(2*x+y)],rng.normal(size=(4,16)))))
    s=np.zeros_like(w)
    s[...,0]=.55+.08*np.sin(y)
    s[...,1]=.03*np.cos(x)
    p=construct(w,s)
    K,J=moments(p,True)
    g=lift(K,J)
    # Use the measured primitive channels for the variational experiment
    p=signed(p)
    K,J=moments(p)
    assert np.max(abs(lift(K,J)-g))<1e-7
    g=lift(K,J)
    assert np.max(np.einsum('...i,...ij,...j->...',J,g,J))<0
    def d(a,i):return (np.roll(a,-1,i)-np.roll(a,1,i))*n/(4*np.pi) if i<2 else np.zeros_like(a)
    def grad(a):return np.stack([d(a,i) for i in range(4)],axis=2)
    U=inv(g)
    vol=np.sqrt(-det(g))
    R,E=einstein_at(g,d,grad)
    def action(ports):
        G=lift(*moments(ports))
        return np.array([-.25,-.5,1])@terms_at(frame(G,eta),eta,grad)
    # Differential in ten independent directions in the original amplitudes.
    directions=[0,1,2,3,4,6,8,10,12,14]
    z=1.e-20
    a=[]; b=[]
    for l in directions:
        f=sum(u*v for u,v in zip(rng.normal(size=4),[np.sin(x),np.cos(y),np.sin(x-y),np.cos(2*x+y)]))
        q=p.astype(complex)
        q[...,l,0]+=1j*z*f
        q[...,l,1]-=1j*z*f
        dg=lift(*moments(q)).imag/z
        a.append(action(q).imag/z)
        b.append(-np.mean(vol*np.einsum('...ij,...ij->...',E,dg)))
    # Local rank at each cell via product of determinants
    base=np.array([[V[l,i]*V[l,j] for i,j in combinations_with_replacement(range(4),2)] for l in directions])
    assert abs(det(base))==1 and np.min(abs(p[...,0]-p[...,1]))>1e-3
    return dict(n=n,action=float(action(p)),EH=np.mean(vol*R),
                relative=np.linalg.norm(np.subtract(a,b))/np.linalg.norm(b),port=a,metric=b)
if __name__=='__main__':
    rows=[experiment(n) for n in (12,24,48,96)]
    assert rows[-1]['relative']<.005
    print(json.dumps(rows,indent=2))
