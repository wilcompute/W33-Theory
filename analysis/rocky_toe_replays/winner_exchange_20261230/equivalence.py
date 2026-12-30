"""An alternative source readout and a conditional coupling test. No physical units."""
from contest import np,json,sphere,decode

def check(n):
    if n==5:
        G=1.25*np.eye(5)-.25
    else:
        X,_=sphere(n,1);G=X@X.T
    R=(1-G)/2
    w,M,V=decode(R)
    P=M/M.sum(1)[:,None]
    h=(P*R).sum(1)
    # Fresh self-test after a swap with a matched antipode.
    # At each failed reference event perform an independent echo.
    rows=[]
    for t in (.1,.4,.8):
        # Clifford self projector onto upper pair, incoming antipode onto lower
        E=np.diag([1.,1.,0,0]);I=np.eye(4)
        S=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
        U=np.sqrt(1-t)*np.eye(16)+1j*np.sqrt(t)*S
        rho=np.trace((U@np.kron(E/2,(I-E)/2)@U.conj().T).reshape(4,4,4,4),axis1=1,axis2=3)
        r=1-(E@rho).trace().real
        calibrated=M.sum(1)*h*r/(1.5*V)
        mu=np.arctan(r)
        eps=1e-5
        # Redshift the internal flip AMPLITUDE, a supplied coupling
        mass=lambda f:np.arcsin(np.sin(mu)*np.exp(f))
        red=(mass(eps)-mass(-eps))/(2*eps)
        omega=lambda k:np.arccos(np.cos(mu)*np.cos(k))
        inertia=.0001**2/(2*(omega(.0001)-omega(0)))
        assert max(abs(calibrated-r))<1e-10 and abs(red-inertia)<1e-6
        rows.append(dict(t=t,inertia=inertia,passive=red,active_density=calibrated.mean(),
                     density_error=max(abs(calibrated-r)),raw_min=min((1-2*h)*t),raw_max=max((1-2*h)*t)))
    return dict(n=n,rows=rows)
if __name__=='__main__':print(json.dumps([check(n) for n in (5,12,60,100)],indent=2))
