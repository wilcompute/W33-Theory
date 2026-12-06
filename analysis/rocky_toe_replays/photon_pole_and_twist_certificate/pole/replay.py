from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import cos,pi,sin
for L in (4,8,16,32,64,128,256):
    z=exp(2j*pi/L)-1
    cols=((0j,0j,0j),(0j,0j,z),(0j,-z,0j))
    gram=[[sum(x.conjugate()*y for x,y in zip(a,b)) for b in cols] for a in cols]
    w=2*sin(pi/L)
    for i,j in product(range(3),repeat=2):
        assert abs(gram[i][j]-(w*w if i==j and i>0 else 0))<1e-13
    for k in range(L):
        q=2*pi*k/L
        assert abs((2/3+cos(q)/3)-(1-2*sin(q/2)**2/3))<1e-14
    print(L,'omega:',w,'L omega:',L*w)
g=F(-1,2); eta=-5-g
resid=2*eta+3
hat_error=2*eta+6
ground_error=resid+1
observable_sup=2-g
window=F(-3,2)
assert (resid,hat_error,ground_error,observable_sup)==(-6,-3,-5,F(5,2))
assert ground_error+observable_sup==F(-5,2)
assert 2*(resid-window)==-9
print('exponents: residual, lower form, ground error, observable ground error, leakage bound',
      resid,hat_error,ground_error,ground_error+observable_sup,2*(resid-window))
