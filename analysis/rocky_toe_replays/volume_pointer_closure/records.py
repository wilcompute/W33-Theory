"""Operational rates. No negative probability is needed to measure the signed contrast."""
import numpy as np,json
def fidelity(A,B):
    return np.exp((np.linalg.slogdet(A)[1]+np.linalg.slogdet(B)[1])/2-np.linalg.slogdet((A+B)/2)[1])
def clocks(n):
    # t=1 to t=2, G=diag(exp(.6 x),exp(-.6 x)), x=t along a characteristic.
    d=1/n
    x=np.arange(n)*d+1
    def B(z):
        return np.array([np.diag([v*np.exp(.6*v),v*np.exp(-.6*v)]) for v in z])
    F=fidelity(B(x),B(x+d))
    # each link tests n*t independent copies; Poisson or fixed number
    count=n+np.arange(n)
    gain=-np.sum(count*np.log(F))
    poisson=np.sum(count*(1-F))
    # full null rate .25/t^2 + .09
    exact=.25*np.log(2)+.09*1.5
    return dict(n=n,clock=np.exp(gain)/np.sqrt(2),error=abs(gain-exact),
        poisson_error=abs(poisson-exact),bounded_copies=-np.log(F).sum(),cost=int(sum(count)))
def contrast():
    g=np.array([[1.2,.1,.05],[.1,1.4,-.12],[.05,-.12,1.1]])
    out=[]
    for X in (g,np.diag([1.,-1.,0.]),np.ones((3,3))-.5*np.eye(3)):
        A=np.linalg.solve(g,X)
        target=np.trace(A@A)-np.trace(A)**2
        def read(e):
            h=g+e*X
            D=lambda m:np.linalg.det(m).reshape(1,1)
            return 8*np.log(fidelity(D(g),D(h))/fidelity(g,h))/e**2
        observed=(read(.0002)+read(-.0002))/2
        assert abs(observed-target)<2e-6
        out.append([target,observed])
    return out
if __name__=='__main__':
    print(json.dumps(dict(contrast=contrast(),clocks=[clocks(n) for n in (16,64,256,1024)]),indent=2))
