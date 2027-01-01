"""Smooth embedding normal/tangent deformation algebra on nonlinear Gowdy seed.
The full smooth *gauge* embedding calculus is distinct from finite physical modes.
"""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import jv,yv
from moving import mx

N=512
x=np.arange(N)*2*np.pi/N
freq=np.fft.fftfreq(N,1/N)
def dx(a):
    return np.fft.ifft((1j*freq).reshape((N,)+(1,)*(a.ndim-1))*np.fft.fft(a,axis=0),axis=0).real
def col(a):return a[:,None]
base=np.linalg.inv([[jv(0,1),yv(0,1)],[-jv(1,1),-yv(1,1)]])
def W(t):
    return np.stack([jv(0,t),yv(0,t)],axis=-1)@base,np.stack([-jv(1,t),-yv(1,t)],axis=-1)@base
def metric(T,X,z,c):
    # Single normalized standing Fourier mode, zero total spatial charge.
    r,rt=W(T);w=r@z;wt=rt@z
    cs=np.cos(X);sn=np.sin(X);co=np.cos(2*X)
    P=np.sqrt(2)*w*cs;Pt=np.sqrt(2)*wt*cs;Px=-np.sqrt(2)*w*sn
    lam_t=2*T*(wt*wt*cs*cs+w*w*sn*sn)
    lam_x=2*T*Pt*Px
    nodes,weights=leggauss(16)
    tau=1+(T[:,None]-1)*(nodes[None,:]+1)/2
    rr,rrt=W(tau)
    ww=rr@z;wwt=rrt@z
    l0=.1+(T-1)/2*((tau*(ww**2+wwt**2))@weights)
    l0z=(T[:,None]-1)*np.sum((tau[...,None]*(ww[...,None]*rr+wwt[...,None]*rrt))*weights[None,:,None],axis=1)
    lam=l0+T*w*wt*co
    lamz=l0z+col(T*co)*(col(w)*rt+col(wt)*r)
    a=np.exp(-2*P);d=c*c+a;f=P+np.log(d);f1=(c*c-a)/d
    sigma=(lam+2*f)/4
    st=(lam_t+2*f1*Pt)/4; sx=(lam_x+2*f1*Px)/4
    sz=(lamz+col(2*f1*np.sqrt(2)*cs)*r)/4
    return sigma,st,sx,sz

def project_lost(a,M):
    aa=np.fft.fft(a,axis=0)/N
    aa[np.abs(freq)<=M]=0
    return float(np.sqrt(np.sum(np.abs(aa)**2)))

def run():
    rows=[]
    for z in [[.2,.17],[.5,-.3],[.8,.2]]:
        z=np.array(z)
        for c in [.4,.9]:
            for eps in [.04,.17]:
                T=1+eps*(np.sin(x)+.21*np.cos(2*x+.1))
                X=x+eps*(.3*np.cos(x-.2)+.13*np.sin(2*x+.1))
                E=np.c_[T,X]
                Es=np.c_[dx(T),1+dx(X-x)]
                assert np.min(Es[:,1]-abs(Es[:,0]))>0
                sigma,st,sx,sz=metric(T,X,z,c)
                s2=Es[:,1]**2-Es[:,0]**2;ell2=np.exp(2*sigma)*s2
                normal=col(np.exp(-sigma)/np.sqrt(s2))*Es[:,::-1]
                normal_dx=dx(normal)
                # arbitrary smooth independent lapses/shifts.
                lap=1+.2*np.sin(x)+.15*np.cos(2*x)
                lap2=.8+.16*np.cos(x-.3)+.19*np.sin(3*x)
                sh=.3*np.sin(2*x-.2)+.11*np.cos(3*x)
                sh2=.25*np.cos(2*x+.2)-.1*np.sin(x)
                def dn(v):
                    vs=dx(v)
                    ds=(Es[:,1]*vs[:,1]-Es[:,0]*vs[:,0])/s2
                    dsigma=st*v[:,0]+sx*v[:,1]
                    return -col(ds+dsigma)*normal+col(np.exp(-sigma)/np.sqrt(s2))*vs[:,::-1]
                vn=col(lap)*normal;vm=col(lap2)*normal
                vd=col(sh)*Es;ve=col(sh2)*Es
                # Poisson of momentum-map generators is negative vector-field commutator.
                nn=col(lap)*dn(vm)-col(lap2)*dn(vn)
                nn_expected=col((lap*dx(lap2)-lap2*dx(lap))/ell2)*Es
                dd=col(sh)*dx(ve)-col(sh2)*dx(vd)
                dd_expected=col(sh*dx(sh2)-sh2*dx(sh))*Es
                dh=col(sh)*dx(vn)-col(lap)*dn(vd)
                dh_expected=col(sh*dx(lap))*normal
                residual=max(mx(nn-nn_expected),mx(dd-dd_expected),mx(dh-dh_expected))
                assert residual<2e-10
                # Explicit extra quadratic term from metric depending on physical seed.
                ep=np.c_[.5+.3*np.cos(x),.4*np.sin(2*x)]
                contraction=np.sum(ep*normal,axis=1)
                grad=lambda L,p: -np.mean(col(p*L*contraction)*sz,axis=0)
                J=np.array([[0,1],[-1,0]])
                qterms=[float(grad(lap,a)@J@grad(lap2,a))for a in [1.,.5,.25]]
                scaling=mx(np.array(qterms[1:])-qterms[0]*np.array([.25,.0625]))
                assert scaling<1e-13
                lost=project_lost(vn,3)
                assert lost>1e-5
                rows.append(dict(seed=z.tolist(),c=c,epsilon=eps,normal_normal_residual=mx(nn-nn_expected),tangent_tangent_residual=mx(dd-dd_expected),mixed_residual=mx(dh-dh_expected),nontrivial_structure_function=mx(1/ell2-1),finite_band_embedding_loss=lost,quadratic_seed_terms=qterms,quadratic_scaling_residual=scaling))
    assert max(abs(r['quadratic_seed_terms'][0]) for r in rows)>1e-5
    return dict(rows=rows,maxima={k:max(r[k]for r in rows)for k in rows[0] if k.endswith('residual') or k.endswith('function')or k.endswith('loss')},max_off_shell_quadratic_term=max(abs(r['quadratic_seed_terms'][0])for r in rows))
if __name__=='__main__':
    out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(out['maxima'],out['max_off_shell_quadratic_term'])
