"""Profile a fixed phase using Pass 13005's own joint likelihood and phases."""
import os,sys,json
from pathlib import Path
out=Path(__file__).resolve().parent
root=out.parents[1]
label=sys.argv[1]
os.chdir(root);sys.path.insert(0,str(root/'analysis'))
sys.argv=['x',label,'both']
src=(root/'analysis/toe_pass13005_phase.py').read_text(encoding='utf8').split('best = []')[0]
exec(src)
bundle=json.load(open(root/f'data/toe_pass13005_phase_{label}_both.json'))
p=np.array(bundle[0][7])
def measure(p):
    r,V,U,m,o=H.model(flux(p[:15],sg),*args(p),0,full=True)
    return np.r_[r,np.sqrt(ddelta(delta(U,o)))],delta(U,o)%360,1e3*m.sum()
rows=json.load(open(out/f'joint_{label}.json'))
# The earlier IVP comparator predates the nonzero GBL term in Pass 13005.
import inspect
s=inspect.getsource(Ck.ivp)
old='(2 * Tr - q - 4.5 * g2) * K_[f]'
assert s.count(old)==1
ctx=dict(vars(Ck))
exec(s.replace(old,'(2 * Tr - q - 4.5 * g2 + (1.5 if maj else -1.5)*H.GBL) * K_[f]'),ctx)
def integrate(M,x0,lam,split=True):
    return ctx['ivp'](M,x0,lam)
H.run=integrate
report=[]
for z in rows[:2]:
    p0=np.array(z["p"]);target=z["target"]
    def obj(p):
        r,d,s=measure(p)
        return np.r_[r,(d-target)*2]
    fit=least_squares(obj,p0,x_scale='jac',diff_step=2e-5,max_nfev=9)
    r,d,s=measure(fit.x)
    print(target,d,s,r@r,flush=True)
    report.append(dict(target=target,delta=d,total=s,chi2=r@r,nfev=fit.nfev,p=fit.x.tolist(),pulls=r.tolist()))
    json.dump(report,open(out/f'refit_{label}.json','w'),indent=2)
