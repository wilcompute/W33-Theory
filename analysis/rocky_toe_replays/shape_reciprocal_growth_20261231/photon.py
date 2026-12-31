import json
import numpy as np
from scipy.special import ive

def cube(beta,s):
    s=np.array(s,dtype=int)
    n=np.arange(-2000,2001,dtype=int)
    Z=np.sum(ive(n,beta)**6)
    W=np.prod(ive(n[:,None]+s,beta),axis=1).sum()/Z
    q=s-s.mean()
    E=q@q
    a=q/beta
    # sinh formula avoids cancellation in cosh-1
    exact=-E/beta+beta*np.sum(2*np.sinh(a/2)**2)
    coarse=-E/(2*beta)+np.cosh(max(abs(a)))*sum(q**4)/(24*beta**3)
    assert np.log(W)<=exact+2e-13 and exact<=coarse+2e-13
    return [float(np.log(W)),float(exact),float(coarse)]

data={'cube_log_expectation_and_upper_bounds':{},
      'tree_of_plaquettes_bare_gaussian_ratio_log':{}}
for beta in (2,5,10,30,100,300):
    data['cube_log_expectation_and_upper_bounds'][beta]={str(s):cube(beta,s)
        for s in [(1,0,0,0,0,0),(1,1,0,0,0,0),(1,-1,1,0,0,0),(2,0,1,0,0,-1)]}
    d=np.log(ive(1,beta)/ive(0,beta))+1/(2*beta)
    assert d<0
    data['tree_of_plaquettes_bare_gaussian_ratio_log'][beta]={'beta_squared_times_log_per_plaquette':d*beta**2,
       'log_ratio_N_equals_beta_squared':d*beta**2,'log_ratio_N_equals_beta_cubed':d*beta**3}
assert abs(data['tree_of_plaquettes_bare_gaussian_ratio_log'][300]['beta_squared_times_log_per_plaquette']+0.25)<.002
print(json.dumps(data,indent=2))
