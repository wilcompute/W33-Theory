from itertools import product
from math import sin,pi,sqrt,erfc,log1p

for L in (4,6,8,12,20):
    lam_min=99.
    for kx,ky,kz in product(range(L//2),range(L),range(L)):
        p=[2*pi*a/L for a in (kx,ky,kz)]
        d=lambda x:4*sin(x/2)**2
        Aliased=(d(p[0])+d(p[0]+pi))/2+d(p[1])
        assert abs(Aliased-(2+d(p[1])))<1e-13
        lam_min=min(lam_min,Aliased)
        for px in (p[0],p[0]+pi):
            w=sqrt(d(px)+d(p[1])+d(p[2]))
            gq=(d(px)+d(p[1]))/w if w>1e-13 else 0
            assert gq<=2*sqrt(3)+1e-13
    assert abs(lam_min-2)<1e-13
    print("cubic side, selected rows, Gram lower:",L,L**3//2,lam_min)

h=pi/3
for g in (.25,.5,1,2):
    p0=erfc(h*sqrt(sqrt(3))/g)
    assert 0<p0<1
    print("g, tail lower, energy-density correction lower, log overlap / volume upper:",
          g,p0,p0/(2*sqrt(3)),log1p(-p0)/4)
