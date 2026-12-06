"""Dispersion of the minimal retarded shear relaxation control."""
from math import sqrt
w=-.95
gamma=1+w
s=-3*w
kappa=3*s*(s+3)/20
bare=4*kappa/(9*gamma)
relaxed=.8
b=bare-relaxed
def branch(k):
    # Internal gap and relativistic light speed set to one.
    v=k*k
    disc=sqrt((bare*v-1)**2+4*b*v)
    hi=(bare*v+1+disc)/2
    lo=relaxed*v/hi
    dh=(bare+((bare*v-1)*bare+2*b)/disc)/2
    return sqrt(lo),sqrt(hi),k*dh/sqrt(hi)
lo,hi=0.,1.
for j in range(80):
    mid=(lo+hi)/2
    if branch(mid)[2]>1: hi=mid
    else: lo=mid
print('bare, relaxed transverse speeds squared:',bare,relaxed)
print('first bracket crossing of fast group speed 1:',(hi+lo)/2)
for k in (.01,.05,.1,.2,1,10,100):
    lo,hi,v=branch(k)
    assert lo>0 and hi>0
    assert abs(lo**2*hi**2-relaxed*k*k)<1e-9
    print(k,lo,hi,v)
assert abs(branch(100)[2]-sqrt(bare))<1e-4
assert abs(branch(1e-5)[0]/1e-5-sqrt(relaxed))<1e-8
