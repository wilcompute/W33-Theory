"""Center-charge one-pair string-breaking comparator with real pair creation."""
import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import minimize_scalar
from math import factorial
import json

def run():
    rows=[]
    for r in range(2,7):
        # vacuum plus dynamical negative x, positive y, hard-core pair
        states=[None]+[(x,y) for x in range(r+1) for y in range(r+1) if x!=y];ix={s:i for i,s in enumerate(states)}
        N=len(states);V=np.zeros((N,N));e=[r]
        for j,(x,y) in enumerate(states[1:],1):
            flux=[(1-(x<=l)+(y<=l))%3 for l in range(r)];e.append(sum(q!=0 for q in flux))
            for z in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if z in ix:V[ix[z],j]=-1
            if abs(x-y)==1:V[0,j]=V[j,0]=-1
        assert np.array_equal(V,V.T)
        assert e[ix[(0,r)]]==0
        for t in (.05,.1,.2):
            def H(m):return np.diag(np.array(e)+2*m*np.r_[0,np.ones(N-1)])+t*V
            def gap(m):
                a=eigvalsh(H(m),subset_by_index=[0,1]);return a[1]-a[0]
            a=minimize_scalar(gap,bounds=(r/2-.3,r/2+.3),method='bounded',options={'xatol':1e-14})
            # bounded optimizer insufficient when the avoided crossing is very narrow;
            # find equal vacuum/screened weight using the two low eigenvectors.
            from scipy.linalg import eigh
            from scipy.optimize import brentq
            def balance(m):
                v=eigh(H(m),subset_by_index=[0,0])[1][:,0]
                return v[0]**2-v[ix[(0,r)]]**2
            m=brentq(balance,r/2-.3,r/2+.3,xtol=1e-14);actual=gap(m)
            leading=2*t*(2*t)**(r-1)/factorial(r-1)
            assert abs(actual/leading-1)<.5
            rows.append(dict(r=r,dimension=N,t=t,crossing_mass=m,gap=actual,leading_gap=leading,ratio=actual/leading))
    return dict(rows=rows,scope='open Z3 center-only hard-core one-pair truncation; not full E6 recouplings or multipair dynamics')
if __name__=='__main__':print(json.dumps(run(),indent=2))
