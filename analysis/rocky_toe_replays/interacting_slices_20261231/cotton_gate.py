"""Smooth on-shell Cotton bracket and TT frequency check."""
import numpy as np
import sympy as sp

def test():
    # ADM sign h=Q-R+delta C^2 in canonically shifted variables.
    s=.7
    rows=[]
    for n in [64,128,256]:
        k=np.fft.fftfreq(n,1/n)
        x=np.arange(n)*2*np.pi/n
        dx=lambda f:np.fft.ifft(1j*k*np.fft.fft(f)).real
        integ=lambda f:float(2*np.pi*f.mean())
        for e in [.01,.001,.0001]:
            u=e*np.cos(x)
            t=-e*np.sin(x)
            a=1+s*u
            delta=.6
            C=-(-t-2*t**3)
            R=-2*t*t
            b=(a*a/2+s*s/2-R+delta*2*C*C)/(2*a)
            assert max(abs(a*a/2-2*a*b+s*s/2-R+delta*2*C*C))<1e-12
            assert max(abs(dx(a)-t*s))<1e-12
            def variation(M):
                # l,v,u variations under the kinetic term.
                l=M*(a/2-b); v=-M*a/2; du=M*s/2
                dt=dx(du)-l*t
                dt1=dx(dt)-l*dx(t)
                dt2=dx(dt1)-l*dx(dx(t))
                dC=-(dt2+t*dx(dx(v))+3*dx(v)*dx(t)-6*t*t*dt)
                return (l+2*v)*2*C*C+4*C*dC
            M=np.cos(x)
            raw=delta*integ(variation(M)-M*variation(np.ones(n)))
            # Independent nonlinear functional using proper-distance derivatives.
            def energy(N,M,z):
                l=z*M*(a/2-b);v=-z*M*a/2;U=u+z*M*s/2
                D=lambda y:np.exp(-l)*dx(y)
                T=D(U);W=D(v)
                q=D(D(T))+T*D(W)+3*W*D(T)+2*W*W*T-2*T**3
                return integ(N*2*np.exp(l+2*v)*q*q)
            def J(z):return delta*(energy(1,M,z)-energy(M,1,z))
            fd=(J(1e-5)-J(-1e-5))/2e-5
            assert abs(raw-fd)<1e-8
            ratio=raw/(delta*2*np.pi*e*s)
            assert abs(ratio-1)<.003
            rows.append([n,e,raw,fd,ratio])
    alpha,beta,k,w=sp.symbols('alpha beta k w',real=True)
    # single real helicity amplitude, Cotton eigenvalue convention absorbed in k
    A=sp.Matrix([[alpha*k**3,1],[-k**2-beta*k**6,-alpha*k**3]])
    assert sp.expand((sp.I*w*sp.eye(2)-A).det()+w**2-k**2-(beta-alpha**2)*k**6)==0
    return rows
if __name__=='__main__':print(test())
