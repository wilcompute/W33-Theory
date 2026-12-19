"""Phase-independent necessary bounds, positive charged inverse-mass convention."""
from leptons import data
from inverse import mixing
from scipy.optimize import brentq
import numpy as np,json
from itertools import combinations_with_replacement

def bounds():
    eig=np.array([1,.511/105.658,.511/1776.86])
    T=eig.sum()
    e2=(T*T-eig@eig)/2
    z=(T-np.sqrt(T*T-4*e2/.75))/2
    eps=np.sqrt(2*(1-np.sqrt(1-(z/2)**2)))
    out=[]
    for a,b,c in combinations_with_replacement([0,.25,.5],3):
        for s in ([1,-1] if a else [1]):
            det=1-a*a-b*b-c*c+2*s*a*b*c
            if det!=2*(1-a)*(1-b)*(1-c):continue
            cosine=np.sqrt(det/(1-a*a))
            def gap(m):
                U,y=data(False,m)
                p=abs(U[0])**2
                beta=np.sqrt(p@(y*y))
                return (cosine-2*eps)*beta-(cosine*eps+eps**2)*max(y)-p@y
            threshold=brentq(gap,0,.2)
            # Upper-bound the phase-aligned numerator and heavy mass at the
            # right endpoint, lower-bound beta at the left endpoint.
            grid=np.linspace(0,threshold-.000005,100001)
            U,y=data(False,0)
            Y=np.sqrt(y**2+grid[:,None]**2)
            p=abs(U[0])**2
            low=(cosine-2*eps)*np.sqrt((Y[:-1]**2)@p)-(cosine*eps+eps**2)*Y[1:,-1]-Y[1:]@p
            assert min(low)>0
            out.append(dict(gram=[a,b,c,s],dual=cosine,threshold_eV=threshold,checked_until=grid[-1],margin=min(low)))
    V=mixing()
    return dict(J=(V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()).imag,
                tail=z,epsilon=eps,normal=out)
if __name__=='__main__':print(json.dumps(bounds(),indent=2))
