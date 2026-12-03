#!/usr/bin/env python3
"""Subhorizon Einstein–Klein–Gordon envelope on matter-dominated FLRW."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import spherical_jn, spherical_yn

m,k=10000.,400.
C=3*k*k/(2*m)
tJ=(C/np.sqrt(6.))**3
ts=np.array([1.,8.,tJ,1.e5,1.e9])
def x(t): return C*t**(-1/3)
def G(t,s=1.):
    xt,xs=x(t),x(s)
    u=lambda b:b*spherical_jn(2,b)
    v=lambda b:b*spherical_yn(2,b)
    return np.where(t>=s,(u(xs)*v(xt)-v(xs)*u(xt))/(-xs/(3*s)),0)
def recode(grav):
    return solve_ivp(lambda y,p:(p[1],-p[1]/3-(C*C*np.exp(-2*y/3)/9-grav)*p[0]),
        (0,np.log(ts[-1])),(0,1),rtol=1e-12,atol=1e-14,dense_output=True)
sol=recode(2/3).sol(np.log(ts))[0]
formula=G(ts)
np.testing.assert_allclose(sol,formula,rtol=2e-10,atol=1e-11)
late=-2*9*spherical_jn(2,C)/(3*k*k*C*C)
for t,g in zip(ts,formula):
    print("t %.11g x %.11g G %.13g Phi %.13g"%(t,x(t),g,-2*t**(-2/3)*g/(3*k*k)))
print("asymptotic Phi",late)
# For compensated relative displacement, source pulse normalized to R_dot(1)=1.
rel=np.sin(x(ts)-C)/(-C/3)
np.testing.assert_allclose(recode(0).sol(np.log(ts))[0],rel,rtol=2e-10,atol=1e-11)
print("relative response with zero net density",rel)
print("at crossover p/H",1.5*k*tJ**(1/3))
