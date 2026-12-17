"""Dimensionless wall, canonical split cubic, and conditional scalar tests."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
import sympy as s

def wall():
    G=np.array([[-3,3,3],[3,-2,-1],[3,-1,-2]])
    H=-np.ones(3)
    L=np.array([[-2,-3,-2,1,1,1],[1,0,1,-1,-1,-1],[0,0,1,0,0,-1]])
    Q=np.vstack([L[:2],-L[:2].sum(0),L[2],L[2],-2*L[2]])
    assert s.Matrix(Q).rank()==3
    u=brentq(lambda x:2*x**4-207*x*x+240*x-54,.86,.87)
    J=np.r_[H-[0,u,0],(8*u-6)/(3-u*u/2)*(H-[0,0,u/2])]
    def tri(x,y,z):
        return sum((v[:3]@G@w[:3])*(a[3:]@G@H)+(v[3:]@G@w[3:])*(a[:3]@G@H)
                   for a,v,w in [(x,y,z),(y,z,x),(z,x,y)])/3
    M=np.array([[tri(J,a,b) for a in np.eye(6)] for b in np.eye(6)])
    V=J@M@J/6
    g=M@J/(2*V)
    K=np.outer(g,g)-M/V
    assert np.allclose(Q@g,0)
    A=Q@M/V
    e=eigvalsh(A.T@A,K)
    assert np.allclose(e[:3],0) and e[3]>0
    assert np.allclose(e[3:],np.linalg.eigvalsh(-Q@M@Q.T/V)[3:])
    return dict(J=J.tolist(),volume=V,eigenvalues=e.tolist())

def mass(h):
    a,b,c=h
    return np.array([[0,c,b],[c,0,a],[b,a,0]])
def decompose(h):
    M=mass(h)
    H=M@M.conj().T
    assert np.isclose(np.trace(H@H)*2,np.trace(H)**2)
    e,U=np.linalg.eigh(H)
    m=np.sqrt(e)
    assert np.isclose(m[0]+m[1],m[2])
    return m,U
def mixing(x):
    mu,U=decompose(x)
    cases=[]
    for phi in ([0,0,0],[0,.7,-.4]):
        md,D=decompose(np.roll(x,1)*np.exp(1j*np.array(phi)))
        V=U.conj().T@D
        j=(V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()).imag
        assert np.allclose(mu,md)
        cases.append(dict(phases=phi,absV=abs(V).tolist(),J=float(j)))
    assert abs(cases[1]['J'])>1e-5
    target=np.array([1.,10.,100.])
    d=(target[2]-sum(target[:2]))/3
    b,c,_=target+[d,d,-d]
    a=np.sqrt(c*(b+c)/2)
    fit,_=decompose([a,a,b])
    assert np.allclose(fit,target+[d,d,-d])
    return dict(masses=mu.tolist(),cases=cases,nearest=fit.tolist(),
                relative_distance=np.linalg.norm(fit-target)/np.linalg.norm(target))
def scalar(x):
    v=np.cross(np.ones(3)/np.sqrt(3),x)
    q=v/x
    w=(v-np.roll(v,-1))/(x-np.roll(x,-1))
    n=np.array([16,16,4])
    assert abs(54*sum(q)+n@w)<1e-8
    curvature=54*sum(1+q*q)+n@(1+w*w)
    def logm(t):return np.log(decompose(x*np.cos(t)+v*np.sin(t))[0])
    slopes=(logm(1e-5)-logm(-1e-5))/2e-5
    assert np.isclose(sum(slopes),sum(q),atol=1e-7)
    # Uniform sphere, y=R/lambda. Stable exponential form for y >= 1.
    r=1+710/6371
    def factor(y):
        return 1.5*((y-1)+(y+1)*np.exp(-2*y))*(1+r*y)*np.exp(-(r-1)*y)/y**3
    eta=(1.5+2*np.hypot(2.3,1.5))*1e-15
    y=brentq(lambda z:factor(z)-eta,1,600)
    m=y*1.973269804e-7/6371000
    return dict(curvature=curvature,log_mass_slopes=slopes.tolist(),eta=eta,
                range_km=6371/y,m_eV=m,Lambda_eV=np.sqrt(m*2.435e27/np.sqrt(curvature)))
if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('toe_20261216_curved_wall.json').read_text())
    x=np.sqrt(data['log_response_and_squares'][0][1])*[1,-1,1]
    assert abs(x.sum())<1e-12
    out=dict(wall=wall(),x=x.tolist(),mixing=mixing(x),scalar=scalar(x))
    print(out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
