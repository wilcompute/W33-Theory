"""Two-site record experiment for arbitrary current arrays, plus sign-sensitive reference."""
import numpy as np,json
def record(j,h,t):
    # odd sector propagator for j(XX+YY) + h ZI, initial vector (1,i,1,i)/2
    r=np.sqrt(4*j*j+h*h)
    c=np.cos(t*r)
    s=t*np.sinc(t*r/np.pi)
    b=1j*c+(h-2j*j)*s
    d=c+(2*j+1j*h)*s
    return abs(1j-b*d)**2/4
def response(j):
    def c(t):return (record(j,1,t)-record(j,0,t))/(4*t**4)
    return (4*c(.001)-c(.002))/3
def signed(j,r=.25):return (response(j+r)-response(j-r))/(4*r)
if __name__=='__main__':
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    psi=np.kron([1,1],[1,1j])/2
    J=np.linspace(-1.5,1.5,31)
    err=[]
    for j in J:
        for h in (0,1,2):
            E,U=np.linalg.eigh(j*(np.kron(X,X)+np.kron(Y,Y))+h*np.kron(Z,np.eye(2)))
            t=.21
            v=U@(np.exp(-1j*t*E)*(U.conj().T@psi))
            err.append(abs(4*abs(np.linalg.det(v.reshape(2,2)))**2-record(j,h,t)))
    sign_error=max(abs(signed(J)-J))
    assert max(err)<1e-12 and sign_error<1e-6
    print(json.dumps(dict(unitary_error=max(err),reference_error=sign_error,blind=max(abs(response(J)-response(-J))))))
