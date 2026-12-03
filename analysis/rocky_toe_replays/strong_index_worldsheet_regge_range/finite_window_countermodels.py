"""Feasibility countermodels for the projected L=6/L=8 scalar benchmarks."""
import numpy as np
from scipy.optimize import linprog

s,h=.3,.5
x=np.r_[np.linspace(.001,6,6000),np.linspace(6.02,30,1200)]
z=np.exp(-h*x); k=np.exp(-2*s*x)*np.expm1(-s*x)**2
C=np.vstack([k,k*z,k*z*z,np.ones_like(x),x])
q8=2*np.sin(np.pi/8)
groups=[
(6,[.0134964,.0069376,.0031197,.264781,.377651],[.001431,.001620,.002021,.002852,.000816]),
(8,[.01306913,.00663549,.00338338,.20054163/q8,.37740568],
   [.00080140,.00147319,.00103091,.00422690/q8,.00050882])]
# Explicit positive measures consistent with separate marginal intervals.
# Those intervals are not a simultaneous confidence region.
for L,mu,eps in groups:
    print("L",L)
    mu=np.array(mu); eps=np.array(eps)
    bnds=np.r_[mu+.999*eps,-mu+.999*eps]
    for lo,hi in [(.3,4), (1.0,1.7),(1.12,1.5)]:
        window=(x>=lo)&(x<=hi)
        for sign in (1,-1):
            p=linprog(sign*k*window,A_ub=np.r_[C,-C],b_ub=bnds,bounds=(0,None),method='highs')
            assert p.success,p.message
            vals=C@p.x
            assert all(abs(vals-mu)<=eps+1e-9)
            support=[(float(xx),float(w)) for xx,w in zip(x,p.x) if w>1e-9]
            print('band',lo,hi,'low mass example' if sign==1 else 'high mass example','filtered fraction',float(k[window]@p.x[window]/vals[0]))
            print('  moments',vals,'support (omega/q,S/q)',support)
