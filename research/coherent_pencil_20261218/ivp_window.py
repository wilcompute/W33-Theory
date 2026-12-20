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
check=[]
for z in rows:
    p=np.array(z['p'])
    r,d,s=measure(p)
    assert abs(r@r-z['chi2'])<1e-6
    mats=Ck.mats(flux(p[:15],sg),*args(p),0)
    K=ctx["ivp"](mats,.6,6e16)
    b=Ck.nums(K)
    old_run=H.run
    try:
        H.run=lambda M,x0,lam,split: K
        ri,di,si=measure(p)
    finally:H.run=old_run
    Ue=Ck.L.eig(K["e"]*Ck.L.VP)[1]
    V=np.linalg.svd(K["n"])[0][:,::-1]
    d2=delta(Ue.conj().T@V,b[:4])%360
    check.append(dict(delta=d,ivp_delta=d2,mass=s,ivp_mass=b[-1],ivp_chi2=ri@ri,mbb=b[-2],chi2=r@r))
    print(check[-1],flush=True)
json.dump(check,open(out/f'ivp_{label}.json','w'),indent=2)
