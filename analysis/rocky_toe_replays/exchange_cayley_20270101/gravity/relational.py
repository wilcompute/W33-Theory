"""Intrinsic reference dressing on actual Gowdy solution and Ernst readout.
Translation constraint G=integral pi P_x, phase theta from its own first harmonic.
"""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from peierls import W,mx,spatial_normalization,probe_rows,gram,causal_matrix

def pb(a,b):
    n=len(a)//2
    return float(a[:n]@b[n:]-a[n:]@b[:n])

def harmonic(t,x,K):
    k=np.arange(1,K+1);x=np.asarray(x)
    f=np.c_[np.ones(len(x))/np.sqrt(2*np.pi),np.cos(x[:,None]*k)/np.sqrt(np.pi),np.sin(x[:,None]*k)/np.sqrt(np.pi)]
    fx=np.c_[np.zeros(len(x)),-np.sin(x[:,None]*k)*k/np.sqrt(np.pi),np.cos(x[:,None]*k)*k/np.sqrt(np.pi)]
    w=W(t,K)
    def rows(g,i):return np.c_[g*w[:,i,0],g*w[:,i,1]]
    return rows(f,0),rows(f,1),rows(fx,0),rows(fx,1)

def integrated(events,K,z,c,kind):
    # Evaluate nonlinear transformed local readouts directly (not function of averaged P).
    X,Wg=leggauss(128);out=[]
    for t,x,w in events:
        f=spatial_normalization(w)*(1-X*X)**6*w*Wg
        Q,Pi,Qx,Pix=harmonic(t,x+w*X,K)
        u=Q@z;v=Pi@z;ux=Qx@z;vx=Pix@z
        if kind=='polarized':
            out.append((f@Q,f@ux));out.append((f@Pi,f@vx))
        else:
            a=np.exp(-2*u);g=(c*c-a)/(c*c+a);gp=4*c*c*a/(c*c+a)**2
            # tilde P=−u−log(c²+e^−2u)−log t, tilde pi_P=−f'(u)*pi−1
            U=-g[:,None]*Q;V=-g[:,None]*Pi-(gp*v)[:,None]*Q
            Ux=-g*ux;Vx=-g*vx-gp*v*ux
            out.append((f@U,f@Ux));out.append((f@V,f@Vx))
    return np.array([r[0]for r in out]),np.array([r[1]for r in out])

def state(K,amplitude,other):
    d=2*K+1;q=np.zeros(d);p=np.zeros(d);q[1]=amplitude;p[1]=.43*amplitude
    if other:
        q[2]=.17;p[2]=-.23;q[3]=-.09;p[3]=.08
    z=np.r_[q,p];k=np.arange(1,K+1)
    # Generator gradient for G=sum k(p_c q_s−p_s q_c).
    G=float(np.sum(k*(p[1:K+1]*q[K+1:]-p[K+1:]*q[1:K+1])))
    assert G==0
    Gq=np.r_[0,-k*p[K+1:],k*p[1:K+1]]
    Gp=np.r_[0,k*q[K+1:],-k*q[1:K+1]]
    GG=np.r_[Gq,Gp];th=np.zeros(2*d);th[K+1]=1/amplitude
    assert abs(pb(th,GG)+1)<1e-12
    return z,th,GG

