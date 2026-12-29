"""Exact source algebra, followed by a two-oscillator Ramsey control."""
import sympy as s
import numpy as np,json
def exact():
    a,b,c,d,e,f,x,k=s.symbols('a b c d e f x k')
    v=[a,b,c,d,e,f]
    S=s.Matrix([[a,b,c,x*a],[b,d,f,x*b],[c,f,e,x*c],[x*a,x*b,x*c,x*x*a]])
    assert S*s.Matrix([-x,0,0,1])==s.zeros(4,1)
    M=s.diag(-1,1,1,1)*S
    general=(M*M).trace()-k*M.trace()**2
    assert s.solve(general.subs({x:1,d:1,e:1,f:0}),k)==[s.Rational(1,2)]
    N=s.expand(general.subs(k,s.Rational(1,2)))
    z=1-x*x
    tt=(d-e)**2/2+2*f*f
    residual=a*(d+e)-2*(b*b+c*c)+z*a*a/2
    assert s.expand(N-tt-z*residual)==0
    Q=s.hessian(N,v)/2
    static=Q.subs(x,0)
    pole=Q.subs(x,1)
    beams=s.Matrix([[1,1],[1,-1],[0,0],[1,1],[0,0],[0,0]])
    pair=beams.T*static*beams
    assert pair==s.Matrix([[0,4],[4,0]])
    assert pole.rank()==2 and (static-pole).rank()==4
    # In the physical transverse plane a rotated shear winds twice.
    phi=s.symbols('phi',real=True)
    R=s.Matrix([[s.cos(phi),-s.sin(phi)],[s.sin(phi),s.cos(phi)]])
    P=R*s.diag(1,-1)*R.T
    assert s.trigsimp(P[0,0]-s.cos(2*phi))==s.trigsimp(P[0,1]-s.sin(2*phi))==0
    return dict(static_eigenvalues={str(x):int(m) for x,m in static.eigenvals().items()},
        residue_rank=pole.rank(),missing_rank=(static-pole).rank(),beams=np.array(pair).astype(int).tolist(),
        decomposition=str(s.factor(Q.det())))
def ramsey():
    # Static source. Two unit-frequency modes with coupling vector y, plus scalar -C/2.
    # e^(-iHt) in the vacuum. Recover the full form by an initial phase slope and visibility.
    def read(v):
        a,b,c,d,e,f=v
        y=np.array([(d-e)/np.sqrt(2),np.sqrt(2)*f])
        C=a*(d+e)-2*(b*b+c*c)+a*a/2
        # Numerically diagonalize each truncated forced oscillator.
        X=np.diag(np.sqrt(np.arange(1,20)/2),1)
        t=np.array([-.0001,.0001,.81])
        A=np.exp(1j*t*C/2)
        for r in y:
            E,U=np.linalg.eigh(np.diag(np.arange(20))-r*(X+X.T))
            A*=np.exp(-1j*np.outer(t,E))@(U[0]**2)
        power=-2*np.log(abs(A[-1]))/(1-np.cos(t[-1]))
        return np.array([power,power+2*np.angle(A[1]/A[0])/(t[1]-t[0])])
    h=np.eye(6)*.2
    Q=np.array([[(read(u+v)-read(u-v))/.16 for v in h] for u in h])
    target=np.diag([1.,-2,-2,1.,1.,2.])-np.outer([-1.,0,0,1.,1.,0],[-1.,0,0,1.,1.,0])/2
    err=np.max(abs(Q[:,:,1]-target))
    assert err<1.e-7
    return dict(peak_error=err,visibility_rank=int(np.linalg.matrix_rank(Q[:,:,0],tol=1e-9)),
                combined=Q[:,:,1].tolist())
if __name__=='__main__':print(json.dumps(dict(exact=exact(),ramsey=ramsey()),indent=2))
