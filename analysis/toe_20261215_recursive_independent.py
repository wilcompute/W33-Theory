import numpy as np
from scipy.integrate import quad
from scipy.special import expn
from numpy.polynomial.legendre import leggauss
from itertools import product
import json

# Independent Gauss-Legendre quadrature of the cubic dispersion.
x,w=leggauss(100); k=(x+1)*np.pi/2; w=w/2
lam=4*np.sin(k/2)**2
om=np.sqrt(lam[:,None,None]+lam[None,:,None]+lam[None,None,:]); weights=w[:,None,None]*w[None,:,None]*w[None,None,:]
radiation=[]
for T in (.025,.035,.05,.075,.1,.15,.2):
    u=2*np.sum(weights*om/np.expm1(om/T)); ratio=u/(np.pi**2*T**4/15)
    radiation.append([T,float(ratio),float((ratio-1)/T**2)])
assert abs(radiation[0][2]-5*np.pi**2/21)<.05
thermal=[]
for N in (3,9,27,81,243):
    f=lambda x: x**3/np.expm1(x) if x<700 else 0
    base=quad(f,0,100,epsabs=1e-12)[0]
    deficit=quad(lambda x:N*f(N*x)/N**3,0,100/N,epsabs=1e-14)[0]/base
    assert abs(deficit-N**-3)<1e-11
    thermal.append([N,deficit])
heat=[]
for g in (0,.001,.01,.025,.05,.1,.25,1):
    s=1+20*expn(2,9*g)+24*expn(2,15*g)
    ratio=np.sqrt(12*np.pi/s); heat.append([g,float(ratio),float(9*g*ratio**2),float(15*g*ratio**2)])
# Rank by real singular values, independent of modular rank.
R=np.array(list(product(range(3),repeat=2))); A=[]
idx=lambda a,b:9*(3*a[0]+a[1])+3*b[0]+b[1]
for a,b,c in product(R,repeat=3):
    for t in (1,2):
        d=(b+t*(c-a))%3; row=np.zeros(81)
        for x,y,sgn in ((a,b,1),(b,c,1),(a,d,-1),(d,c,-1)):row[idx(x,y)]+=sgn
        A.append(row)
s=np.linalg.svd(np.array(A),compute_uv=False); assert np.count_nonzero(s>1e-9)==72
# Vectorized maximum-likelihood logical-class decoding.
V=np.array(list(product(range(3),repeat=5))); x=np.repeat(V,len(V),axis=0); z=np.tile(V,(len(V),1))
r=(z-np.roll(x,1,axis=1)-np.roll(x,-1,axis=1))%3
sy=((r[:,1:]-r[:,:1])%3)@np.array([27,9,3,1]); lab=3*r[:,0]+x.sum(1)%3
occupied=(x!=0)|(z!=0); results=[]
for p,loss in ((.01,0),(.01,.05),(.01,.1),(.1,.1)):
    succ=0
    for mask in product((False,True),repeat=5):
        m=np.array(mask); k=int(m.sum()); wt=occupied[:,~m].sum(1)
        prob=(p/8)**wt*(1-p)**(5-k-wt)/9**k
        cls=np.bincount(9*sy+lab,weights=prob,minlength=729).reshape(81,9)
        succ+=cls.max(1).sum()*loss**k*(1-loss)**(5-k)
    results.append([p,loss,float(1-succ)])
assert abs(results[1][2]-.008369691703357218)<1e-11
out={'gauss_legendre_radiation':radiation,'integrated_deficit':thermal,'heat':heat,'conservation_rank':int(np.count_nonzero(s>1e-9)),'smallest_nonzero_singular':float(s[71]),'largest_zero_singular':float(s[72]),'decoder':results}
print(json.dumps(out,indent=2))
