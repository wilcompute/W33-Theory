"""Volume-conditioned matter phases, two supplied tensor oscillators, rate test."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.integrate import simpson
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from toe_pass13164_grains import solve
from growth import c,p,q

def matter(n,samples):
    # Both registers translate the same profile by half the period.
    x,y,z=2*np.pi*np.indices((n,)*3)/n
    a=1+.8*np.cos(x)*np.cos(y)*np.cos(z)
    b=np.roll(a,n//2,axis=0)
    G=.05
    tau=np.linspace(1,2,samples)
    levels=[]
    for V in tau:
        row=[]
        for rho in [2*a,a+b,2*b]:
            K2,psi,err=solve(rho,G=G,V=V)
            assert err<1e-8 and psi.min()>0
            row.append(np.sqrt(K2)/(12*np.pi*G))
        levels.append(row)
    E=np.array(levels)
    assert np.max(abs(E[:,0]-E[:,2]))<1e-9
    phases=simpson(E,x=tau,axis=0)
    amps=np.exp(-1j*phases)[[0,1,1,2]].reshape(2,2)/2
    assert abs(np.linalg.norm(amps)-1)<1e-12
    eta=phases[0]-2*phases[1]+phases[2]
    assert abs(2*abs(np.linalg.det(amps))-abs(np.sin(eta/2)))<1e-12
    return dict(n=n,samples=samples,conditional_phase=float(eta),concurrence=float(2*abs(np.linalg.det(amps))))

def tensors(dim,steps):
    # Real mode with k along z. Check transverse traceless dimension.
    from scipy.linalg import null_space
    C=np.array([[0,0,0,0,1,0],[0,0,0,0,0,1],[0,0,1,0,0,0],[1,1,1,0,0,0]])
    assert null_space(C).shape==(6,2)
    # Project squares after forming them in the larger space.
    a=np.diag(np.sqrt(np.arange(1,dim+1)),1)
    X=(a+a.T)/np.sqrt(2)
    P=(a-a.T)/(1j*np.sqrt(2))
    x2=(X@X)[:-1,:-1]
    p2=(P@P)[:-1,:-1]
    I=np.eye(dim)
    phi=np.zeros(dim*dim,complex)
    phi[0]=1
    loc=np.eye(dim,dtype=complex)[:,0]
    def f(e):return 4*(np.sqrt(4+e)-2)
    for V in 1+(np.arange(steps)+.5)/steps:
        h=(p2/V+V**(1/3)*x2)/2
        e,U=np.linalg.eigh(h)
        W=np.kron(U,U)
        phi=W@(np.exp(-1j*f(np.add.outer(e,e).ravel())/steps)*(W.T@phi))
        loc=U@(np.exp(-1j*f(e)/steps)*(U.T@loc))
    assert abs(np.linalg.norm(phi)-1)<1e-10
    def entropy(v):
        z=np.linalg.svd(v.reshape(dim,dim),compute_uv=False)
        return float(1-sum(z**4))
    return dict(dim=dim,steps=steps,shared_linear_entropy=entropy(phi),
                additive_linear_entropy=entropy(np.kron(loc,loc)))

def rates():
    # Count and volume at the end of each block. No fitted redshift law.
    r=0
    ticks=[0]
    cells=[126]
    for _ in range(2000):
        r+=p
        k=int(r/q)
        r-=k*q
        ticks.append(ticks[-1]+1+k)
        cells.append(cells[-1]+3+k)
    out={}
    for w in (1,10,100,500):
        err=np.abs(np.diff(ticks[::w])/(c*np.diff(cells[::w]))-1)
        assert err.max()<=q/(c*5*w)
        out[w]=float(err.max())
    return out

if __name__=='__main__':
    print(json.dumps(dict(matter=[matter(n,s) for n,s in [(6,9),(8,17),(10,33)]],
        tensor=[tensors(d,s) for d,s in [(4,32),(6,64),(8,128),(10,256)]],max_rate_error=rates()),indent=2))
