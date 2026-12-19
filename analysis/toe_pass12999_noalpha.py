"""Pass 12999, part 1b.  Same fits without alpha, whose direct value (84.1) is 2 sigma from the Standard Model fit itself."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'analysis'))
import toe_pass12999_triangle as T, numpy as np, math
from scipy.optimize import least_squares
from scipy.stats import chi2
P=json.load(open(os.path.join(ROOT, 'data', 'toe_pass12998_patterns.json'))); out={}
sys.path.insert(0,os.path.join(ROOT, 'research', 'coherent_pencil_20261218')); from inverse import mixing
b=least_squares(lambda p:T.ck(mixing(*p[:3],delta=p[3]),T.G['LHCb'])[:5],[.225,.0407*T.r0,.0039*T.r0,1.15],x_scale=[.001,.001,.0001,.05]); out['SM']=[2*b.cost,1]
for i in (12,4):
    a=T.S.args(i)
    for fr in (0,1):
        z0=np.array(P[f"{i}_1_{'eq' if fr else 'none'}"]['z'])
        def f(u): r,V,_=T.full(u[:13],a,u[13] if fr else 0.); return np.r_[T.ck(V,T.G['LHCb'])[:5],r[4:]]
        b=least_squares(f,z0,x_scale='jac',max_nfev=40,diff_step=1e-5); b=least_squares(f,b.x,x_scale='jac',max_nfev=20,diff_step=1e-4); n=5-fr
        r,V,(U,m,o)=T.full(b.x[:13],a,b.x[13] if fr else 0.); k=1e3*np.sqrt(2.514e-3/(m[2]**2-m[0]**2)); out[f'{i}_{fr}']=dict(chi2=2*b.cost,dof=n,p=float(chi2.sf(2*b.cost,n)),angles=T.tri(V),eq=float(b.x[13]) if fr else 0.,delta=float(__import__('toe_pass12995_real').delta(U,o)),sum=float(k*m.sum()),mbb=float(k*abs((U[0]**2*m).sum())))
        print(i,fr,out[f'{i}_{fr}'],flush=True)
print(out['SM']); json.dump(out,open(os.path.join(ROOT, 'data', 'toe_pass12999_noalpha.json'),'w'),indent=1,default=float)
