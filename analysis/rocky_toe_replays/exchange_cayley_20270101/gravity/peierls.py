"""Causal Gowdy Green kernel, finite exact probe symplectic compression.
No external repository required. Requires NumPy & SciPy.
"""
import json, math
from pathlib import Path
import numpy as np
from scipy.special import jv,yv,gamma,ellipk,hyp2f1
from numpy.polynomial.legendre import leggauss

def mx(x):return float(np.max(np.abs(x)))
def Jmat(n): return np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])

def green(t,s,r):
    """Retarded positive kernel for t>s, on the real line; multiply sign for Poisson."""
    z=(t*t+s*s-r*r)/(2*t*s)
    return ellipk((1-z)/2)/(np.pi*np.sqrt(t*s))

def gperiod(t,s,r):
    if t==s:return 0.
    # r is x-y and both coordinates are in [0,2pi).
    d=abs(t-s)
    lo=math.ceil((-d-r)/(2*np.pi));hi=math.floor((d-r)/(2*np.pi))
    return sum(np.sign(s-t)*green(t,s,r+2*np.pi*k) for k in range(lo,hi+1))

def mode_green(t,s,k):
    if k == 0:return np.log(t/s)
    return np.pi/2*(jv(0,k*s)*yv(0,k*t)-yv(0,k*s)*jv(0,k*t))

def fourier_check():
    X,W=leggauss(384);rows=[]
    for s,t in [(0.31,.75),(.7,1.9),(1.2,4.7),(.5,7.15),(1.4,8.3)]:
        d=t-s; r=X*d
        expected=np.array([mode_green(t,s,k)for k in range(81)])
        observed=d*(np.cos(np.arange(81)[:,None]*r)*green(t,s,r))@W
        err=mx(expected-observed)
        assert err<1e-10
        rows.append(dict(s=s,t=t,wraps=int(d/(2*np.pi)),modes=81,residual=err,
                         zero_mode_exact=float(expected[0]),periodic_spacelike_check=float(gperiod(t,s,np.pi)) if d<np.pi else None))
        if d<np.pi:assert gperiod(t,s,np.pi)==0.
    return rows

def spatial_normalization(width,m=6,odd=False):
    return 1/np.sqrt(width*gamma(1.5 if odd else .5)*gamma(2*m+1)/gamma(2*m+(2.5 if odd else 1.5)))

def profile_hat(k,width,m=6,odd=False):
    k=np.asarray(k)
    z=k*width
    res=np.empty(z.shape,float)
    res[z==0]=0. if odd else width*np.sqrt(np.pi)*gamma(m+1)/gamma(m+1.5)
    use=z!=0
    res[use]=width*np.sqrt(np.pi)*gamma(m+1)*(2/z[use])**(m+.5)*jv(m+(.5+int(odd)),z[use])
    return res*spatial_normalization(width,m,odd)

def W(t,K):
    """Canonical mode evolution, ordering cos set then sin set."""
    k=np.arange(1,K+1)
    a=np.stack([jv(0,k*t),yv(0,k*t),-t*k*jv(1,k*t),-t*k*yv(1,k*t)],axis=-1).reshape(-1,2,2)
    b=np.stack([jv(0,k),yv(0,k),-k*jv(1,k),-k*yv(1,k)],axis=-1).reshape(-1,2,2)
    return np.concatenate([np.array([[[1,np.log(t)],[0,1]]]),a@np.linalg.inv(b),a@np.linalg.inv(b)],axis=0)

def probe_rows(events,K,odd=False):
    out=[]
    for t,x,w in events:
        k=np.arange(1,K+1);H=profile_hat(np.arange(K+1),w,odd=odd)
        f=np.r_[H[0]/np.sqrt(2*np.pi),H[1:]*(-np.sin(k*x)if odd else np.cos(k*x))/np.sqrt(np.pi),H[1:]*(np.cos(k*x)if odd else np.sin(k*x))/np.sqrt(np.pi)]
        u=W(t,K)
        out.extend([np.r_[f*u[:,0,0],f*u[:,0,1]],np.r_[f*u[:,1,0],f*u[:,1,1]]])
    return np.array(out)

def gram(R):
    n=R.shape[1]//2
    return R[:,:n]@R[:,n:].T-R[:,n:]@R[:,:n].T

