"""Quadratic kicked vacuum + leading self-energy for the compact gauge clock."""
import numpy as np

def moments(n, dt):
    a=4*np.sin(np.pi*np.arange(n)/n)**2
    x,y,z=a[:,None,None],a[None,:,None],a[None,None,:]
    m=1+x*x; L=x+y+z+x**3; w2=m*L
    f=np.zeros_like(w2)
    select=w2>0
    f[select]=.5/np.sqrt(w2[select]*(1-dt*dt*w2[select]/4))
    C12=f*(m*x+y); C23=f*m*(y+z)
    return np.array([C12.mean(), C23.mean(), (x*x*C12).mean()])

def test_one_oscillator():
    # The stable symplectic map's covariance C=(B J + J^T B^T)/(-4sin(theta))
    # can be computed from the off-diagonal elements, with det(C)=1/4.
    W,N,dt=3.2,2.3,.08
    K=W*W/N; s=dt*W*np.sqrt(1-dt*dt*W*W/4)
    U=np.array([[1-dt*dt*W*W,dt*N],[-dt*K,1]])
    C=np.array([[dt*N,dt*dt*W*W/2],[dt*dt*W*W/2,dt*K]])/(2*s)
    assert np.allclose(U@C@U.T,C) and np.isclose(np.linalg.det(C),.25)
    assert np.isclose(C[0,0],N/(2*W*np.sqrt(1-dt*dt*W*W/4)))

if __name__=='__main__':
    test_one_oscillator()
    dt=1/260
    for n in (12,20,32,48,64,96,128,192):
        a,b,q=moments(n,dt)
        ac,bc,qc=moments(n,0)
        # For p along y, A_x probes F12; A_z probes F23. 
        print(f'{n:3} {a:.12f} {b:.12f} {q:.12f}  split/g²={(b-a)/4:.12f}  improved split/g⁴={(b*b-a*a)/4:.12f} cont={(bc-ac)/4:.12f}')
