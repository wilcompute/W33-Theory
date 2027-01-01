"""Graded heat-exchange determinant, scalar/Weyl and Maxwell/Weyl tests."""
import numpy as np
from scipy.special import zeta
from pathlib import Path
import json
# S^4 with radius 1; zero modes omitted.
n=np.arange(1,25000,dtype=np.float64);j=np.arange(0,25000,dtype=np.float64)
ls=n*(n+3); ds=(n+1)*(n+2)*(2*n+3)/6
lv=(n+1)*(n+2); dv=n*(n+3)*(2*n+3)/2
lf=(j+2)**2; df=4*(j+1)*(j+2)*(j+3)/6 # Weyl, half Dirac squared
V=8*np.pi**2/3; R=12; RV=R*V
def logd(t,l,d):
 return np.dot(d,np.log(-np.expm1(-t*l)))
def wts(t,xi=0):
 # positive scalar conformal mass; restore constant scalar level if xi>0
 L=logd(t,ls+12*xi,ds)+(np.log(-np.expm1(-t*12*xi)) if xi else 0)
 F=logd(t,lf,df)
 A=logd(t,lv,dv)-logd(t,ls,ds)
 return L,F,A
def Li3(x):
 # use mpmath for stable polylog near 1
 import mpmath as mp
 return float(mp.polylog(3,x))
rows=[]
for t in [.08,.04,.02,.01,.005,.0025,.001,.0005,.0002,.0001]:
 L,F,A=wts(t);LC,_,_=wts(t,1/6)
 ch=.5*(2*L-F);ve=.5*(A-F);co=.5*(2*LC-F)
 rows.append(dict(t=t,scalar_leading=t*t*L/V,weyl_leading=t*t*F/V,maxwell_leading=t*t*A/V,graded_chiral_t=t*ch,graded_vector_t=t*ve,conformal_chiral_t=t*co,combined_t=t*(ch+ve)))
expected=dict(flat_scalar=-float(zeta(3))/(16*np.pi**2),chiral=-RV/384,vector=RV/384,conformal_chiral=-RV/1152)
assert abs(rows[-1]['graded_chiral_t']/expected['chiral']-1)<.01
assert abs(rows[-1]['graded_vector_t']/expected['vector']-1)<.02
assert abs(rows[-1]['conformal_chiral_t']/expected['conformal_chiral']-1)<.01
assert abs(rows[-1]['combined_t'])<.005
# With zero modes removed, the combined heat constant is -1/12.
log_slope=(rows[-1]['combined_t']/rows[-1]['t']-rows[-2]['combined_t']/rows[-2]['t'])/np.log(rows[-2]['t']/rows[-1]['t'])
assert abs(log_slope-1/12)<1e-4
mass=[]
for delta in [.01,.1,1,3]:
 for t in [.01,.001,.0001]:
    # flat effective 2 real scalar mass^2 = 1+delta, Weyl mass^2=1
    a=Li3(np.exp(-t*(1+delta)));b=Li3(np.exp(-t))
    dens=-(a-b)/(16*np.pi**2*t*t)
    # matched-state curvature normalization, minimal scalar
    lam=dens*192*t
    mass.append(dict(delta_mass2=delta,t=t,induced_lambda=lam,relative_error=abs(lam/(2*delta)-1)))
assert max(x['relative_error'] for x in mass if x['t']==.0001)<.005
res=dict(expected=expected,combined_log_slope=float(log_slope),combined_log_slope_exact=1/12,round_sphere=rows,flat_mass_splittings=mass)
print(json.dumps(res,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n')
