"""Independent site-basis validation of the rank-one momentum reduction."""
import numpy as np,json
def check(n):
    E=np.eye(n);A=np.zeros((n*n,n*n));B=A.copy()
    for j in range(n):
        d=(E[j]-E[(j+1)%n])/np.sqrt(2)
        P=np.outer(d,d)
        A+=np.kron(P,E)+np.kron(E,P)
        B+=np.kron(P,P)
    error=0.
    F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    for m in range(n):
        q=np.arange(n)*2*np.pi/n;k=q[m]
        V=np.column_stack([np.kron(F[:,j],F[:,(m-j)%n]) for j in range(n)])
        v=(1-np.exp(1j*q))*(1-np.exp(1j*(k-q)))/(2*np.sqrt(n))
        T=np.diag(2-np.cos(q)-np.cos(k-q))
        for g in (0,1,1.9,2):
            R=T-g*np.outer(v,v.conj())
            error=max(error,float(np.linalg.norm((A-g*B)@V-V@R)))
            u=V@np.ones(n)/np.sqrt(n)
            assert np.allclose(u.reshape(n,n),np.diag(F[:,m]))
    assert error<1e-11
    return error
if __name__=='__main__':print(json.dumps({n:check(n) for n in range(3,13)},indent=2))
