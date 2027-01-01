import numpy as np
from scipy.integrate import solve_ivp
def pulse(x,q):
    # time in units of width. q signed dimensionless coefficient of sech^2.
    T=19.
    def eq(t,z):return [z[1],-(x*x+q/np.cosh(t)**2)*z[0]]
    sol=solve_ivp(eq,(-T,T),[1+0j,-1j*x],method='DOP853',rtol=2e-11,atol=1e-12)
    assert sol.success
    y,v=sol.y[:,-1]
    n=abs((y+v/(1j*x))/2)**2
    exact=abs(np.cos(np.pi*np.sqrt(.25+q+0j))/np.sinh(np.pi*x))**2
    assert abs(n-exact)<1e-8
    assert abs(abs((y-v/(1j*x))/2)**2-n-1)<1e-8
    return float(n)
def seq(b,s,k):
    c,d=np.cos(k),np.sin(k)
    R=np.array([[c,d],[-d,c]])
    A=np.eye(2)
    for x in np.diff(b):
        A=R@np.array([[1.,0],[-s*k*k*x,1.]])@A
    return (np.sum(A*A)-2)/4
def test():
    rng=np.random.default_rng(715)
    e=0
    for _ in range(80):
        b=rng.uniform(-1,1,20)
        k=rng.uniform(.2,.95)
        a=seq(b,1,k);r=seq(b[::-1],-1,k)
        e=max(e,abs(a-r)/(1+a))
    assert e<1e-10
    return dict(wall=[[x,q,pulse(x,q),pulse(x,-q)] for x,q in [(1,.5),(2,2),(2.5,2),(3,6)]],
                reverse_error=e)
if __name__=='__main__':print(test())
