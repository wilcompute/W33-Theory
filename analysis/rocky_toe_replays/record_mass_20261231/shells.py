"""Associative co-located shell rule. Same two-site marginals, distinct mass."""
import numpy as np,json,itertools as it
import sympy as sp

def add(m,e,r):
    w=np.sqrt(1-2*m/r)
    assert w>e/r
    return m+w*e-e*e/(2*r)

def run():
    rng=np.random.default_rng(22)
    worst=0
    for i in range(500):
        m,a,b=rng.uniform(.01,.3,3)
        r=rng.uniform(2,8)
        worst=max(worst,abs(add(add(m,a,r),b,r)-add(m,a+b,r)))
    assert worst<1e-14
    # Exact connected coefficient of the third energy, conditioned on the first two bits.
    a,b,c=sp.symbols('a b c',positive=True)
    r,s=sp.symbols('r s',positive=True)
    u=a+b*sp.sqrt(1-2*a/r)-b*b/(2*r)
    F=u+c*sp.sqrt(1-2*u/s)-c*c/(2*s)
    triple=sp.simplify(sp.diff(F,a,b,c).subs({a:0,b:0,c:0}))
    assert sp.simplify(triple-(s-r)/(r*s*s))==0
    states=list(it.product([0,1],repeat=3))
    result=[]
    for radii in [(2.,2.,2.),(2.,4.,8.)]:
        for e in (.1,.05,.025,.0125):
            energies=[]
            for bits in states:
                m=0.
                for r0,n in zip(radii,bits):m=add(m,n*e,r0)
                energies.append(m)
            H=np.diag(energies)
            parity=np.array([sum(x)%2 for x in states])
            density=[np.diag((parity==k)*.25) for k in (0,1)]
            for axis in range(3):
                diff=(density[1]-density[0]).reshape([2]*6)
                assert np.max(abs(np.trace(diff,axis1=axis,axis2=axis+3)))==0
            d=np.trace(H@(density[1]-density[0]))
            if radii[0]==radii[-1]:assert abs(d)<1e-15
            else:assert d>0
            result.append(dict(radii=radii,e=e,odd_minus_even=d,scaled=4*d/e**3))
    return dict(max_composition_error=worst,third=str(triple),rows=result)
if __name__=='__main__':print(json.dumps(run(),indent=2))
