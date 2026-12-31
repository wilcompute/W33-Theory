"""Exact covariance response of harmonic graph birth, with local-circuit lower bound."""
import json
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from math import pi, sqrt

def power(a,p):
    w,v=eigh(a)
    assert min(w)>0
    return (v*w**p)@v.T

def model(n,m,g=1.,cycle=True):
    # one new oscillator, with the same on-site gap; Dirichlet for m=0
    V=np.eye(n+1)*m*m
    for i in range(n if cycle else n-1):
        z=np.zeros(n+1); z[i]=1; z[(i+1)%n]=-1
        V+=np.outer(z,z)
    if not cycle:
        V[0,0]+=1; V[n-1,n-1]+=1
    V[n,n]+=0.37
    z=np.zeros(n+1); z[0]=1; z[n]=-1
    return V,V+g*np.outer(z,z),z

def main():
    rows=[]; worst=0.; worst_sym=0.; worst_map=0.
    for n in (8,16,32,64,128):
        for m in (0.03,0.15,0.6,1.5):
            V,W,z=model(n,m)
            X=power(V,-.5)/2; X1=power(W,-.5)/2
            P=power(V,.5)/2; P1=power(W,.5)/2
            S=power(W,-.25)@power(V,.25); T=np.linalg.inv(S).T
            err=max(np.max(abs(S@X@S.T-X1)),np.max(abs(T@P@T.T-P1)))
            worst_map=max(worst_map,err)
            worst_sym=max(worst_sym,np.max(abs(S@T.T-np.eye(n+1))))
            decrease=np.diag(X-X1)
            assert min(decrease)>-1e-11
            assert decrease[0]>1e-4
            # diagonalize once; evaluate exact Sherman-Morrison integral.
            w,u=eigh(V); a=u.T@z
            for i in (0,1,n//4,n//2):
                def fun(t):
                    r=u@(a/(w+t*t))
                    return (r[i]**2)/(1+z@r)/pi
                val,e=quad(fun,0,np.inf,epsabs=2e-12,epsrel=2e-10)
                worst=max(worst,abs(val-decrease[i]))
                assert abs(val-decrease[i])<1e-9
                # exact integral positive mathematically (inverse M-matrix).
                assert val>0
                # classical squared fidelity of q measurement for pure Gaussian inputs.
                x,y=X[i,i],X1[i,i]; f=2*sqrt(x*y)/(x+y)
                rows.append(dict(n=n,m=m,distance=i,variance_before=float(x),decrease=float(val),q_fidelity_bound=float(f)))
    # Strict all-site response on arbitrary connected weighted trees.
    rng=np.random.default_rng(31158); tree_checks=0
    for n in range(3,19):
        for rep in range(7):
            V=np.diag(rng.uniform(.05,1.,n+1))
            for j in range(1,n):
                k=int(rng.integers(j)); d=np.zeros(n+1); d[j]=1; d[k]=-1
                V+=rng.uniform(.1,2.)*np.outer(d,d)
            z=np.eye(n+1)[0]-np.eye(n+1)[n]
            W=V+.5*np.outer(z,z); D=power(V,-.5)/2-power(W,-.5)/2
            assert min(np.diag(D))>0
            assert min(np.linalg.eigvalsh(D))>-1e-10
            tree_checks+=n
    # near-critical fixed Dirichlet chains (on-site m=0), remote effect still nonzero.
    critical=[]
    for n in (16,32,64,128,256):
        V,W,z=model(n,0,cycle=False); X=power(V,-.5)/2; X1=power(W,-.5)/2
        xs=np.diag(X-X1)
        assert min(xs)>0
        critical.append(dict(n=n,quarter=float(xs[n//4]),mid=float(xs[n//2]),far=float(xs[n-1])))
    out=dict(controls=len(rows),weighted_tree_site_checks=tree_checks,max_integral_error=worst,max_symplectic_error=worst_sym,max_exact_map_error=worst_map,rows=rows,critical=critical)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