def causal_block(a,b,quad=28,odd=False):
    """Direct smearing of exact causal kernel and analytic time derivatives.
    All selected supports are strictly separated from the null boundary except identical probes.
    At equal time and disjoint support, exact canonical block vanishes.
    """
    t,x,w=a;s,y,v=b
    if a==b:return np.array([[0.,1.],[-1.,0.]]),'same'
    dis=abs((x-y+np.pi)%(2*np.pi)-np.pi); d=abs(t-s)
    if d==0:
        assert dis>w+v
        return np.zeros((2,2)),'spacelike'
    if dis-(w+v)>d:return np.zeros((2,2)),'spacelike'
    assert dis+w+v<d and d<np.pi
    X,Wg=leggauss(quad)
    r=(x-y+np.pi)%(2*np.pi)-np.pi+w*X[:,None]-v*X[None,:]
    z=(t*t+s*s-r*r)/(2*t*s)
    A=(1-z)/2
    f=hyp2f1(.5,.5,1,A);fp=-hyp2f1(1.5,1.5,2,A)/8;fpp=9*hyp2f1(2.5,2.5,3,A)/128
    zt=1/(2*s)-s/(2*t*t)+r*r/(2*t*t*s)
    zs=1/(2*t)-t/(2*s*s)+r*r/(2*s*s*t)
    zts=-1/(2*s*s)-1/(2*t*t)-r*r/(2*t*t*s*s)
    pref=np.sign(s-t)/(2*np.sqrt(t*s))
    weight=Wg*(1-X*X)**6*(X if odd else 1)
    wt=w*v*spatial_normalization(w,odd=odd)*spatial_normalization(v,odd=odd)*np.outer(weight,weight)
    b00=pref*f;b01=pref*(-f/2+s*fp*zs);b10=pref*(-f/2+t*fp*zt)
    b11=pref*(f/4-t*fp*zt/2-s*fp*zs/2+t*s*(fpp*zt*zs+fp*zts))
    return np.array([[np.sum(wt*b00),np.sum(wt*b01)],[np.sum(wt*b10),np.sum(wt*b11)]]),'timelike'

def causal_matrix(events,odd=False):
    m=len(events);G=np.zeros((2*m,2*m));classes={}
    for i in range(m):
        for j in range(i,m):
            B,label=causal_block(events[i],events[j],odd=odd);G[2*i:2*i+2,2*j:2*j+2]=B
            G[2*j:2*j+2,2*i:2*i+2]=-B.T
            classes[i,j]=label
    return G,classes

def factor(G,tol=1e-11):
    """Skew Gram pivot elimination: exact algebra, numerical evaluation."""
    A=G.copy();us=[];vs=[]
    while mx(A)>tol:
        i,j=np.unravel_index(np.argmax(abs(A)),A.shape);g=A[i,j]
        u=A[:,i]/np.sqrt(abs(g));v=np.sign(g)*A[:,j]/np.sqrt(abs(g))
        us.append(u);vs.append(v)
        A-=np.outer(u,v)-np.outer(v,u)
        A=(A-A.T)/2
    assert len(us)>0
    return np.column_stack(us+vs)

