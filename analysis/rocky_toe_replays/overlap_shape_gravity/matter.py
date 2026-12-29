"""Joint Gaussian and real qubit records. Recover all Ricci components from the metric stencil."""
from overlap import *
def scalar(n):
    a=np.arange(n)*2*np.pi/n
    y=[.48*np.cos(a)+.25*np.cos(3*a)]
    dt=np.pi/n
    for i in range(n//4+4):
        f=y[-1]
        t=1+i*dt
        space=t*.25*sum(np.tan((shift(f,k)-f)/np.sqrt(2)) for k in [-1,1])
        v=(space-(t-dt/2)*np.tan((y[-2]-f)/np.sqrt(2)) if i else space/2)/(t+dt/2)
        y.append(f+np.sqrt(2)*np.arctan(v))
    return np.array(y)
def run(n):
    h,dt,X,l,flux,e=evolve(n)
    phi=scalar(n)
    t=1+dt*np.arange(len(X))
    def null(s):
        dq=np.roll(phi[4:],-s,axis=1)-np.roll(phi[:-4],s,axis=1)
        # Full precision matrix is t times unimodular shape. F = 4 t1 t2 / det(t1 G1+t2 G2).
        a,b=t[4:,None],t[:-4,None]
        c=dot(np.roll(X[4:],-s,axis=1),np.roll(X[:-4],s,axis=1))
        F=4*a*b/(a*a+b*b+2*a*b*c)*np.cos(dq/np.sqrt(2))**2
        return -np.log(F)/(2*h)**2
    r=t[2:-2,None]*(null(1)+null(-1))/2
    r=np.vstack([3*r[0]-2*r[1],2*r[0]-r[1],r,2*r[-1]-r[-2],3*r[-1]-2*r[-2]])
    log_omega=np.vstack([np.zeros(n),np.cumsum((r[1:]+r[:-1])*dt/2,axis=0)])-.5*np.log(t[:,None])
    i=n//4
    grad=np.zeros((n,4))
    grad[:,0]=(phi[i+1]-phi[i-1])/(2*dt)
    grad[:,1]=(shift(phi[i],1)-shift(phi[i],-1))/(2*h)
    source=np.einsum('ni,nj->nij',grad,grad)
    R=ricci(metric(X,log_omega+.25*np.log(t[:,None]))[i-2:i+3],h,dt)
    bare=ricci(metric(X,l)[i-2:i+3],h,dt)
    def lift(a):
        # Keep t as the orbit volume. Extra circle is spacelike.
        Y=metric(X,log_omega+.25*np.log(t[:,None]))[i-2:i+3]
        scale=np.exp(a*phi[i-2:i+3])
        g=np.zeros((5,n,5,5))
        g[:,:,:4,:4]=Y*scale[...,None,None]
        g[:,:,4,4]=scale**-2
        return abs(ricci(g,h,dt)).max()
    return dict(lift=lift(np.sqrt(2/3)),wrong_lift=lift(.5),n=n,source_max=abs(source).max(),residual=abs(R-source).max(),
        fitted=np.sum(R*source)/np.sum(source**2),ignore_qubit=abs(bare-source).max())
if __name__=='__main__':
    out=[run(n) for n in (64,128,256,512,1024)]
    print(json.dumps(out,indent=2))
