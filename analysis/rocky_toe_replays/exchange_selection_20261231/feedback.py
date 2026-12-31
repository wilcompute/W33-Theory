"""Leakage, free-energy response and a two-polarization kinetic test."""
import sympy as s,numpy as np,json
def run():
    six=s.Matrix([10,4,48,10])/72
    eight=s.Matrix([11,4,46,11])/72
    E=s.Matrix([0,3,3,6])
    def cumulants(p):
        mu=p.dot(E)
        return [mu]+[p.dot(E.applyfunc(lambda e:(e-mu)**n)) for n in (2,3)]
    a,b=map(cumulants,(six,eight))
    assert b[1]-a[1]==s.Rational(1,4) and b[0]==a[0]
    # Hessian of bare stiffness minus thermal fluctuation at beta*g^2=1.
    K=(a[1]+b[1])/15
    stiffness=[s.simplify(K-2*t[1]/15) for t in (a,b)]
    assert stiffness==[s.Rational(1,60),-s.Rational(1,60)]
    S=s.diag(0,0,0,0,0,0,s.Rational(1,2),s.Rational(1,2))
    assert S.rank()==2 and 2*S*S==S
    # Fixed propagation direction z and orthonormal trace-free basis.
    I=np.eye(3)
    B=np.array([(np.outer(x,y)+np.outer(y,x))/np.sqrt(2) for x,y in [(I[0],I[1]),(I[0],I[2]),(I[1],I[2])]]+[np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)])
    A=B@I[2]
    lam=np.linalg.eigvalsh(A@A.T)
    assert np.allclose(lam,[0,0,.5,.5,2/3])
    # Minimization at finite strain in a transverse polarization.
    from scipy.optimize import minimize_scalar
    from scipy.spatial.transform import Rotation
    R=Rotation.create_group('I')
    v=R.as_rotvec()
    U=v[np.isclose(np.linalg.norm(v,axis=1),2*np.pi/3)]/(2*np.pi/3)
    P=R.apply(np.array([1.,1.,0])/np.sqrt(2))
    outcomes=[]
    for p in (six,eight):
        def free(h):
            def avg(N):
                x=np.einsum('ai,ij,aj->a',N,B[3],N)
                return np.log(np.exp(-h*np.outer(x,np.array(E,float).ravel()))@np.array(p,float)).mean()
            return float(K)*h*h/2-(128*avg(P)+117*avg(U))/245
        m=minimize_scalar(free,bounds=(0,5),method='bounded')
        gain=lambda h:float(K)-2*free(h)/(h*h)
        grid=np.linspace(.001,30,601)
        j=np.argmax(list(map(gain,grid)))
        assert 0<j<len(grid)-1
        r=minimize_scalar(lambda h:-gain(h),bounds=(grid[j-1],grid[j+1]),method='bounded')
        outcomes.append(dict(h=float(m.x),free=float(m.fun),coexistence=-float(r.fun),jump=float(r.x)))
    return dict(cumulants=[list(map(str,z)) for z in [a,b]],bare=str(K),
                hessians=list(map(str,stiffness)),penalty=lam.tolist(),finite=outcomes)
if __name__=='__main__':print(json.dumps(run(),indent=2))
