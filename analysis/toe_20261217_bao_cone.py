"""DESI DR2 Table IV (arXiv:2503.14738), six anisotropic bins.
Gaussian within each pair, block diagonal across bins. FLRW, flat, common ruler.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import nnls,minimize_scalar,brentq
from scipy.integrate import quad

def run():
    z,m,dm,h,dh,c=np.array([
        [.510,13.588,.167,21.863,.425,-.459],
        [.706,17.351,.177,19.455,.330,-.404],
        [.934,21.576,.152,17.641,.193,-.416],
        [1.321,27.601,.318,14.176,.221,-.434],
        [1.484,30.512,.760,12.817,.516,-.500],
        [2.330,38.988,.531,8.632,.101,-.431]]).T
    obs=np.column_stack([m,h]).ravel()
    cov=block_diag(*[np.array([[x*x,r*x*y],[r*x*y,y*y]]) for x,y,r in zip(dm,dh,c)])
    W=np.linalg.inv(np.linalg.cholesky(cov))
    def cone(q):
        # q_actual >= q means b=(1+z)^(1+q) D_H/r_d is nonincreasing.
        # Ordered interval weighted means and endpoint values alternate.
        I=np.log1p(z) if q==0 else -np.expm1(-q*np.log1p(z))/q
        R=(1+z)**(-1-q)
        M=np.zeros((12,12))
        M[::2,::2]=np.tril(np.ones((6,6)))*np.diff(np.r_[0,I])
        M[1::2,1::2]=np.diag(R)
        X=W@M@np.triu(np.ones((12,12)))
        a,res=nnls(X,W@obs)
        dual=X.T@(X@a-W@obs)
        assert dual.min()>-1e-7 and abs(dual@a)<1e-6
        gap=I/R
        pulls=(m-gap*h)/np.sqrt(dm**2+(gap*dh)**2-2*c*dm*gap*dh)
        return dict(floor=q,chi2=res**2,drops=a.tolist(),dual=dual.tolist(),single_pulls=pulls.tolist())
    def lcdm(om):
        f=lambda t:1/np.sqrt(om*(1+t)**3+1-om)
        v=W@np.array([[quad(f,0,t)[0],f(t)] for t in z]).ravel()
        scale=v@(W@obs)/(v@v)
        return np.linalg.norm(scale*v-W@obs)**2,scale
    fit=minimize_scalar(lambda x:lcdm(x)[0],bounds=(.1,.6),method='bounded').x
    test=cone(.5)
    from scipy.special import roots_legendre
    def profile(d0,n):
        nodes,weights=roots_legendre(n)
        grid=np.column_stack([z,z[:,None]*(1+nodes)/2])
        # w=1/r-1; solve F by quadratic in 1-u, then D(w) by bisection.
        # (1-u)(13-9(1-u)^2)=w(1+w)^2 u
        def response(d):
            # Bracket w using D/w <= 3+72 and y/w >= 12/13.
            lo=d/75
            hi=d*13/12
            for _ in range(52):
                w=(lo+hi)/2
                y=d-36*w*(1+2*w)/(1+w)**2
                a=np.maximum(y,0)*(1+w)**2
                f=y*(13-9*(a/(12+a))**2)-12*w
                lo=np.where(f>0,w,lo)
                hi=np.where(f>0,hi,w)
            assert np.all(y>0) and np.max(abs(f)/d)<1e-10
            return y
        def score(om):
            R=np.sqrt(response(np.array(d0))/response(d0*(1+om*((1+grid)**3-1))))
            v=W@np.column_stack([z*(R[:,1:]@weights)/2,R[:,0]]).ravel()
            scale=v@(W@obs)/(v@v)
            return np.linalg.norm(scale*v-W@obs)**2,scale
        om=minimize_scalar(lambda x:score(x)[0],bounds=(.00001,.99999),method='bounded',options={'xatol':1e-10}).x
        return dict(D0=d0,matter_fraction=om,chi2=score(om)[0],scale=score(om)[1])
    vacuum=[profile(x,32) for x in [1e-7,.001,.01,.1,.3,1,3,10,30,100,300,1000,1e6]]
    assert max(abs(p['chi2']-profile(p['D0'],64)['chi2']) for p in vacuum)<1e-4
    assert max(test['drops'][:-1])<1e-7
    return dict(vacuum=vacuum,z=z.tolist(),dust=test,coasting_floor=cone(0),free=cone(-3),
                comparison=dict(omega_m=fit,chi2=lcdm(fit)[0],scale=lcdm(fit)[1]))
if __name__=='__main__':
    data=run()
    print(data['dust'],data['coasting_floor']['chi2'],data['comparison'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
