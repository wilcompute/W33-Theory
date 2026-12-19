"""Compare Pancharatnam tree choices on the parallel CP2 quark-lepton fit."""
from pathlib import Path
import json,sys
from itertools import product
import numpy as np
from scipy.optimize import least_squares
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'analysis'))
import toe_pass12999_triangle as T
import toe_pass12997_loops as L
from toe_pass12995_real import delta
def transport(W,j):
    a=W.conj().T@W[:,j]
    return W*(a/np.abs(a))
def observables(U,m,o):
    mass=1e3*np.sqrt(.002514/(m[2]**2-m[0]**2))*m
    return [float(delta(U,o)),float(sum(mass)),float(abs(U[0]**2@mass))]
def work(i):
    base=json.load(open(ROOT/'data/toe_pass12998_patterns.json'))
    z=np.array(base[f'{i}_1_eq']['z'])
    a=T.S.args(i)
    def full(u):return T.full(u[:13],a,u[13])
    def f(u):
        r,V,_=full(u)
        return np.r_[T.ck(V,T.G['LHCb']),r[4:]]
    z=least_squares(f,z,x_scale='jac',max_nfev=35,diff_step=1e-5).x
    z=least_squares(f,z,x_scale='jac',max_nfev=15,diff_step=1e-4).x
    ref=float(f(z)@f(z))
    w=L.points(z,a[3])
    _,_,K,_,nu=L.res(z[:13],a,None,.6,6e16,1.,True,eq=z[13])
    Ue=L.eig(K['e'])[1]
    initial=np.r_[1,a[2]*np.exp(z[8:10])]
    rows=[]
    for j in range(3):
        W=transport(w,j)
        U=transport(w*np.exp(1j*np.array([.81,.28,.36])),j)
        assert np.allclose(U,W*np.exp(1j*[.81,.28,.36][j]))
        def score(n):return (L.lep(Ue,W,n)[2]-L.T7)/L.E7
        b=score(initial)
        best=None
        for signs in product([1,-1],repeat=2):
            def weights(x):return np.r_[1,signs*np.exp(x)]
            for seed in (z[8:10],[-1,1],[1,-1],[0,0]):
                r=least_squares(lambda x:score(weights(x)),seed,max_nfev=80,bounds=(-10,10))
                if best is None or 2*r.cost<best[0]:best=[2*r.cost,weights(r.x)]
        rows.append(dict(center=j+1,raw=float(b@b),minimum=best[0],weights=best[1].tolist(),prediction=observables(*L.lep(Ue,W,best[1]))))
    return dict(branch=i,chi2=ref,reference=observables(*nu),z=z.tolist(),turn=float(a[3]),trees=rows)
if __name__=='__main__':
    out=[]
    for i in (12,4):
        x=work(i)
        print(i,x['chi2'],[(t['center'],t['minimum']) for t in x['trees']],flush=True)
        out.append(x)
    Path('trees.json').write_text(json.dumps(out,indent=2))
