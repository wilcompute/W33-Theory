"""Derive the stationary flat-slice radial vacuum flow, check full Ricci and carry transport."""
import sympy as s
import numpy as np
def test():
    t,r,h,p=s.symbols('t r h p',positive=True)
    u=s.Function('u')(r)
    x=[t,r,h,p]
    g=s.Matrix([[u*u-1,u,0,0],[u,1,0,0],[0,0,r*r,0],[0,0,0,r*r*s.sin(h)**2]])
    a=g.inv().applyfunc(s.simplify)
    I=range(4)
    C=[[[s.simplify(sum(a[i,k]*(g[k,j].diff(x[l])+g[k,l].diff(x[j])-g[l,j].diff(x[k])) for k in I)/2) for l in I] for j in I] for i in I]
    R=s.Matrix(4,4,lambda i,j:s.simplify(sum(C[k][i][j].diff(x[k])-C[k][i][k].diff(x[j])+sum(C[k][l][k]*C[l][i][j]-C[k][l][j]*C[l][i][k] for l in I) for k in I)))
    # Constraint from trace and norm of the normal strain.
    strain=s.diag(u.diff(r),u/r,u/r)
    H=s.trace(strain)**2-s.trace(strain**2)
    assert s.simplify(H-2*(r*u**2).diff(r)/r**2)==0
    assert s.simplify(R[2,2]-(r*u**2).diff(r))==0
    M=s.symbols('M',positive=True)
    for sign in [-1,1]:
        v=sign*s.sqrt(2*M/r)
        assert R.applyfunc(lambda f:s.simplify(f.subs(u,v).doit()))==s.zeros(4)
        assert s.simplify(g.det().subs(u,v)+r**4*s.sin(h)**2)==0
    # Distinguish the solution from flat spacetime.
    i,j,k,l=2,3,2,3
    K=C[i][l][j].diff(x[k])-C[i][k][j].diff(x[l])+sum(C[i][k][z]*C[z][l][j]-C[i][l][z]*C[z][k][j] for z in I)
    assert s.simplify(K-u**2*s.sin(h)**2)==0
    rng=np.random.default_rng(12)
    carry=[]
    for shift in [.3,1.,np.sqrt(2),3.1]:
        T=np.cumsum(rng.choice([-1,0,1],20000))
        X=np.floor(-shift*T+.5)
        assert np.max(abs(X+shift*T))<=.500001
        carry.append([shift,float(np.max(abs(X+shift*T)))])
    return dict(radial_constraint=str(s.factor(H)),angular_Ricci=str(R[2,2]),tidal=str(s.simplify(K)),carry=carry)
if __name__=='__main__':print(test())
