"""Bateman packet with center weak gravity diagnostic, for a fixed matched wall."""
import sympy as s,json,numpy as np
from scipy.integrate import quad
def run():
    x,y,z,t=s.symbols('x y z t',real=True)
    xyz=(x,y,z);r2=x*x+y*y+z*z
    D=r2-(t-s.I)**2
    a=(r2-t*t-1+2*s.I*z)/D;b=2*(x-s.I*y)/D
    def grad(q):return s.Matrix([q.diff(j) for j in xyz])
    F=grad(a).cross(grad(b)).applyfunc(s.cancel)
    assert s.cancel(F.dot(F))==0
    assert s.cancel(sum(F[i].diff(j) for i,j in enumerate(xyz)))==0
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        assert s.cancel(s.I*F[i].diff(t)-F[k].diff(xyz[j])+F[j].diff(xyz[k]))==0
    U=F.subs(t,0)
    assert s.cancel(U.dot(U.conjugate())/2-16/(1+r2)**4)==0
    # Normalize f integral with N=1
    weight=lambda y:np.exp(-np.tanh(y)**2)/np.cosh(y)**4
    N=2*quad(weight,0,25)[0]
    E=quad(lambda r:64*np.pi*r*r/(1+r*r)**4,0,np.inf)[0]
    assert np.isclose(E,2*np.pi**2)
    # linearized maximal Hamiltonian constraint: delta psi = G/2 integral rho/|x-x'|
    psi=quad(lambda r:32*np.pi*r/(1+r*r)**4,0,np.inf)[0]
    assert np.isclose(psi,16*np.pi/3)
    rows=[]
    for L in [1,2,3]:
        n=2*quad(weight,0,L)[0]
        rows.append(dict(L=L,energy=E*n,tail=1-n/N,peak_proper=16/weight(L)))
    return dict(E4=E,weighted_E=E*N,psi_per_G4=psi,regulators=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))