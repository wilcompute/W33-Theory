"""A microscopic cubic on level four and its H27 orbit, tested at several moduli."""
import numpy as np,json,itertools
from level_twelve import X,Z
def waves(N,t,x,y):
    a=np.arange(N)
    return sum(np.exp(1j*np.pi*N*t*(m+y[:,None])**2+2j*np.pi*N*(m+y[:,None]/2)*x[:,None])
               for m in [i+a/N for i in range(-7,8)])*(2*N*t.imag)**.25
def run():
    n=np.arange(12);z=np.zeros(12);z[[1,5,7,11]]=[1,-1,-1,1];z/=2
    S=np.exp(2j*np.pi*np.outer(n,n)/12)/np.sqrt(12)
    T=np.diag(np.exp(1j*np.pi*n*n/12))
    assert np.allclose(S@z,z) and np.allclose(T@z,np.exp(1j*np.pi/12)*z)
    assert np.linalg.matrix_rank(np.vstack([S-np.eye(12),T-np.exp(1j*np.pi/12)*np.eye(12)]))==11
    orbit=np.array([np.linalg.matrix_power(X(12),4*i)@np.linalg.matrix_power(Z(12),4*j)@z
        for i,j in itertools.product(range(3),repeat=2)]).T
    P=orbit@orbit.conj().T/3
    assert np.allclose(P@P,P) and np.isclose(np.trace(P),3)
    assert np.allclose(abs(orbit.conj().T@orbit)**2,.25+.75*np.eye(9))
    p=np.array([(i/4,j/4) for i,j in itertools.product(range(4),repeat=2) if i%2 or j%2])
    b=np.array([(np.eye(4)[r]+(-1)**s*np.eye(4)[r+2])/np.sqrt(2) for r,s in itertools.product(range(2),repeat=2)])
    q=np.arange(48)/48;x,y=np.meshgrid(q,q);x=x.ravel();y=y.ravel()
    rows=[]
    for t in [1j,.5+np.sqrt(.75)*1j,.31+1.37j,2j]:
        V=waves(12,t,x,y);A=waves(4,t,x,y)@b.T
        g=A[:,:3].prod(1)
        f=V@z;scale=np.vdot(f,g)/np.vdot(f,f)
        err=np.linalg.norm(g-scale*f)/np.linalg.norm(g)
        van=max(abs(waves(12,t,*p.T)@z))
        assert max(err,van)<1e-11
        # Primitive pins and the unmarked average
        pins=waves(12,t,*p.T)
        assert np.linalg.matrix_rank(pins,tol=1e-9)==11
        K=pins.conj().T@pins/len(p)
        # density of the triplet selected by magnetic translation of the cubic
        density=abs(V@orbit)**2
        rho=density.mean(1)
        H=V.conj().T@(rho[:,None]*V)/len(V)
        odd=float(np.trace(H@P).real/3)
        vals=np.linalg.eigvalsh(H)
        assert np.linalg.norm(H@P-odd*P)<1.e-10
        rows.append(dict(tau=str(t),cubic_error=err,zero_error=float(van),scale=[scale.real,scale.imag],
          pin_spectrum=np.linalg.eigvalsh(K).tolist(),density_spectrum=vals[::3].tolist(),selected=odd,
          attraction_gap=odd-vals[-4]))
    return dict(sic_rank=int(np.linalg.matrix_rank(orbit)),results=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))