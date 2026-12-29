"""Scalar control. The uniform oscillator on a torus is removed, i.e. use neutral sources."""
import numpy as np,json

def lattice(n):
    a=4*np.sin(np.pi*np.arange(n)/n)**2
    w2=a[:,None,None]+a[None,:,None]+a[None,None,:]
    w2[0,0,0]=np.inf
    static=np.fft.ifft((1/w2).mean((1,2))).real
    def ratio(r):return 4*np.pi*r*(r+1)*(static[r]-static[r+1])
    return dict(n=n,ratios=[ratio(r) for r in (3,6,9,12,16)])
def record(n=12):
    k=np.arange(n)
    a=4*np.sin(np.pi*k/n)**2
    omega=np.sqrt(a[:,None,None]+a[None,:,None]+a[None,None,:]).reshape(-1)[1:]
    dt=.8
    assert dt*omega.max()<np.pi
    def predict(r):
        # Dipole with separation r. -log visibility per squared source.
        w=1-np.cos(2*np.pi*r*np.broadcast_to(k[:,None,None],(n,n,n)).flatten()[1:]/n)
        power=w/n**3
        ans=0.
        for start in range(1,8192,256):
            j=np.arange(start,start+256,2)
            ans+=np.sum(((1-np.cos(np.outer(j*dt,omega)))@(power/omega**3))/j**2)
        return np.array([ans*8/(np.pi*dt),2*np.sum(power/omega**2)])
    pred,actual=(predict(3)-predict(2))/2
    assert abs(pred/actual-1)<.001
    return dict(n=n,dt=dt,record_force=pred,static_force=actual,ratio=pred/actual)
def waves():
    # One-particle dispersion and group-speed bound in units of lattice spacing / time
    k=np.random.default_rng(707).uniform(-np.pi,np.pi,(50000,3))
    omega=lambda k:2*np.linalg.norm(np.sin(k/2),axis=1)
    speed=np.linalg.norm(np.sin(k),axis=1)/omega(k)
    assert speed.max()<=1
    return dict(max_sample_speed=speed.max(),max_relative_dispersion_error=[
        max(abs(omega(s*k)/(s*np.linalg.norm(k,axis=1))-1)) for s in (.1,.05,.025)])
if __name__=='__main__':
    rows=[lattice(n) for n in (64,128,192)]
    assert abs(rows[-1]['ratios'][-1]-1)<.005
    print(json.dumps(dict(static=rows,dipole=record(),waves=waves()),indent=2))
