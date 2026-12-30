"""Conformal scalar curvature selection on a periodic scale factor."""
import json, numpy as np
from scipy.linalg import eigh
def solve(xi,N):
    # a=exp(b cos x), a''/a=-b cos x+b² sin² x.
    b=.6
    k=np.arange(-N,N+1)
    dk=k[:,None]-k[None,:]
    V=(b*b/2)*(dk==0)-(b/2)*(abs(dk)==1)-(b*b/4)*(abs(dk)==2)
    H=np.diag(k*k)+(1-6*xi)*V
    v=eigh(H,eigvals_only=True,subset_by_index=[0,2])
    return dict(xi=xi,N=N,energy_squared=v.tolist())
if __name__=='__main__':
    rows=[solve(xi,N) for N in [16,32] for xi in [-.05,0,.02,1/12,.15,1/6,.2]]
    for r in rows:
        x=r['xi']; l=r['energy_squared'][0]
        if x in (0,1/6): assert abs(l)<1e-10
        elif 0<x<1/6: assert l>0
        else: assert l<0
    x=np.linspace(0,2*np.pi,16384,endpoint=False); a=np.exp(.6*np.cos(x))
    ratio=1/(np.mean(a*a)*np.mean(a**-2))
    print(json.dumps(dict(cases=rows,minimal_normal_speed_squared=ratio,conformal_speed_squared=1),indent=2))
