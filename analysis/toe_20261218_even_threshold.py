"""Parity-paired threshold ansatz, anchored to the archived Pass 12993 branch."""
import json,math,itertools,numpy as np
from scipy.optimize import least_squares
from pathlib import Path
p=Path(__file__)
env={'__file__':str(p)}
source=p.with_name('toe_pass12992_bl.py').read_text(encoding='utf8')
exec(source.split('fits = {}')[0],env)
resid,build,vals,edm,signs=[env[k] for k in ['resid','build','vals','edm','signs']]
archive=json.loads((p.parent.parent/'data/toe_pass12993_even.json').read_text())
ref=next(x for x in archive if x['rho']==0.25)
y0=np.r_[np.deg2rad(ref['angles']),ref['s_u']]
def pars(y,alpha):
    # x(q) = 1 + [(1+a)^-1 + (1-a)^-1]/2 - 1, a=q/qU * sqrt(z)
    s=y[3];z=alpha*s/(1+s)
    return (1.,.25*(1-z)/(1-z/4))
def fun(y,alpha,u,d):return resid(y,pars(y,alpha),u,d)
sig=min(itertools.product(signs,signs),key=lambda a:np.linalg.norm(fun(y0,0,*a)))
out=[];x=y0
for alpha in [0,.25,.5,.75,1]:
    r=least_squares(fun,x,args=(alpha,*sig),max_nfev=250,diff_step=1e-5)
    x=r.x;t=pars(x,alpha);s=x[3];z=alpha*s/(1+s)
    o=dict(alpha=alpha,chi2=float(2*r.cost),angles=np.degrees(x[:3]).tolist(),su=s,sd=s*t[1],se=s*2.25*(1-z)/(1-2.25*z),ratio=t[1],dn=edm(x,t,*sig),singular=np.linalg.svd(r.jac,compute_uv=False).tolist(),targets=list(vals(build(x,t,*sig)[0])))
    print(alpha,o['chi2'],s,t[1],o['se'],o['dn'])
    out.append(o)
assert abs(out[0]['chi2']-ref['chi2'])<0.01
p.with_suffix('.json').write_text(json.dumps(dict(signs=np.array(sig).tolist(),fits=out),indent=1)+'\n')