def run():
    K=768;events=[(1.,.7,.11),(1.,2.2,.11),(1.24,.71,.10),(1.24,2.21,.10),(1.61,.73,.09),(1.61,2.23,.09)]
    G,classes=causal_matrix(events);space=[(i,j)for(i,j),v in classes.items()if v=='spacelike'];rows=[]
    for amp in [.05,.2,1.,5.]:
        for other in [False,True]:
            z,theta,GG=state(K,amp,other)
            for kind in ['polarized','ernst']:
                R,d=integrated(events,K,z,1.3,kind)
                RR=R+d[:,None]*theta
                raw=gram(R);dressed=gram(RR)
                # Rank-two correction, alpha_i={theta,F_i}.
                alpha=np.array([pb(theta,x)for x in R]);cor=np.outer(d,alpha)-np.outer(alpha,d)
                reserr=mx(dressed-raw-cor)
                invariance=max(abs(pb(x,GG))for x in RR)
                assert reserr<1e-11 and invariance<1e-10
                assert np.linalg.matrix_rank(cor,tol=1e-9)<=2
                def blockmax(X):return max(mx(X[2*i:2*i+2,2*j:2*j+2])for i,j in space)
                base=blockmax(raw);noise=blockmax(dressed)
                assert base<2e-10 and noise>1e-7
                # Dirac bracket is equal to the relational extension, independent formula
                # constraints (G,theta), C=[[0,1],[-1,0]]. Poisson to constraints.
                C=np.array([[0,1],[-1,0.]])
                T=np.array([[pb(x,GG),pb(x,theta)]for x in R])
                dirac=raw+T@np.linalg.inv(C)@T.T
                assert mx(dirac-dressed)<1e-11
                # Independent sector reference: theta_B commutes with sector A. 
                # Extend phase space by single canonical (Theta,Ptheta); 
                # G_total=G_A−Ptheta, Theta shifts −1 and R remains invariant.
                # Bracket unchanged as no Ptheta dependence.
                n=R.shape[1]//2
                ext=np.c_[R[:,:n],d,R[:,n:],np.zeros(len(R))]
                Gext=np.r_[GG[:n],0.,GG[n:],-1.]
                assert max(abs(pb(x,Gext))for x in ext)<1e-10
                extra=mx(gram(ext)-raw);assert extra<1e-12
                # For the periodic Ernst branch the zero mode pair is fixed, as in
                # previous endpoint tests. This is a separate global rank-two subtraction.
                R0=R.copy();R0[:,[0,n]]=0.
                raw0=gram(R0);dressed0=gram(R0+d[:,None]*theta)
                zero_sub=np.outer(R[:,0],R[:,n])-np.outer(R[:,n],R[:,0])
                zero_err=max(mx(raw0-raw+zero_sub),mx(dressed0-dressed+zero_sub))
                assert zero_err<1e-11
                # analytic first two spacelike equal-time profile sine correction
                X,Wg=leggauss(128)
                def localized_sin(e):
                    t,x,w=e;f=spatial_normalization(w)*(1-X*X)**6*w*Wg
                    u=amp*np.cos(x+w*X[::1])/np.sqrt(np.pi)
                    a=np.exp(-2*u);g=(1.3**2-a)/(1.3**2+a)
                    return f@((g if kind=='ernst' else 1)*np.sin(x+w*X)/np.sqrt(np.pi))
                exact=None
                if not other:
                    exact=-localized_sin(events[0])*localized_sin(events[1])
                    assert abs(dressed[0,3]-exact)<3e-10
                rows.append(dict(amplitude=amp,other_modes=other,readout=kind,raw_spacelike_max=base,
                    dressed_spacelike_max=noise,correction_rank=int(np.linalg.matrix_rank(cor,tol=1e-9)),
                    rank_two_identity_residual=reserr,Dirac_identity_residual=mx(dirac-dressed),gauge_invariance_residual=invariance,
                    added_reference_causal_residual=extra,zero_mode_subtraction_residual=zero_err,zero_mode_fixed_raw_spacelike_max=blockmax(raw0),zero_mode_fixed_dressed_spacelike_max=blockmax(dressed0),first_spacelike_mixed=float(dressed[0,3]),analytic_standing_mode_mixed=exact))
    # In the linear standing-mode sector the equal-time subtraction does NOT become small
    # merely by increasing the amplitude of the intrinsic reference.
    vals=[r['first_spacelike_mixed']for r in rows if r['readout']=='polarized'and not r['other_modes']]
    assert max(vals)-min(vals)<1e-10
    return dict(events=events,cases=rows,standing_amplitude_independence=mx(np.array(vals)-vals[0]),
                caveat='Added reference changes constraint system; no physical stress-coupled solution claimed.')
if __name__=='__main__':
    out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('raw max',max(r['raw_spacelike_max']for r in out['cases']),'dressed min/max',min(r['dressed_spacelike_max']for r in out['cases']),max(r['dressed_spacelike_max']for r in out['cases']),'amplitude invariant',out['standing_amplitude_independence'])
