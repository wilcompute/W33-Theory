"""Replay joint fit with the triplet preimages. Test a polar lepton coupling on the best branch."""
from pathlib import Path
import sys,json,numpy as np
from scipy.optimize import least_squares
from cubic_lift import lift,cubic
sys.path.insert(0,str(Path('../../analysis').resolve()))
import toe_pass13014_joint as fit

def run():
    fit.RG.LEG.clear();fit.RG.LEG.update(fit.FULL)
    data=json.loads(Path('../../data/toe_pass13014_joint_fit.json').read_text())
    orig=fit.dt
    tests=[];extra=[]
    for f in sorted(data,key=lambda t:t['chi2']):
        y=np.array(f['y']);a=fit.unpack(y[:8])[2]
        assert np.allclose(a,np.exp(y[0])*y[4:7]**3)
        q=f['q'][:-1]
        for v in lift(a):
            v=np.array(v)*np.cbrt(np.linalg.norm(a)/np.exp(y[0]))
            b=y.copy();b[4:7]=np.cbrt(cubic(v))
            r=fit.F(b,*q);tests.append(float(abs(r@r-f['chi2'])))
            if len(tests)>2:continue
            for mode in [1,2]:
                def res(z):
                    h=z.copy();u=z[4:7];h[4:7]=np.cbrt(cubic(u))
                    w=u if mode==1 else np.roll(u,1)*np.roll(u,-1)
                    fit.dt=lambda vec:orig(w*np.linalg.norm(vec)/np.linalg.norm(w))
                    try:
                        value=fit.F(h,*q)
                        return value if np.isfinite(value).all() else np.full(13,1e5)
                    except (ValueError,OverflowError,np.linalg.LinAlgError,ZeroDivisionError):return np.full(13,1e5)
                    finally:fit.dt=orig
                z=y.copy();z[4:7]=v
                span=np.r_[1.,1.,1.,.04,np.maximum(.5*abs(v),.002),.7,.7,.3]
                p=least_squares(res,z,x_scale=span/10,bounds=(z-span,z+span),diff_step=1e-6,max_nfev=60)
                extra.append(dict(power=mode,cost=float(2*p.cost),calls=p.nfev,success=p.success,solution=p.x.tolist()))
    return dict(trials=len(tests),max_chi2_change=max(tests),polar=extra)
if __name__=='__main__':Path('joint_contrast.json').write_text(json.dumps(run(),indent=2,default=float))