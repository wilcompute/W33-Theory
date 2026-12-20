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
def fit(p,t):
    def fun(z):
        r,d,s=measure(z)
        return np.r_[r,(d-t)*2,max(0,s-89.9)]
    b=least_squares(fun,p,x_scale='jac',diff_step=1e-4,max_nfev=28)
    r,d,s=measure(b.x)
    return dict(target=t,delta=d,mass=s,chi2=r@r,delta_cost=r[-1]**2,evals=b.nfev,p=b.x.tolist(),residual=r.tolist())
rows=[]
print('start',measure(p)[1:],flush=True)
for t in [209,205,200,195,190,185,181]:
    z=fit(p,t)
    p=np.array(z['p'])
    rows.append(z)
    print(t,z['delta'],z['mass'],z['chi2'],flush=True)
    json.dump(rows,open(out/f'joint_{label}.json','w'),indent=2)
