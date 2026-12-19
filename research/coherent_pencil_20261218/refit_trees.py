"""Local joint refits after changing the Majorana transport tree."""
from trees import *
orig=L.lep
def run(row,j):
    a=list(T.S.args(row['branch']))
    z=np.array(row['z'])
    weights=np.array(row['trees'][j]['weights'][1:])
    z[8:10]=np.log(abs(weights));a[2]=np.sign(weights)
    L.lep=lambda U,W,n:orig(U,transport(W,j),n)
    def full(u):return T.full(u[:13],a,u[13])
    def f(u):
        r,V,_=full(u)
        return np.r_[T.ck(V,T.G['LHCb']),r[4:]]
    try:
        b=least_squares(f,z,x_scale='jac',max_nfev=40,diff_step=1e-5)
        c=least_squares(f,b.x,x_scale='jac',max_nfev=20,diff_step=1e-4)
        b=min([b,c],key=lambda r:r.cost)
        r,V,nu=full(b.x)
        return dict(branch=row['branch'],center=j+1,chi2=2*b.cost,signs=a[2].tolist(),
            prediction=observables(*nu),triangle=T.tri(V),settings=b.x.tolist(),pulls=b.fun.tolist())
    finally:L.lep=orig
if __name__=='__main__':
    out=[]
    for j in [0,2,1]:
        for row in json.load(open('trees.json')):
            r=run(row,j);out.append(r);print(r['branch'],j+1,r['chi2'],r['prediction'],flush=True)
    Path('refit_trees.json').write_text(json.dumps(out,indent=2))
