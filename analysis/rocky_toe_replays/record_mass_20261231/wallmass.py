"""Flat record kink in one dimension and stress per area of a planar wall."""
import numpy as np,json
from scipy.integrate import simpson
def run():
    rows=[]
    for w in (0,.5,2**-.5,.9):
        k=np.sqrt(1-w*w)
        for v in (0,.3,.8):
            g=1/np.sqrt(1-v*v)
            x=np.linspace(-25,25,8001)/(k*g)
            V=1/np.cosh(k*g*x)**2
            T=g*g*(v*v*k*k+w*w)*V
            D=g*g*(k*k+v*v*w*w)*V
            I=lambda arr:simpson(arr,x=x)
            E=I((T+D+V)/2);P=I(g*g*v*(k*k+w*w)*V)
            Q=I(g*w*V)
            M=np.sqrt(E**2-P**2)
            assert abs(M*M-4-Q*Q)<1e-11
            rows.append(dict(omega=w,speed=v,E=E,P=P,Q=Q,rest=M,
                             planar_stress_integral=I(2*T-V)))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
