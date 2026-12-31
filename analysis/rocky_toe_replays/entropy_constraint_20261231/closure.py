"""Entropy Hamiltonian. A smooth on-shell obstruction and a closure test."""
from entropy import *
import numpy as np
from scipy.integrate import solve_ivp
def f(x):return (S(ratio(x))-S(flat))/slope(flat)
def fp(x):return slope(ratio(x))/slope(flat)
def fpp(x):return second(ratio(x))/slope(flat)
def test():
    # q=dx^2+exp(2u)(dy^2+dz^2), u=eps cos x. Mixed p=diag(a,b,b).
    eps=.002
    R=lambda u:4*u-6*(eps**2-u**2)
    sol=solve_ivp(lambda u,y:-3*y-2*f(R(u)),(-eps,eps),[.04],dense_output=True,
                  rtol=1e-12,atol=1e-14)
    assert sol.success
    out=[]
    completed=[]
    for n in [128,256,512]:
        x=2*pi*np.arange(n)/n
        u=eps*np.cos(x)
        v=np.exp(2*u)
        d=R(u)
        a=np.sqrt(sol.sol(u)[0])
        b=a/4-np.array(list(map(f,d)))/(2*a)
        derivative=lambda z:np.fft.ifft(1j*np.fft.fftfreq(n,1/n)*np.fft.fft(z)).real
        div=lambda t,w:derivative(t)+2*derivative(u)*(t-w)
        H=a*a/2-2*a*b-np.array(list(map(f,d)))
        M=div(a,b)
        L=np.array(list(map(fp,d)))
        def bracket(N):
            # {H[1],H[N]} curvature variation contracted with kinetic variation
            # Hessian on a radial scalar has mixed entries D2, u'D, u'D.
            V=lambda z:a*derivative(derivative(z))+2*b*derivative(u)*derivative(z)
            return 2*pi*np.mean(v*2*(V(N*L)-N*V(L)))
        direct=bracket(L)
        predicted=2*pi*np.mean(v*2*a*derivative(L)**2)
        assert max(abs(H))<1e-14 and max(abs(M))<1e-9 and min(L)>0
        assert abs(direct-predicted)<1e-9 and direct>.01
        out.append([n,float(max(abs(H))),float(max(abs(M))),float(direct),float(predicted)])
        # Hamiltonian -f(R-Q): both gradients acquire the same multiplier.
        # Test the direct antisymmetric variation off shell and for Q=R.
        sol2=solve_ivp(lambda u,y:-3*y-2*R(u),(-eps,eps),[.04],dense_output=True,rtol=1e-12,atol=1e-14)
        a=np.sqrt(sol2.sol(u)[0])
        for lab,Q in [('shell',d),('off',d+.003*np.sin(2*x))]:
            b=a/4-Q/(2*a)
            l=np.array(list(map(fp,d-Q)))
            V=lambda z:a*derivative(derivative(z))+2*b*derivative(u)*derivative(z)
            N=np.ones(n)
            M=np.cos(x)+.31*np.sin(x)
            direct=2*pi*np.mean(2*v*l*(N*V(M*l)-M*V(N*l)))
            pred=2*pi*np.mean(-2*v*l*l*div(a,b)*(N*derivative(M)-M*derivative(N)))
            assert abs(direct-pred)<1e-9
            if lab=='shell':assert max(abs(div(a,b)))<1e-9 and abs(direct)<1e-9
            completed.append([n,lab,float(direct),float(pred)])
    # General off-shell coefficient match in normal coordinates:
    # sum_i partial_i P^{ij} = b sum_i partial_i p^{ij}.
    # Mixed partial equality forces gradient of b in the 6 momentum directions zero.
    E=[]
    for i in range(6):
        for j in range(i+1,6):
            E.extend(np.eye(6,dtype=int)[[i,j]])
    assert np.linalg.matrix_rank(E)==6
    # Nonunique matter on same regular branch, h_Q=-h_R, h_X*h_Y=h_Q^2
    X,Y,Z,B=s.symbols('X Y Z B',positive=True)
    U=s.Function('U')
    alt=B*(s.sqrt((1+2*X/B)*(1+2*Y/B))-1)
    for matter in [X+Y,alt]:
        h=U(Z+matter)
        assert s.simplify(h.diff(X)*h.diff(Y)-h.diff(Z)**2)==0
    return dict(on_shell=out,completed=completed,
                possible_matter=['canonical','square-root'],mixed_derivative_rank=6)
if __name__=='__main__':print(test())
