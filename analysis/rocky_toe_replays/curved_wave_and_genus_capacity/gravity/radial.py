"""Independent continuum spherical-means reference for the dS TT Weyl pulse."""
import math
import numpy as np
import sympy as S
from scipy.integrate import quad
from scipy.special import roots_legendre
from pulse import R,START,END,TIMES
x,y,z=S.symbols('x y z',real=True); r=S.sqrt(x*x+y*y+z*z)
a=S.Function('a'); u=S.symbols('u')
Q=(S.diff(a(r),y,2)-S.diff(a(r),z,2))/2
Q=S.diff(Q,x,2)*2+S.diff(Q,y,2)+S.diff(Q,z,2)
js=S.symbols('J:5')
expr=Q.xreplace({q:js[q.expr.derivative_count] for q in Q.atoms(S.Subs)}).subs(a(r),js[0])
read=S.lambdify([x,y,z,*js],expr,'numpy')
f=(1-((2*u-START-END)/(END-START))**2)**8; driver=S.diff(S.diff(f,u)/u,u)
fd=[S.lambdify(u,S.diff(driver,u,j),'numpy') for j in range(5)]
pos=(1/9,1/3,0.); rr=np.linalg.norm(pos)
bump=lambda x:(1-(x/R)**2)**8 if abs(x)<R else 0.
norm=quad(lambda x:4*np.pi*x*x*bump(x),0,R,epsabs=1e-15)[0]
tnorm=quad(S.lambdify(u,f,'numpy'),START,END,epsabs=1e-14)[0]
p,w=roots_legendre(80)
for t in TIMES:
    cuts=sorted({-R,0.,R}|{c for c in (t-rr-START,t-rr-END) if abs(c)<R})
    sums=np.zeros(5)
    for l,h in zip(cuts,cuts[1:]):
        v=l+(h-l)*(p+1)/2; us=t-rr-v
        weights=(h-l)*w/2*np.array([quad(lambda x:x*bump(x)/norm,abs(a),R,epsabs=1e-14)[0] for a in v])
        mask=(us>START)&(us<END)
        for j in range(5):
            sums[j]+=weights[mask]@fd[j](us[mask])/tnorm
    jets=[(-1)**j/2*sum(math.comb(j,k)*math.factorial(j-k)/rr**(j-k+1)*sums[k] for k in range(j+1)) for j in range(5)]
    out=-t**3/2*read(*pos,*jets)
    print(f'{t:.3f} {out:+.10e}')
