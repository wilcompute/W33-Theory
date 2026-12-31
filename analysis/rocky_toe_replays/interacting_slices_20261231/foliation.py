"""Quadratic tensor and scalar tests of the preferred-clock alternative."""
import sympy as s
def test():
    # N=1 imposed by timelike unit clock T=t. g=e^(2z) I, shift = grad B.
    z,b,k,lam,mu=s.symbols('zdot B k lambda mu',real=True)
    K=s.diag(z,z,z+k**2*b)
    kinetic=s.expand(s.trace(K*K)-lam*s.trace(K)**2)
    assert s.expand(kinetic.subs(lam,1)+6*z**2+4*k**2*z*b)==0
    shift=s.solve(kinetic.diff(b),b)[0]
    reduced=s.factor(kinetic.subs(b,shift))
    assert s.simplify(reduced-2*z*z*(1-3*lam)/(1-lam))==0
    # sqrt(g)R=e^z(-4 Lap z-2 grad z^2), integration by parts leaves +2 grad z^2.
    sound=s.factor(-2/(reduced/z**2))
    assert s.simplify(sound-(1-lam)/(3*lam-1))==0
    # h is a symmetric TT perturbation along z; linear Cotton = curl(-Lap h/2).
    a,d=s.symbols('plus cross',real=True)
    h=s.Matrix([[a,d,0],[d,-a,0],[0,0,0]])
    C=s.I*k**3*s.Matrix([[0,-1,0],[1,0,0],[0,0,0]])*h/2
    assert C==C.T and s.simplify(s.trace(C.conjugate().T*C)-k**6*s.trace(h*h)/4)==0
    # Alternative with dynamical lapse N=exp(n), no unit-gradient multiplier.
    eta,n,u,t,L=s.symbols('eta n u t L',real=True)
    pot=2*u**2+4*n*u+eta*n**2
    g=s.factor(pot.subs(n,s.solve(pot.diff(n),n)[0]))
    c2=s.factor(-g/u**2/(reduced/z**2))
    assert s.simplify(c2-(lam-1)/(3*lam-1)*(2/eta-1))==0
    # Jeffreys divergence, Poisson means L and L exp(t).
    J=L*(s.exp(t)-1)*t
    assert J.diff(t,2).subs(t,0)==2*L
    # Static potential after eliminating spatial conformal perturbation.
    static=pot.subs(u,-n)
    assert s.simplify(static-(eta-2)*n**2)==0
    same_speed=s.solve(c2-1,eta)[0]
    assert s.simplify(same_speed-(lam-1)/(2*lam-1))==0
    return dict(dynamic_c2=str(c2),same_speed_eta=str(same_speed),kinetic=str(kinetic),after_shift=str(reduced),scalar_c2=str(sound),
                unit_lambda_shift_equation=str(kinetic.diff(b).subs(lam,1)),tensor_omega2='k^2+mu*k^6')
if __name__=='__main__':print(test())
