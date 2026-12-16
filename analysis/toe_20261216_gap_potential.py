"""Analytical angular determinant checks and ADE controls."""
import numpy as np
from scipy.integrate import quad
from scipy.special import xlogy
from pathlib import Path
import json, sympy as s
import toe_20261216_adjoint_switch as e

def run():
    # Compare local root projections at the same A2 seed in E8, E7, E6.
    R=e.R
    seeds=[R,R[R[:,7]==R[:,8]],R[(R[:,6]==R[:,7])&(R[:,7]==R[:,8])]]
    tables={}
    for n,M in zip([8,7,6],seeds):
        a=M[0]
        W=2*M[M@a==9]-a
        V=W[np.arange(len(W))<np.argmin(W@W.T,axis=1)]
        h=len(V)
        d=n-1
        # projective fourth frame potential
        val=s.Rational(int(np.sum((V@V.T)**4)),54**4*h**2)
        optimum=s.Rational(3,d*(d+2))
        assert (val==optimum)==(n==8)
        tables['E'+str(n)]=[d,h,str(val),str(optimum)]
        if n==8:U=V/np.sqrt(54)
    t=s.symbols('t',positive=True)
    curvature=s.factor(18/(t+9)-18/(t+1)+144/(t+1)**2)
    assert curvature==1152/((t+1)**2*(t+9))
    hess=162*s.log(9)-144
    assert abs(quad(lambda z:1152*z/((z+1)**2*(z+9)),0,np.inf)[0]-float(hess))<1e-9
    # H_m(t) difference on the unit sphere, including massless directions.
    rng=np.random.default_rng(56)
    directions=[U[0],U[0]-U[1],U[0]+U[1]]+[rng.normal(size=28)@U for _ in range(128)]
    stats=[]
    for v in directions:
        v=v/np.linalg.norm(v)
        x=9*(U@v)**2
        assert abs(sum(x)-36)<1e-10 and abs(x@x-108)<1e-10
        assert max(x)<9+1e-10 and min(x)<=1+1e-10
        # integral of t times log determinant ratio optimum / trial
        delta=(81*np.log(9)-sum(x*xlogy(x,x)))/2
        assert delta>=-1e-10
        if len(stats)<4:
            # integral transform with safe Taylor tail at large t
            def integrand(t):
                if t<1000:return t*(np.log(t+9)+27*np.log(t+1)-sum(np.log(t+x)))
                return sum((-1)**(j+1)*(9**j+27-sum(x**j))/j*t**(1-j) for j in range(3,10))
            val=quad(integrand,0,np.inf,epsabs=1e-7)[0]
            assert abs(val-delta)<1e-5
            stats.append([float(min(x)),float(delta),val])
    return dict(ade=tables,integral_hessian=str(hess),numerical=float(hess),
                probes=len(directions),min_sq_exact_cost_numeric_cost=stats)
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
