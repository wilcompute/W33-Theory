"""Minimize the record Dirichlet form over winding representatives on the active two-torus."""
import numpy as np
def harmonic(K,w):
    n=len(K)
    def grad(x):return np.stack([np.roll(x,-1,i)-x for i in range(2)],-1)
    def star(x):return sum(np.roll(x[...,i],1,i)-x[...,i] for i in range(2))
    def flux(d):return np.einsum('...ij,...j->...i',K[...,:2,:2],d)
    p=4*np.sin(np.pi*np.arange(n)/n)**2
    lap=p[:,None]+p[None,:]
    lap[0,0]=1
    theta=np.broadcast_to(w,K.shape[:-1]).copy()
    for k in range(60):
        r=star(flux(theta[...,:2]))
        if abs(r).max()<1.e-13:break
        theta[...,:2]-=grad(np.fft.ifft2(np.fft.fft2(r)/lap).real)
    assert abs(r).max()<1.e-12 and np.allclose(theta.mean((0,1)),w)
    return theta
