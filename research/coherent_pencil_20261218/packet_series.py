"""Axisymmetric nonlinear Hamiltonian constraint on the compactified half-line."""
import sympy as s,numpy as np,json
from numpy.polynomial.legendre import leggauss,legvander
def solve(N,J,G=.001):
    # t=r/(1+r), ascending Chebyshev points
    u=np.arange(N+1);t=(1-np.cos(np.pi*u/N))/2
    w=(-1.)**u;w[[0,-1]]*=.5
    D=w[None,:]/w[:,None]/(t[:,None]-t[None,:]+np.eye(N+1))
    D-=np.diag(D.sum(1))
    assert np.allclose(D@t,1)
    r=t[1:-1]/(1-t[1:-1])
    z,weights=leggauss(2*J+4)
    L=legvander(z,2*J)[:,::2]
    V=weights[:,None]*L*(4*np.arange(J+1)+1)/2
    R=s.Symbol('r')
    coefs=[s.sympify(x,locals={'r':R}) for x in json.load(open('york_exact.json'))['coefs']]
    fn=s.lambdify(R,coefs+[x.diff(R) for x in coefs],'mpmath')
    import mpmath as mp
    with mp.workdps(40):
        a,b,c,da,db,dc=np.array([fn(mp.mpf(x)) for x in r],float).T
    A2=np.empty((N-1,len(z)))
    ez=np.eye(3)[2]
    for i,mu in enumerate(z):
        n=np.array([np.sqrt(1-mu*mu),0,mu]);cross=np.cross(ez,n)
        grad=(da[:,None]*ez+(db*r*r*mu)[:,None]*n+(dc*r)[:,None]*cross)[:,:,None]*n
        grad+=(b*r)[:,None,None]*(np.outer(n,ez)+mu*np.eye(3))
        # c times the constant antisymmetric derivative drops out
        A=grad+grad.transpose(0,2,1)-2/3*grad.trace(axis1=1,axis2=2)[:,None,None]*np.eye(3)
        A2[:,i]=(8*np.pi*G)**2*(A*A).sum((1,2))
    op=(t*(1-t))[:,None]**2@(np.ones((1,N+1)))
    op=op*(D@D)+(2*t*(1-t)**2)[:,None]*D
    inverses=[]
    for l in range(0,2*J+1,2):
        M=op-l*(l+1)*np.eye(N+1)
        M[0]=D[0] if l==0 else np.eye(N+1)[0]
        M[-1]=np.eye(N+1)[-1]
        inverses.append(np.linalg.solve(M,np.eye(N+1)[:,1:-1]))
    psi=np.ones_like(A2)
    for step in range(40):
        rhs=-r[:,None]**2*(2*np.pi*G*16/(1+r[:,None]**2)**4*psi**-3+A2/8*psi**-7)
        coeff=np.einsum('lij,jl->il',inverses,rhs@V)
        new=1+coeff[1:-1]@L.T
        err=float(abs(new-psi).max());psi=new
        if err<2e-14:break
    assert err<1e-11
    dot=float(D[-1]@coeff[:,0])
    return dict(N=N,lmax=2*J,psi_center=float(1+coeff[0,0]),mass=-2*dot/G,
        psi_unit_x=float(1+coeff[N//2]@legvander([0.],2*J)[0,::2]),
        steps=step+1,error=err)
if __name__=='__main__':
    rows=[solve(n,j) for n,j in [(32,2),(48,4),(80,6),(120,8)]]
    assert abs(rows[-1]['mass']-rows[-2]['mass'])<1e-5
    print(json.dumps(rows,indent=2))