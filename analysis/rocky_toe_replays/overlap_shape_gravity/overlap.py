"""Local update from the variation of a signed log Born fidelity sum. No curvature in the update."""
import numpy as np,json
def dot(x,y):
    return x[...,0]*y[...,0]-np.sum(x[...,1:]*y[...,1:],axis=-1)
def force(x,y):
    c=dot(x,y)[...,None]
    return (y-c*x)/(1+c)
def move(x,v):
    s=-dot(v,v)[...,None]
    assert np.max(s)<1
    z=((1+s)*x+2*v)/(1-s)
    return z/np.sqrt(dot(z,z))[...,None]
def shift(x,i):return np.roll(x,-i,axis=0)
def launch(n):
    u=np.arange(n)*2*np.pi/n
    p=.53*np.cos(u)+.09*np.cos(3*u)
    q=.35*np.cos(2*u)
    a=np.exp(p)
    b=np.exp(-p)+a*q*q
    return np.stack([(a+b)/2,(a-b)/2,a*q],axis=-1)
def evolve(n,weight=1.):
    h=2*np.pi/n
    dt=h/2
    X=[launch(n)]
    errors=[]
    for i in range(n//4+4):
        t=1+i*dt
        x=X[-1]
        space=(dt/h)**2*t**weight*(force(x,shift(x,1))+force(x,shift(x,-1)))
        # symmetric half spatial impulse at the initial free boundary (zero momentum)
        v=(space-(t-dt/2)**weight*force(x,X[-2]) if i else space/2)/(t+dt/2)**weight
        y=move(x,v)
        errors.append(abs(force(x,y)-v).max())
        X.append(y)
    X=np.array(X)
    # Measure both null rates at midpoints (i,x) using symmetric offsets.
    # Extrapolate first two time samples to second order for the integral.
    def rate(s):
        c=dot(np.roll(X[4:],-s,axis=1),np.roll(X[:-4],s,axis=1))
        return np.log1p((c-1)/2)/(2*h)**2
    plus,minus=rate(1),rate(-1)
    t=1+dt*np.arange(len(X))
    def fill(y):
        return np.vstack([3*y[0]-2*y[1],2*y[0]-y[1],y,2*y[-1]-y[-2],3*y[-1]-2*y[-2]])
    energy=t[:,None]*fill((plus+minus)/2)
    flux=t[:,None]*fill((plus-minus)/2)
    l=np.vstack([np.zeros(n),np.cumsum((energy[1:]+energy[:-1])*dt/2,axis=0)])
    return h,dt,X,l,flux,max(errors)
def metric(X,l,scale=1.):
    n=X.shape[1]
    t=1+np.arange(len(X))[:,None]*np.pi/n
    M=np.zeros((*X.shape[:2],4,4))
    M[...,1,1]=np.exp(2*scale*l)/np.sqrt(t)
    M[...,0,0]=-M[...,1,1]
    M[...,2,2]=t*(X[...,0]+X[...,1])
    M[...,3,3]=t*(X[...,0]-X[...,1])
    M[...,2,3]=M[...,3,2]=t*X[...,2]
    return M

def ricci(M,h,dt):
    # Generic coordinate definition; fields independent of coordinates 2,3.
    def deriv(A,i):
        if i>1:return np.zeros_like(A)
        return (np.roll(A,-1,i)-np.roll(A,1,i))/(2*(dt if i==0 else h))
    dim=M.shape[-1]
    g=np.linalg.inv(M)
    d=np.stack([deriv(M,i) for i in range(dim)],axis=2)
    G=.5*np.einsum('...kl,...ijl->...kij',g,d+d.swapaxes(2,3)-d.transpose(0,1,3,4,2))
    R=np.einsum('...kkl,...lij->...ij',G,G)-np.einsum('...kjl,...lik->...ij',G,G)
    for k in range(dim):
        R+=deriv(G[:,:,k],k)
        R[:,:,:,k]-=deriv(np.einsum('...lil->...i',G),k)
    return R[len(M)//2]

def trial(n,weight=1.):
    h,dt,X,l,flux,e=evolve(n,weight)
    i=n//4
    def err(scale):
        R=ricci(metric(X,l,scale)[i-2:i+3],h,dt)
        return float(abs(R).max())
    mismatch=(shift(l[i],1)-shift(l[i],-1))/(2*h)-flux[i]
    return dict(n=n,weight=weight,stationarity=e,shape_det_error=abs(dot(X,X)-1).max(),
        lapse_gradient_error=abs(mismatch).max(),log_clock_max=l[i].max(),
        ricci=err(1),no_feedback=err(0),double_feedback=err(2),
        cross_max=abs(X[i,:,2]).max())
if __name__=='__main__':
    rows=[trial(n) for n in [32,64,128,256,512,1024]]+[trial(256,0)]
    print(json.dumps(rows,indent=2))
