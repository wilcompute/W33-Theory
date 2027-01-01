"""Exact boundary action and canonical Ernst duality for finite seeds on tilted embeddings.
Uses moving.py for Fourier-Bessel field evaluation only. No external data.
"""
import numpy as np,json
from numpy.polynomial.legendre import leggauss
from pathlib import Path
from moving import Chart,mx

def avg(a):return np.mean(a,axis=0)
def pull(chart,e,z,c):
    Q,Pi,Pt,Px,_,_,_,_,_,I,T,Tp,X,Xp=chart.readout(e,detail=True)
    p=Q@z;pi=Pi@z;pt=Pt@z;px=Px@z
    a=np.exp(-2*p);d=c*c+a
    f=p+np.log(d);f1=(c*c-a)/d;f2=4*c*c*a/d**2
    g=c/d;g1=2*c*a/d**2;g2=-4*c*a/d**2+8*c*a*a/d**3
    # Direct nonlinear solution and physical momenta on general curve.
    qt=-2*c*T*px;qx=-2*c*T*pt
    Ptld=-f-np.log(T);Qtld=-2*c*(I@z)
    Pttld=-f1*pt-1/T;Pxtld=-f1*px
    PiPtld=T*(Xp*Pttld+Tp*Pxtld)
    PiQtld=T*np.exp(2*Ptld)*(Xp*qt+Tp*qx)
    dp=-f1[:,None]*Q
    dpp=-f2[:,None]*pi[:,None]*Q-f1[:,None]*Pi
    dq=-2*c*I
    dqp=-g2[:,None]*(Xp*px+Tp*pt)[:,None]*Q-g1[:,None]*(Xp[:,None]*Px+Tp[:,None]*Pt)
    flux=(dp.T@dpp-dpp.T@dp+dq.T@dqp-dqp.T@dq)/chart.N
    L=T/2*(pt*pt-px*px)
    Ltld=T/2*(Pttld**2-Pxtld**2+np.exp(2*Ptld)*(qt**2-qx**2))
    # Since Q'_sigma=g'(Xp*px+Tp*pt), check canonical dual momenta.
    pdual=mx(PiPtld+f1*pi+Xp)
    qdual=mx(PiQtld+g1*(Xp*px+Tp*pt))
    # Also derivative Qtilde_sigma=-Pi_Qprime=-2c*pi.
    # Compute Qtld' from explicit wave derivatives, not numerical differencing.
    qgrad=mx(qt*Tp+qx*Xp+2*c*pi)
    F=avg(Xp*(f+.5*np.log(T))-g*2*c*pi)
    dF=avg(Xp[:,None]*f1[:,None]*Q-2*c*(g1[:,None]*pi[:,None]*Q+g[:,None]*Pi))
    th0=avg(Q*pi[:,None])
    th1=avg(dp*PiPtld[:,None]+dq*PiQtld[:,None])
    zactive=np.array([i for i in range(2*chart.d)if i not in [0,chart.d]])
    Ja=chart.J[np.ix_(zactive,zactive)]
    flux_err=mx(flux[np.ix_(zactive,zactive)]-Ja)
    therr=mx((th1-th0-dF)[zactive])
    # Deformation (at fixed seed) of boundary one-form equals area times L.
    zi=np.zeros_like(chart.t)
    ti=np.c_[chart.t,zi];xi=np.c_[zi,chart.u]
    sweep=Xp[:,None]*ti-Tp[:,None]*xi
    h0=avg(L[:,None]*sweep);h1=avg(Ltld[:,None]*sweep)
    S=.5*avg(p*pi)
    # gradient of scalar endpoint action.
    dS=.5*avg(Q*pi[:,None]+Pi*p[:,None])
    return dict(S=S,dS=dS,F=F,dF=dF,Theta0=th0,Theta1=th1,L0=L,L1=Ltld,sweep=sweep,h0=h0,h1=h1,flux_err=flux_err,theta_dual_err=therr,dual_p_err=pdual,dual_q_err=qdual,dual_qgrad_err=qgrad,target_metric_identity=mx(f1*f1+np.exp(2*f)*g1*g1-1),rank2_witness=mx(Pttld*qx-Pxtld*qt),active=zactive)

def derivative(fun,e,j,h=1e-4):
    u=np.eye(4)[j]*h
    return (-fun(e+2*u)+8*fun(e+u)-8*fun(e-u)+fun(e-2*u))/(12*h)
def run():
    nodes,w=leggauss(16);nodes=(nodes+1)/2;w=w/2
    rows=[]
    for M in [1,2,4,7]:
        chart=Chart(M,512)
        # Pick p0=0, q0 fixed and global momentum charge zero as required by periodic metric.
        k=np.arange(1,M+1)
        z=.19*np.cos(np.arange(2*chart.d)*1.07+.21)/(1+np.tile(np.r_[0,k,k],2))
        z[chart.d]=0
        q=z[:chart.d];p=z[chart.d:]
        qx=np.r_[0,k*q[M+1:],-k*q[1:M+1]]
        p-=qx*(qx@p)/(qx@qx)
        assert abs(qx@p)<1e-12
        for c in [.4,.9]:
            zero=np.zeros(4);ref=pull(chart,zero,z,c)
            for e in [.09*np.array([.51,-.34,.23,.16]),.12*np.array([-.12,.26,-.23,.19])]:
                val=pull(chart,e,z,c)
                varz=mx((val['Theta0']-ref['Theta0']-val['dS']+ref['dS'])[val['active']])
                # Numerically integrate actual pulled-back action across e(s)=s*e.
                # Jacobian of (sigma,s)->(x,t) is X' T_s-T' X_s.
                v0=0.;v1=0.
                for s,ws in zip(nodes,w):
                    v=pull(chart,s*e,z,c);jac=v['sweep']@e
                    v0+=ws*avg(v['L0']*jac)
                    v1+=ws*avg(v['L1']*jac)
                act=val['S']-ref['S'];delta=val['F']-ref['F']
                fd0=[];fd1=[]
                for j in range(4):
                    fd0.append(derivative(lambda x:pull(chart,x,z,c)['S'],e,j)-val['h0'][j])
                    fd1.append(derivative(lambda x:pull(chart,x,z,c)['F'],e,j)-(val['h1']-val['h0'])[j])
                errors=dict(polarized_action_residual=abs(v0-act),nonlinear_action_residual=abs(v1-act-delta),polarized_seed_variation=varz,polarized_embedding_variation=mx(fd0),nonlinear_embedding_variation=mx(fd1),nonlinear_symplectic_flux=val['flux_err'],nonlinear_seed_boundary_variation=val['theta_dual_err'],dual_p_identity=val['dual_p_err'],dual_q_identity=val['dual_q_err'],dual_q_gradient_identity=val['dual_qgrad_err'],isometry_identity=val['target_metric_identity'])
                assert max(errors.values())<2e-9,(M,c,errors)
                rows.append(dict(M=M,c=c,embedding=e.tolist(),rank2_witness=val['rank2_witness'],global_momentum=abs(float(qx@p)),polarized_action=v0,nonlinear_action=v1,boundary_shift=delta,**errors))
    keys=[k for k in rows[0]if k.endswith('residual')or k.endswith('variation')or k.endswith('identity')or k in ['nonlinear_symplectic_flux','rank2_witness','global_momentum']]
    return dict(rows=rows,maxima={k:max(r[k]for r in rows)for k in keys})
if __name__=='__main__':
    out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(out['maxima'])
