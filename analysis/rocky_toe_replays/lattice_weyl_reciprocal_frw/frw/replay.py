from fractions import Fraction as Q
g=Q(1,20)
# Normalize H=M=1. D²=3γ/(2Δ²), with sign of D negative.
W=3*g
for eps in [Q(1,1000),Q(1,2000),Q(0)]:
    D2=3*g*eps**2/2
    fx= W-9*g*D2
    fxx=g*W-18*g*g*D2
    jf=9*(1-g)*D2
    d2=9*D2
    rho=(3-d2/2)+d2/2
    assert rho==3
    assert fx-jf+d2==W
    bulk=(fxx-fx+(1-Q(7,2)*g)*jf)/W+Q(1,2)
    assert bulk==-Q(9,20)+Q(9,2)*(1-g/2)*(1-3*g)*eps**2
    margin=Q(1,100)-6*eps-9*eps*eps
    assert margin>0
    print('H/Delta',eps,'w',W/rho-1,'frozen bulk',bulk,'principal margin',margin)
A,B=Q(99,100),-Q(19,50)
v,p=Q(7,60),Q(1477,1500)
r2=Q(5,2)
cY=(v*r2+p)/(1+r2)
t00=(v+p*r2)/(1+r2)
offsq=r2*((v-p)/(1+r2))**2
assert A+B/2==Q(4,5) and A+2*B/3==t00
assert t00*cY-offsq==v*p
assert 0<cY<1 and offsq<1
assert Q(19,20)-Q(3,20)==Q(4,5)
assert -Q(9,20)+4*Q(19,20)/3-Q(7,10)==v
print('matched internal longitudinal eigenvalues',v,p,'cY^2',cY,'gradient mixing squared',offsq)
