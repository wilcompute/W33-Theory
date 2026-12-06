from fractions import Fraction as Q
# One compression scalar, one symmetric traceless tensor.
mu,bare_bulk=Q(19,20),-Q(9,20)
A,B=Q(99,100),-Q(19,50)
r2=Q(5,2)
vT,vL=Q(4,5),Q(7,60)
cT,cL=mu,bare_bulk+4*mu/3
helicities=[A,A+B/2,A+2*B/3]
_,vt,kl0=helicities
kk=(kl0*(1+r2)-vL)/r2
assert vt==vT and kk==Q(1477,1500)
# Longitudinal internal 2×2 matrix has an off-diagonal entry r times b.
d0=(vL+kk*r2)/(1+r2)
d1=(vL*r2+kk)/(1+r2)
b=(vL-kk)/(1+r2)
assert d0==kl0
assert d0+b*r2==d1+b==vL
assert d0+d1==vL+kk and d0*d1-b*b*r2==vL*kk
gT2,gL_tensor2=Q(3,20),Q(1,5)
gL2=gL_tensor2*(1+r2)
assert cT-vT==gT2 and cL-vL==gL2
effective_bulk=(bare_bulk-gL_tensor2*r2)
assert effective_bulk==-Q(19,20)
# Test the polynomial factorization over rational k² and trial frequency².
for c,v,b2 in ((cT,vT,gT2),(cL,vL,gL2)):
    for k2 in (Q(0),Q(1,7),Q(1),Q(12)):
        for z in (Q(0),Q(2,13),Q(1),Q(8)):
            lhs=(c*k2-z)*(1+v*k2-z)-b2*k2
            rhs=(v*k2-z)*(1+c*k2-z)
            assert lhs==rhs
front=max(A,vT,vL,kk,cT,cL)
assert front==Q(99,100)
print('acoustic slope squares, internal orthogonal slope squared, maximal characteristic squared:',vT,vL,kk,front)