def test_layout(events,odd=False):
    G,classes=causal_matrix(events,odd=odd);m=len(events)
    # no Fourier truncation used to define G (the causal kernel fixes exact cross zeros)
    R=probe_rows(events,2048,odd=odd);Gs=gram(R)
    err=mx(G-Gs);assert err<2e-10
    B=factor(G);J=Jmat(B.shape[1]//2)
    assert mx(G-B@J@B.T)<1e-10 and B.shape[1]==2*m
    # Realize symplectic section in Cauchy data; spectral check of exact formula.
    # L=J_big R.T G^{-1} B, implemented through the block permutation.
    L=np.linalg.solve(G,B);n=R.shape[1]//2
    zero_mode=mx(R[:,[0,n]]);assert not odd or zero_mode==0
    L=np.r_[R[:,n:].T@L,-R[:,:n].T@L]
    lift=mx(R@L-B);symp=mx(L[:n].T@L[n:]-L[n:].T@L[:n]-J)
    assert max(lift,symp)<5e-9
    space=[(i,j)for (i,j),label in classes.items()if label=='spacelike'];time=[(i,j)for(i,j),label in classes.items()if label=='timelike']
    assert space and time
    def blocs(A,p):i,j=p;return A[2*i:2*i+2,2*j:2*j+2]
    def leak(A):return max(mx(blocs(A,p)) for p in space)
    assert leak(G)==0 and leak(B@J@B.T)<1e-10
    # Finite Fourier regulators in contrast do not preserve strict spacelike locality.
    truncations=[]
    for k in [2,4,8,16,32,64,128]:
        A=gram(probe_rows(events,k,odd=odd));truncations.append(dict(K=k,canonical_pairs=2*k+1,spacelike_leak=leak(A),all_bracket_error=mx(A-G)))
    # Nested extension preserving old detector brackets. New residual rank counts new pairs.
    ext=[]
    for k in range(1,m):
        A=G[:2*k,:2*k];C=G[2*k:2*k+2,2*k:2*k+2];F=G[:2*k,2*k:2*k+2]
        S=C+F.T@np.linalg.solve(A,F)
        T=np.block([[np.eye(2*k),np.zeros((2*k,2))],[F.T@np.linalg.inv(A),np.eye(2)]])
        target=np.block([[A,np.zeros((2*k,2))],[np.zeros((2,2*k)),S]])
        res=mx(T@G[:2*k+2,:2*k+2]@T.T-target)
        assert res<1e-10
        ext.append(dict(old_pairs=k,added_rank=int(np.linalg.matrix_rank(S)),Schur_residual=res))
    # Nonlinear local detector functions and Weyl phases depend only on brackets.
    rng=np.random.default_rng(233);nonlinear=0.;weyl=0.
    for _ in range(20):
        i,j=space[int(rng.integers(len(space)))];w=rng.normal(size=2*m)
        # N_i=sin(Q_i)+P_i^2, M_j=cos(Q_j)*P_j.
        x=B@w;di=np.zeros(2*m);dj=di.copy();di[2*i:2*i+2]=[np.cos(x[2*i]),2*x[2*i+1]]
        dj[2*j:2*j+2]=[-np.sin(x[2*j])*x[2*j+1],np.cos(x[2*j])]
        nonlinear=max(nonlinear,abs(float((di@B)@J@(dj@B))))
        a,b,c=rng.normal(size=(3,2*m));phase=lambda v,u:np.exp(-.5j*v@G@u)
        weyl=max(weyl,abs(phase(a,b)*phase(a+b,c)-phase(b,c)*phase(a,b+c)))
    assert max(nonlinear,weyl)<1e-10
    return dict(events=[list(x)for x in events],zero_mean_smears=odd,zero_mode_coefficient_max=zero_mode,minimal_pairs=m,probe_rank=2*m,spacelike_pairs=len(space),timelike_pairs=len(time),
                direct_Bessel_agreement=err,compressed_bracket_residual=mx(G-B@J@B.T),full_solution_lift_residual=lift,
                symplectic_lift_residual=symp,compressed_spacelike_leak=leak(B@J@B.T),nonlinear_probe_spacelike_bracket=nonlinear,
                Weyl_associativity=weyl,truncations=truncations,extensions=ext,
                maximum_timelike_response=max(mx(blocs(G,p))for p in time))

def run():
    layouts=[
        [(t,x+.03*(j-1),w)for j,(t,w) in enumerate([(1.,.10),(1.45,.09),(1.96,.11)])for x in [.35,2.35,4.35]],
        [(1.,.1,.05),(1.,2.,.05),(1.,4.8,.05),(1.5,.4,.05),(1.5,2.35,.05),(1.5,5.05,.05),(2.15,.72,.05),(2.15,2.61,.05),(2.15,5.4,.05)],
        [(1.,.4,.06),(1.,2.1,.06),(1.6,.32,.06),(1.6,1.3,.06),(2.3,.44,.06),(2.3,1.22,.06)]
    ]
    rows=[test_layout(l)for l in layouts]+[test_layout(layouts[0],odd=True)]
    return dict(fourier=fourier_check(),layouts=rows,
                certificate='Legendre kernel with exact lightcone support; finite selected smeared canonical probe algebras. Not all point fields or gauge-dressed metric observables.')
if __name__=='__main__':
    out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print([(r['direct_Bessel_agreement'],r['compressed_bracket_residual'],r['symplectic_lift_residual'])for r in out['layouts']])
