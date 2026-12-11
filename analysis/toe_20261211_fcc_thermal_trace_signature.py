"""Outside idea 1: equilibrium thermodynamic signature of causal FCC photons.
Free two-polarization toy gas, no physical cutoff scale fitted.
"""
import numpy as np
from scipy.special import zeta
from numpy.polynomial.legendre import leggauss
import sympy as s
from itertools import combinations
R=np.array([np.eye(3)[i]+e*np.eye(3)[j] for i,j in combinations(range(3),2) for e in [-1,1]])
B=np.array([[0,1,1],[1,0,1],[1,1,0]])
# isotropic angular average sum (r.n)^8 = 6*16/9
a=s.Rational(5,28672)*s.Rational(96,9);assert a==s.Rational(5,2688)
# E=k-a(n)k^7; density of states E²(1+9a(n)E^6).
cU=9*a*s.factorial(9)/s.factorial(3);cP=9*a*s.factorial(8)/s.factorial(2)
assert cU==3*cP and cU==s.Rational(2025,2)
coef=float(cU)*zeta(10)/zeta(4);cp=coef/3
print('angular mean dispersion coefficient',a,'u/T4 correction coefficient',coef,'P correction',cp)
# Spherical quadrature inside primitive reciprocal parallelepiped.
z,w=leggauss(42);phi=np.arange(84)*2*np.pi/84
z,phi=np.meshgrid(z,phi,indexing='ij');n=np.stack([np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z],axis=-1).reshape(-1,3)
aw=np.repeat(w,84)*2*np.pi/84
rmax=np.pi/np.max(abs(n@B),axis=1)
r,rw=leggauss(150);r=(r+1)/2;rw/=2
k=rmax[:,None]*r;weights=aw[:,None]*rmax[:,None]*rw*k*k/(2*np.pi)**3*2
t=k[:,:,None]*(n@R.T)[:,None,:];u=np.sin(t/2)
for improved in [False,True]:
 E=np.sqrt(np.sum((u*(1+u*u/6+3*u**4/40) if improved else u)**2,axis=2))
 for T in [.025,.035,.05,.07,.1]:
  x=E/T;xx=k/T
  # Subtract the continuum integrand at the same quadrature points to
  # suppress absolute quadrature error; its excluded BZ tail is exponentially
  # small for these temperatures (accounted separately by radial integral).
  from scipy.special import gammaincc
  # Bose expansion exact tail: integral_R^infty k³ exp(-j k/T),
  # and pressure log series with integral k² exp(-j k/T)/j.
  js=np.arange(1,30);tailU=np.sum(aw[:,None]*6*T**4/js**4*gammaincc(4,rmax[:,None]*js/T))/(4*np.pi**3)
  tailP=np.sum(aw[:,None]*2*T**4/js**4*gammaincc(3,rmax[:,None]*js/T))/(4*np.pi**3)
  dU=np.sum(weights*(E/np.expm1(x)-k/np.expm1(xx)))-tailU
  dP=-T*np.sum(weights*(np.log(-np.expm1(-x))-np.log(-np.expm1(-xx))))-tailP
  U=np.pi**2/15*T**4+dU;P=np.pi**2/45*T**4+dP
  U0=np.pi**2/15*T**4;P0=U0/3
  lead=coef*T**6 if improved else 5*zeta(6)/zeta(4)*T*T
  print('improved',improved,'T',T,'u/U0-1',U/U0-1,'P/P0-1',P/P0-1,'ratio leading',(U/U0-1)/lead,'trace/U0',(U-3*P)/U0)
  if T<=.035:assert abs((U/U0-1)/lead-1)<.16
print('PASS independent angular/radial thermal quadrature; no physical temperature scale or observational fit')
