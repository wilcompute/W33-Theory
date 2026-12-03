# Run alongside wilson_wall_reference.py; OPENBLAS_NUM_THREADS=1 python zero_chern_replay.py
import wilson_wall_reference as w
import numpy as np
from scipy.linalg import svdvals

U,V,angle,_=w.refined_links()
V*=np.exp(1j*np.pi/(6*len(V)))
for q in w.qs:
    d,p,b,cg,eta,*_=w.flatdata(q)
    d=w.Dxy(q,0,np.pi/6)
    speed=svdvals(p)[0]+svdvals(b)[0]
    stk=[(-np.pi,np.pi,0)]
    vals=[]
    calls=0
    while stk:
        a,c,j=stk.pop()
        z=np.exp(1j*(a+c)/2)
        s=svdvals(d+z*p+z.conjugate()*b)[-1]
        calls+=1
        lo=s-speed*(c-a)/2
        if lo<.01:
            assert j<21
            stk.extend([(a,(a+c)/2,j+1),((a+c)/2,c,j+1)])
        else:
            vals.append(lo)
    lo=min(vals)
    native_gap=1/(1/cg+(1+eta**2)/lo)
    winding,_,radial_distance=w.pq(q,0,np.pi/6)
    a,e,_=w.inertia(w.Krefined(U,V,q,1.))
    b,f,_=w.inertia(w.Krefined(U,V,q,-1.))
    rect_gap=np.sqrt(1-60*abs(np.sin(q*angle/2)))
    assert max(e,f)<rect_gap and winding==b-a
    print(q,winding,radial_distance,calls,lo,native_gap,native_gap/2,a,b,max(e,f),rect_gap)
