"""Integrate a positive Gaussian doublet per pair. Check eigenvalue crossing."""
import numpy as np,json
from scipy.optimize import brentq
def run():
    d=json.load(open('central_filter.json'))
    r=np.array(d['scores'])/8
    B=4*r*(1-r)
    C=np.array(d['numerators'])/[1,1,2,3,3]
    def weights(lam):return -np.log1p(-lam*B)
    def spectrum(lam):return (lam*B/(1-lam*B))@C
    def gap(lam):
        t=spectrum(lam)
        return t[3]-t[2]
    cross=brentq(gap,.01,.99999999)
    rows=[]
    for lam in [.5,.9,cross,.99,.999]:
        a=np.sqrt(lam*B)
        # check log-determinant of correlated complex Gaussian
        K=np.array([[np.ones_like(a),a],[a,np.ones_like(a)]]).transpose(2,0,1)
        assert np.linalg.eigvalsh(K).min()>0
        assert np.allclose(-np.linalg.slogdet(K)[1],weights(lam))
        # determinant with off-diagonal multiplied by cos(angle difference)
        eps=1e-5
        delta=np.log1p(lam*B*np.sin(eps)**2/(1-lam*B))
        assert np.allclose(delta/eps**2,lam*B/(1-lam*B))
        s=spectrum(lam)
        rows.append(dict(lam=lam,min_eig=1-max(a),spectrum=s.tolist(),laplacian=(s[0]-s).tolist()))
    bounds={}
    for h in [9,12]:
        bounds[h]=sum(np.exp(-np.pi*((4+i*h)**2+(j*h)**2-16)/6) for i in range(-5,6) for j in range(-5,6) if i or j)
    return dict(cross=cross,rows=rows,positive_higgs_bound_truncated=bounds)
if __name__=='__main__':print(json.dumps(run(),indent=2))