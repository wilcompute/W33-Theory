from math import pi, sin, log
from cmath import exp
for L in (4,6,12,48):
    p=2*pi/L
    d=exp(1j*p)-1
    w=2*sin(p/2)
    # v_y(x)=e^{ipx}/L^(3/2); only the xy plaquette component contributes.
    sum_two_facets=L**3*2*abs(d/(2*L**1.5))**2
    assert abs(sum_two_facets-w*w/2)<1e-14
    print("L, lowest omega, summed wall-normal factor:",L,w,sum_two_facets)
def terms(r):
    # D=1, interval (-1,1), F(x)=x. Bare oscillator frequency is zero here.
    eig=pi*pi*(r*r-1/4)
    amp=(-1)**(r+1)*2*r/(pi*pi*(r*r-1/4)**2)
    surface=2*(-1)**(r+1)*r*pi*pi
    assert abs(eig*eig*amp/surface-1)<1e-14
    return [eig**k*amp*amp for k in (1,2,3)]
for cutoff in (32,128,512,2048):
    vals=list(zip(*(terms(r) for r in range(1,cutoff+1))))
    sums=[sum(x) for x in vals]
    assert abs(sums[0]-1)<.001 and abs(sums[2]/cutoff-4*pi*pi)<1
    print("cutoff, first, second, third/cutoff:",cutoff,sums[0],sums[1],sums[2]/cutoff)
