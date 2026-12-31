"""3D momentarily static conformal data, free-space FFT with softened Newton kernel."""
import numpy as np,json
from scipy.fft import rfftn,irfftn

def run(n,G=.7):
    h=12/n
    x=(np.arange(n)-(n-1)/2)*h
    a=np.minimum(np.arange(2*n),2*n-np.arange(2*n))*h
    r2=a[:,None,None]**2+a[None,:,None]**2+a[None,None,:]**2
    kernel=rfftn(G/(2*np.sqrt(r2+(h/3)**2)))
    def K(x):
        return irfftn(rfftn(x,s=r2.shape)*kernel,s=r2.shape)[:n,:n,:n]
    X,Y,Z=np.meshgrid(x,x,x,indexing='ij')
    def cloud(z):
        a=np.exp(-((X-z)**2+1.1*Y**2+1.4*Z**2))
        return a/a.sum()
    def solve(e):
        psi=np.ones_like(e)
        for _ in range(40):
            new=1+K(e/psi)
            if np.max(abs(new-psi))<2e-13:break
            psi=new
        assert np.max(abs(psi-1-K(e/psi)))<1e-11
        return (e/psi).sum(),psi
    L=cloud(-1.7);R=cloud(1.7)
    e=.3*L+.25*R
    M,psi=solve(e)
    u=e/psi
    alpha=np.ones_like(e)
    for _ in range(30):alpha=(1-K(u*alpha))/psi
    assert max(abs((alpha*psi+K(u*alpha)-1).ravel()))<1e-11
    # Mixed displacement and rest energy probes
    d=1e-4
    charge=(solve(e+d*R)[0]-solve(e-d*R)[0])/(2*d)
    vel=(cloud(1.7+d)-cloud(1.7-d))/(2*d)
    force=-(solve(.3*L+.25*cloud(1.7+d))[0]-solve(.3*L+.25*cloud(1.7-d))[0])/(2*d)
    assert abs(charge-(alpha*R).sum())<1e-8
    assert abs(force+.25*(alpha*vel).sum())<1e-8
    return dict(n=n,ADM=M,binding=M-solve(.3*L)[0]-solve(.25*R)[0],force=force,
                clock=(alpha*R).sum(),response=charge,force_error=abs(force+.25*(alpha*vel).sum()))
if __name__=='__main__':print(json.dumps([run(n) for n in (16,24,32,48)],indent=2))
