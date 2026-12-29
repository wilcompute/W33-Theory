"""Spin(8) triality for the left-multiplication block of the positive construction."""
import sys,json
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'overlap_shape_gravity'))
from exceptional import left
I=np.eye(8)
def test():
    errors=[]
    rng=np.random.default_rng(375)
    for i in range(8):
        for j in range(i):
            u,v=I[i],I[j]
            A=np.outer(u,v)-np.outer(v,u)
            B=left(u)@left(v).T/2
            C=left(u).T@left(v)/2
            for z in I:
                errors.append(np.max(abs(B@left(z)-left(z)@C-left(A@z))))
            x,y,z=rng.normal(size=(3,8))
            a=.73
            R=I+np.sin(a)*A+(1-np.cos(a))*A@A
            S=np.cos(a/2)*I+2*np.sin(a/2)*B
            T=np.cos(a/2)*I+2*np.sin(a/2)*C
            errors.append(abs((S@x)@left(R@z)@(T@y)-x@left(z)@y))
    assert max(errors)<1e-12
    return dict(generators=28,checks=len(errors),worst=max(errors))
if __name__=='__main__':print(json.dumps(test(),indent=2))
