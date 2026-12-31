"""Quantitative nonlocality of a local Gaussian stiffness change."""
import numpy as np,json
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import erf
def green(t,m,J,r):
 k=2*np.arcsinh(np.sqrt(m*m+t*t)/(2*np.sqrt(J)))
 return np.exp(-k*r)/(2*J*np.sinh(k))
def delta(m,J,g,r):
 return g/np.pi*quad(lambda t:green(t,m,J,r)**2/(1+g*green(t,m,J,0)),0,np.inf,epsabs=1e-32,epsrel=1e-10)[0]
def lower(m,J,g,r):
 k0=2*np.arcsinh(m/(2*np.sqrt(J)))
 # t=sqrt(s) up to 1/sqrt(r); k(t)<=k0+t²/(2J sinh k0)
 k1=2*np.arcsinh(np.sqrt(m*m+1/r)/(2*np.sqrt(J)))
 return g/np.pi/np.sqrt(r)*np.exp(-2*k0*r-1/(J*np.sinh(k0)))/(4*J*J*np.sinh(k1)**2*(1+g/(2*J*np.sinh(k0))))
def var(m,J):
 return quad(lambda t:green(t,m,J,0),0,np.inf,epsabs=1e-12)[0]/np.pi
rows=[]
for m in [.2,.5,1.]:
 for g in [.2,1.,3.]:
  v=var(m,1.)
  for r in [1,2,4,8,16,32]:
   d=delta(m,1.,g,r); lo=lower(m,1.,g,r)
   assert d>0 and lo<d*(1+1e-9) and d<v
   # event |q|<=sqrt(v), old probability erf(1/sqrt(2)), new larger
   tv=d*quad(lambda y: np.exp(-v/(2*(v-d*y)))*np.sqrt(v/(2*np.pi))*(v-d*y)**(-1.5),0,1,epsabs=1e-12)[0]
   k0=2*np.arcsinh(m/2)
   rows.append(dict(m=m,g=g,r=r,variance=v,change=d,lower=lo,homodyne_tv_lower=float(tv),rescaled=float(d*np.sqrt(r)*np.exp(2*k0*r))))
finite=[]
for n in [64,128,256]:
 for m in [.2,.5,1.]:
  K=(m*m+2)*np.eye(n)-np.roll(np.eye(n),1,axis=0)-np.roll(np.eye(n),-1,axis=0)
  K2=K.copy();K2[0,0]+=1.
  E,V=eigh(K); F,W=eigh(K2)
  q=(V*(.5/np.sqrt(E)))@V.T; q2=(W*(.5/np.sqrt(F)))@W.T
  for r in [1,2,4,8]:
   d=float(q[r,r]-q2[r,r]); z=delta(m,1,1,r)
   finite.append(dict(n=n,m=m,r=r,change=d,infinite=z,abs_error=abs(d-z)))
   assert d>0
print(json.dumps(dict(rows=rows,finite=finite),indent=2))
