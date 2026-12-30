"""Four anticommuting observables. Measure chord scaling by a two-outcome comparison."""
from dual import model,np,json
def probe():
    X,w,l,H,P=model(24,1)
    A=np.array([[0,1],[1,0]])
    B=np.array([[0,-1j],[1j,0]])
    C=np.diag([1,-1])
    G=np.array([np.kron(A,np.eye(2)),np.kron(B,np.eye(2)),np.kron(C,A),np.kron(C,B)])
    I=np.eye(4)
    Y=(I+np.einsum('nk,kij->nij',X,G))/2
    assert abs(Y@Y-Y).max()<1e-12
    i,j=w.E.T
    accept=np.einsum('nij,nji->n',Y[i]/2,Y[j]).real
    rate=1-accept
    z=2*np.arcsin(np.sqrt(rate))
    p=np.cos(2*np.arange(len(X)))
    def shift(t):return 2*np.arcsin(np.sqrt(rate*np.exp(t*(p[i]+p[j]))))
    err=max(abs((shift(1e-5)-shift(-1e-5))/2e-5-P@p))
    assert err<1e-8 and max(abs(l-z))<1.e-12
    return dict(edges=len(i),angle_error=max(abs(l-z)),slope_error=err,
        non_gauge_norm=np.linalg.norm(H@P@p))
if __name__=='__main__':print(json.dumps(probe(),indent=2))
