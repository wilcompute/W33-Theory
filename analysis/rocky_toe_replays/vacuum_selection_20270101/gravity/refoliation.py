"""Exact solution-space symplectic transport vs finite-band local refoliation.
Uses only neighboring gowdy.py for basis/Bessel helpers; NumPy/SciPy."""
from pathlib import Path
import numpy as np,json
from scipy.special import jv,yv
from gowdy import maxabs,transfer,real_basis
def J(d):return np.block([[np.zeros((d,d)),np.eye(d)],[-np.eye(d),np.zeros((d,d))]])
def vectors(M,x,t,Tprime=None):
    # row of field value and future normal momentum density on arbitrary graph slice.
    xx=np.array(x);tt=np.broadcast_to(t,xx.shape)
    f,df=real_basis(M,xx);k=np.r_[0,np.arange(1,M+1),np.arange(1,M+1)]
    U=[];V=[];P=[];R=[]
    for a in k:
        if a==0:
            U.append(np.ones_like(tt));V.append(np.log(tt));P.append(np.zeros_like(tt));R.append(np.ones_like(tt))
        else:
            # vectorized canonical transfer from t=1
            F=np.stack([np.stack([jv(0,a*tt),yv(0,a*tt)],axis=-1),np.stack([-tt*a*jv(1,a*tt),-tt*a*yv(1,a*tt)],axis=-1)],axis=-2)
            base=np.array([[jv(0,a),yv(0,a)],[-a*jv(1,a),-a*yv(1,a)]])
            A=F@np.linalg.inv(base);U.append(A[...,0,0]);V.append(A[...,0,1]);P.append(A[...,1,0]);R.append(A[...,1,1])
    U,V,P,R=[np.moveaxis(np.array(a),0,-1)for a in [U,V,P,R]]
    Q=np.concatenate([f*U,f*V],axis=-1)
    pi=np.concatenate([f*P,f*R],axis=-1)
    pdx=np.concatenate([df*U,df*V],axis=-1)
    if Tprime is not None:pi=pi+(tt*np.array(Tprime))[...,None]*pdx
    return Q,pi
def tilt(x,eps=.19):
    a=np.sin(x)+.21*np.sin(2*x+.2);ap=np.cos(x)+.42*np.cos(2*x+.2)
    return 1+eps*a,eps*ap
def flux_and_bracket():
    rows=[];ng=2048;x=np.arange(ng)*2*np.pi/ng
    theta=np.linspace(.15,2.2,31);x0=.23;x1=.91
    for M in [1,2,4,8,12,24,48]:
        d=2*M+1;j=J(d);t,dt=tilt(x)
        Q,P=vectors(M,x,t,dt);F=(Q.T@P-P.T@Q)/ng
        # exact symplectic flux is conserved on this Cauchy curve.
        err=maxabs(F-j);assert err<3e-10
        Ct,St=tilt(theta);Qs,_=vectors(M,theta,Ct,St)
        B=Qs@j@Qs.T
        fixed,_=vectors(M,theta,np.ones_like(theta));B0=fixed@j@fixed.T
        assert maxabs(B0)<1e-11
        a=(np.sin(x1)+.21*np.sin(2*x1+.2))-(np.sin(x0)+.21*np.sin(2*x0+.2));kernel=1+2*sum(np.cos(k*(x0-x1))for k in range(1,M+1))
        coeff=a*kernel
        checks=[]
        for eps in [.001,.0005,.00025,.000125]:
            xs=np.array([x0,x1]);tt,ts=tilt(xs,eps);Tq,_=vectors(M,xs,tt,ts);val=float((Tq@j@Tq.T)[0,1])
            checks.append(dict(epsilon=eps,bracket=val,first_order_prediction=eps*coeff,scaled_error=abs(val/eps-coeff)))
        # All points along graph spacelike: distance on θ circle exceeds |ΔT|.
        spacelike=True
        for a0,a1 in [(i,k)for i in range(len(theta))for k in range(i+1,len(theta))]:
            dx=abs(theta[a0]-theta[a1]);dx=min(dx,2*np.pi-dx)
            spacelike &= abs(Ct[a0]-Ct[a1])<dx
        assert spacelike and maxabs(B)>1e-4
        rows.append(dict(M=M,dimension=d,max_graph_slope=maxabs(dt),symplectic_flux_error=err,
            max_equal_areal_time_bracket=maxabs(B0),max_tilted_spacelike_bracket=maxabs(B),pair_first_order_coeff=coeff,finite_tilt_checks=checks))
    return rows
def bracket_tests():
    rng=np.random.default_rng(841);rows=[]
    Ngrid=1024;x=np.arange(Ngrid)*2*np.pi/Ngrid;t=1.31
    n=1+.3*np.cos(x)+.23*np.sin(2*x+.2);np1=-.3*np.sin(x)+.46*np.cos(2*x+.2)
    m=.9+.31*np.sin(x-.5)+.11*np.cos(3*x);mp=.31*np.cos(x-.5)-.33*np.sin(3*x)
    shift=n*mp-m*np1
    def grad(f,df,w,Px,pi):
        return t*df.T@(w*Px)/Ngrid,f.T@(w*pi)/(t*Ngrid)
    def bracket(f,df,Px,pi):
        a,b=grad(f,df,n,Px,pi);c,d=grad(f,df,m,Px,pi)
        return float(a@d-b@c)
    for M in [1,2,4,8,12]:
        f,df=real_basis(M,x);ff,dff=real_basis(M+3,x)
        for j in range(8):
            q=rng.normal(size=2*M+1)/(M+1);p=rng.normal(size=2*M+1)/(M+1)
            Px=df@q;pi=f@p
            expected=float(np.mean(shift*Px*pi));trunc=bracket(f,df,Px,pi);padded=bracket(ff,dff,Px,pi)
            assert abs(padded-expected)<1e-11
            # Exact discarded-mode contribution from 3 additional modes in same Fourier basis.
            lost=expected-trunc
            # Build gradient high-pass in physical space and calculate discrepancy independently.
            GT=lambda z:ff@(ff.T@z/Ngrid)-f@(f.T@z/Ngrid)
            def dx(z):return dff@(ff.T@z/Ngrid)
            an=-t*dx(n*Px);am=-t*dx(m*Px);bn=n*pi/t;bm=m*pi/t
            lost2=float(np.mean(GT(an)*GT(bm)-GT(bn)*GT(am)))
            assert abs(lost-lost2)<1e-11
            rows.append(dict(M=M,case=j,full_bracket=expected,fixed_band_bracket=trunc,padded_bracket=padded,fixed_band_defect=lost,discarded_mode_identity=abs(lost2-lost)))
    return dict(max_fixed_band_defect=max(abs(r['fixed_band_defect'])for r in rows),max_padded_defect=max(abs(r['padded_bracket']-r['full_bracket'])for r in rows),max_discarded_mode_residual=max(r['discarded_mode_identity']for r in rows),cases=rows)
def main():
    out=dict(spacelike_slices=flux_and_bracket(),lapse_bracket=bracket_tests())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('flux max',max(r['symplectic_flux_error']for r in out['spacelike_slices']),'fixed-band H bracket obstruction',out['lapse_bracket']['max_fixed_band_defect'])
if __name__=='__main__':main()
