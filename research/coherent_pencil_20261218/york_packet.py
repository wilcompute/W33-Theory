"""Conformal Einstein-Maxwell constraints with free-space kernels. Dimensionless packet data."""
import numpy as np,json
from scipy.signal import fftconvolve
def solve(n,L,G=.001):
    h=L/n
    def grid(m):return np.array(np.meshgrid(*([h*np.arange(-m,m+1)]*3),indexing='ij'))
    x,y,z=grid(n);r=x*x+y*y+z*z
    rho=16/(1+r)**4
    j=16*np.array([2*(y-x*z),-2*(x+y*z),x*x+y*y-z*z-1])/(1+r)**5
    assert np.allclose((j*j).sum(0),rho*rho)
    k=grid(2*n);R=np.sqrt((k*k).sum(0));center=R==0;R[center]=1
    k/=R
    # cell-average inverse radius of a cube, angular average by permutation symmetry
    I=1/R;I[center]=(6*np.log((1+np.sqrt(3))/np.sqrt(2))-np.pi/2)/h
    def conv(f,g):return fftconvolve(f,g,mode='valid')*h**3
    W=[]
    for a in range(3):
        s=0
        for b in range(3):
            K=k[a]*k[b]
            if a==b:K[center]=1/3;K+=7
            s=s+conv(j[b],I*K)
        W.append(-G*s/4)
    d=np.array([np.gradient(w,h,edge_order=2) for w in W])
    A=d+d.swapaxes(0,1)-2/3*np.einsum('ii...->...',d)*np.eye(3)[:,:,None,None,None]
    A2=(A*A).sum((0,1))
    div=np.array([sum(np.gradient(A[a,b],h,axis=b) for b in range(3)) for a in range(3)])
    core=r<4
    mom=np.linalg.norm((div-8*np.pi*G*j)[:,core])/np.linalg.norm((8*np.pi*G*j)[:,core])
    psi=np.ones_like(r)
    for it in range(40):
        src=G/2*rho*psi**-3+A2*psi**-7/(32*np.pi)
        nxt=1+conv(src,I);err=abs(nxt-psi).max();psi=nxt
        if err<1.e-12:break
    assert err<1e-10 and psi.min()>1
    return dict(n=n,L=L,h=h,psi_center=psi[n,n,n],mass=2*src.sum()*h**3/G,
        fixed_point_error=err,momentum_relative=mom,iterations=it+1)
if __name__=='__main__':
    rows=[solve(n,L) for n,L in [(10,4),(16,4),(24,4),(30,5)]]
    assert rows[2]['momentum_relative']<rows[0]['momentum_relative']
    print(json.dumps(rows,indent=2))