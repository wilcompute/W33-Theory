"""Numerical cross-check against Pass 13164 and redshift fit sensitivity."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from toe_pass13164_grains import grid,solve

def volume():
    n=10
    x,y,z=2*np.pi*np.indices((n,)*3)/n
    rho=1+.85*np.cos(x)*np.cos(y)
    G=.03
    k2=(grid(n)**2).sum(0)
    for W in (np.zeros_like(x),.31*(1+.9*np.sin(z))):
        for V in (.5,1.,2.):
            def state(v):
                K,p,err=solve(rho,V=v,G=G,W=W)
                assert err<1e-8 and p.min()>0
                return 2*K/3,p
            L,p=state(V)
            grad=(p*np.fft.ifftn(k2*np.fft.fftn(p)).real).mean()
            balance=L*V+8*grad-(W*p**-6+16*np.pi*G*rho).mean()
            assert abs(balance)<1e-8
            # Dense independent Fourier matrix on a small grid.
            eye=np.eye(n)
            lap=np.fft.ifft((2*np.pi*np.fft.fftfreq(n,1/n))**2*np.fft.fft(eye)).real
            op=8*(np.kron(lap,np.eye(n*n))+np.kron(eye,np.kron(lap,eye))+np.kron(np.eye(n*n),lap))
            op+=np.diag((7*W*p**-8+5*L*p**4+16*np.pi*G*rho/p**2).ravel())
            b=(p**5).ravel()
            D=b@np.linalg.solve(op,b)/b.size
            elasticity=V/(6*L*D)
            h=.0001
            fd=(state(V*(1-h))[0]-state(V*(1+h))[0])/(2*h*L)
            assert abs(fd-elasticity)<1e-6
            print('V, mean W, elasticity, FD error, balance error',V,round(W.mean(),3),round(elasticity,8),'%.2g'%abs(fd-elasticity),'%.2g'%abs(balance))

def age():
    z=np.array([.503,.825,1.047,1.276])
    a=np.array([1.99,2.2,2.571,2.71])
    s=np.array([.0855,.105,.112,.136])
    H=np.sqrt(.315*(1+z)**3+.685)
    def score(p,omit=-1):
        w=(np.arange(4)!=omit)/s**2
        f=H**p
        A=(w*f@a)/(w*f@f)
        return ((a-A*f)/s)**2
    for p in [0,.5,1]:
        print('power, chi2, held-out squared standardized error',p,score(p).sum(),sum(score(p,i)[i] for i in range(4)))
    fit=minimize_scalar(lambda p:score(p).sum(),bounds=(-2,3),method='bounded')
    print('free power, chi2',fit.x,fit.fun)

if __name__=='__main__':
    volume()
    age()
