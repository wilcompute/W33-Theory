"""Classical record covariances versus coherent dispersion. Includes nonuniform memory."""
from pathlib import Path
import numpy as np,json
from reconstruct import exchange
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
def coin(p,side=1):
    a,b,c=np.sqrt(p)
    return 1j*np.array([[0,a,b,c],[-a,0,side*c,-side*b],[-b,-side*c,0,side*a],[-c,side*b,-side*a,0]])
def simulate(p,rng):
    C=coin(p)
    assert np.allclose(C@C,np.eye(4))
    M=abs(C)**2
    assert np.allclose(M@X,X*(2*p-1))
    k=rng.uniform(-np.pi,np.pi,(300,3))
    U=np.exp(1j*k@X.T)[:,:,None]*C
    eig=np.linalg.eigvals(U)
    cos=np.cos(2*k)@p
    err=np.max(abs(eig**4-2*cos[:,None]*eig**2+1))
    speed=(np.sin(2*k)**2@p)/(1-cos*cos)
    assert err<1e-10 and speed.max()<=1+1e-10
    # The sign retained on a transition equals the matching label.
    n=250000
    u=rng.choice(3,size=n,p=p)
    signs=np.cumprod(2*np.eye(3,dtype=int)[u]-1,axis=0)
    phat=((signs[1:]*signs[:-1]).mean(0)+1)/2
    # independently use long blocks
    D=signs.reshape(-1,50,3).sum(1).var(0)/50
    v2=D/(1+D)
    assert np.max(abs(phat-p))<.006 and np.max(abs(v2-p))<.035
    return dict(true=p.tolist(),inferred=phat.tolist(),blocks=v2.tolist(),dispersion_error=float(err),bound=float(speed.max()))
def memory(n,amp):
    # rotor of n states advances/reverses according to the retained partition sign
    phase=2*np.pi*np.arange(n)/n
    p=(1+amp*np.cos(phase))/3
    f=np.sqrt(2/(1-p))
    dx=2*np.pi/n
    # metric du^2+f(u)^2(dy^2+dz^2), du=dx/sqrt(p)
    der=lambda y:np.sqrt(p)*(np.roll(y,-1)-np.roll(y,1))/(2*dx)
    R=-4*der(der(f))/f-2*(der(f)/f)**2
    volume=f*f/np.sqrt(p)
    # doubly stochastic evolution with uniform invariant distribution
    M=np.array([abs(coin(np.array([a,(1-a)/2,(1-a)/2])))**2 for a in p])
    assert np.allclose(M.sum(1),1)
    delays=(1/np.sqrt(p)).mean()
    return dict(n=n,amp=amp,minR=float(R.min()),maxR=float(R.max()),delay=float(delays),
        volumeRatio=float(volume.max()/volume.min()),integral=float((volume*R).mean()))
def main():
    rng=np.random.default_rng(198)
    # diagonal rephasing identifies which quaternion orientation matches the ternary construction
    C=exchange(3)[0]
    sides=[]
    for s in (1,-1):
        Q=coin(np.ones(3)/3,s)
        v=np.r_[1,C[1:,0]/Q[1:,0]]
        if np.allclose(C,v[:,None]*Q*v.conj()): sides.append(s)
    assert len(sides)==1
    o=dict(side=sides,tests=[simulate(np.array(x),rng) for x in [[1/3]*3,[.1,.3,.6],[.5,.25,.25],[.05,.8,.15]]],
           memory=[memory(n,a) for n in (32,64,128,256,512) for a in (0,.6)])
    print(o['tests'],o['memory'][-1])
    Path(__file__).with_suffix('.json').write_text(json.dumps(o,indent=1)+'\n')
if __name__=='__main__':main()
