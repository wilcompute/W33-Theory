"""Local nonsplit chamber, stabilization rank and composition-dependent forces."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import root,brentq
from scipy.linalg import null_space
from itertools import combinations

data=json.loads(Path(__file__).with_name('toe_20261217_wall_flavor.json').read_text())
def geometry():
    G=np.array([[-3,3,3],[3,-2,-1],[3,-1,-2]])
    H=-np.ones(3)
    Q=np.array([[-2,-3,-2,1,1,1],[1,0,1,-1,-1,-1],[0,0,1,0,0,-1]])
    J=np.array(data['wall']['J'])
    def tri(x,y,z):
        return sum((v[:3]@G@w[:3])*(a[3:]@G@H)+(v[3:]@G@w[3:])*(a[:3]@G@H)
                   for a,v,w in [(x,y,z),(y,z,x),(z,x,y)])/3
    def mat(x):
        return np.array([[tri(x,a,b) for a in np.eye(6)] for b in np.eye(6)])
    def dual(x):return mat(x)@x/2
    D=Q[-1]
    c2=np.r_[4*G@H,4*G@H]
    assert np.allclose(-3*mat(D)@D,c2/2)
    visible=np.vstack([Q[:2],-Q[:2].sum(0)])
    assert np.allclose(-sum(mat(v)@v for v in visible),c2)
    g=dual(J)
    assert np.allclose(Q@g,0)
    step=Q.T@np.linalg.solve(Q@Q.T,[-1,-1,0])
    x=root(lambda y:dual(y)-g-1e-4*step,J,tol=1e-12).x
    assert np.max(abs(dual(x)-g-1e-4*step))<1e-12
    # A=aH+z is ample if a exceeds the sum of absolute root coefficients on each factor.
    margins=[]
    for j in (x[:3],x[3:]):
        a=j@G@H/3
        z=j-a*H
        margins.append(a-abs(z[1])-abs(z[2]))
    assert min(margins)>0
    def rank_test(j,q):
        T=null_space(q@mat(j))
        ga=dual(j)
        rows=np.vstack([ga/(ga@j/3),c2/(c2@j),mat(j)])
        B=rows@T
        n=T.shape[1]
        best=max((abs(np.linalg.det(B[[0,1,*idx]])),idx)
                 for idx in combinations(range(2,8),n-2))
        A=B[[0,1,*best[1]]]
        assert np.linalg.matrix_rank(B[:2])==2 and best[0]>1e-6
        return dict(dimension=n,extra_dual_indices=[i-2 for i in best[1]],
                    singular=np.linalg.svd(A,compute_uv=False).tolist())
    return dict(ample_margins=margins,chamber=x.tolist(),slopes=(visible@dual(x)).tolist(),
                hidden=float(D@dual(x)),split=rank_test(J,Q),extension=rank_test(x,Q[2:]))
def charge(A,Z):
    z=Z/A
    c=Z*(Z-1)/A**(4/3)
    return np.array([.093-.036/A**(1/3)-.020*(1-2*z)**2-.00014*c,
                     .0017*(1-2*z),.00055*z,1e-4*(-1.4+8.2*z+7.7*c)])
def gravity():
    ti=.9*charge(48,22)+.06*charge(27,13)+.04*charge(51,23)
    pt=.9*charge(195,78)+.1*charge(103,45)
    earth=.32*charge(56,26)+.3*charge(16,8)+.16*charge(28,14)+.22*charge(24,12)
    # Q_delta and Q_electron form an exact affine relation at F_A=1.
    delta=np.array([ti-pt,charge(9,4)-ti,charge(27,13)-pt,charge(87,37)-charge(85,37)])
    assert np.linalg.matrix_rank(delta)==3
    assert np.allclose(delta@[0,.00055,.0034,0],0)
    slopes=data['scalar']['log_mass_slopes']
    eta=data['scalar']['eta']
    rows=[]
    for dg in [0.,2*(slopes[1]+2*slopes[2])/27]:
        couplings=np.array([slopes[0]-dg]*3+[0.])
        source=dg+earth@couplings
        diff=(ti-pt)@couplings
        product=abs(source*diff)
        r=1+710/6371
        y=brentq(lambda t:1.5*((t-1)+(t+1)*np.exp(-2*t))*(1+r*t)*np.exp(-(r-1)*t)/t**3*product-eta,1,600)
        rows.append(dict(dg=dg,source=source,difference=diff,product=product,
                         max_range_km=6371/y,max_common_scale=np.sqrt(eta/product),
                         em_blind=-diff/(ti-pt)[3]))
    return dict(contrast=delta.tolist(),singular=np.linalg.svd(delta,compute_uv=False).tolist(),examples=rows)
if __name__=='__main__':
    out=dict(geometry=geometry(),gravity=gravity())
    print(out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
