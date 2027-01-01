"""Finite exact polarized Gowdy action/constraint dynamics.
NumPy/SciPy only, independent of repo. Fourier-Bessel field + full quadratic source band."""
import numpy as np,itertools as it,json
from scipy.special import jv,yv
from scipy.integrate import quad
from pathlib import Path
I4=np.eye(4);T0=1.
def maxabs(u):return float(np.max(np.abs(u)))
def fundamental(k,t):
    if k==0:return np.array([[1.,np.log(t)],[0.,1.]])
    return np.array([[jv(0,k*t),yv(0,k*t)],[-t*k*jv(1,k*t),-t*k*yv(1,k*t)]])
def transfer(k,t,s=T0):
    return fundamental(k,t)@np.linalg.inv(fundamental(k,s))
def real_basis(M,x):
    K=np.arange(1,M+1);x=np.array(x);kx=x[...,None]*K
    f=np.concatenate([np.ones(x.shape+(1,)),np.sqrt(2)*np.cos(kx),np.sqrt(2)*np.sin(kx)],axis=-1)
    d=np.concatenate([np.zeros(x.shape+(1,)),-np.sqrt(2)*np.sin(kx)*K,np.sqrt(2)*np.cos(kx)*K],axis=-1)
    return f,d
def complex_init(M,q,p):
    def conv(x):
        z=np.zeros(2*M+1,complex);z[M]=x[0]
        for k in range(1,M+1):
            z[M+k]=(x[k]-1j*x[M+k])/np.sqrt(2);z[M-k]=z[M+k].conj()
        return z
    return conv(q),conv(p)
def init(M,seed=971):
    rng=np.random.default_rng(seed+M)
    q=.13*rng.normal(size=2*M+1)/(1+np.r_[0,np.arange(1,M+1),np.arange(1,M+1)])
    p=.15*rng.normal(size=2*M+1)/(1+np.r_[0,np.arange(1,M+1),np.arange(1,M+1)])
    # Global momentum integral of pi P_x. Orthogonal projection of p to q_x.
    K=np.arange(1,M+1);qx=np.r_[0.,K*q[M+1:],-K*q[1:M+1]]
    p-=qx*(qx@p)/(qx@qx)
    assert abs(qx@p)<1e-12
    return complex_init(M,q,p)
def mode_evolve(t,q,p):
    M=(len(q)-1)//2;qs=[];ps=[]
    for k in range(-M,M+1):
        u,v=transfer(abs(k),t)@np.array([q[M+k],p[M+k]])
        qs.append(u);ps.append(v)
    return np.array(qs),np.array(ps)
def sources(t,q,p):
    M=(len(q)-1)//2;k=np.arange(-M,M+1);u,pi=mode_evolve(t,q,p);ut=pi/t
    ux=1j*k*u;utt=-ut/t-k*k*u;utx=1j*k*ut;uxx=-k*k*u
    G=t*(np.convolve(ut,ut)+np.convolve(ux,ux));F=2*t*np.convolve(ut,ux)
    Gt=np.convolve(ut,ut)+np.convolve(ux,ux)+2*t*(np.convolve(ut,utt)+np.convolve(ux,utx))
    Ft=2*np.convolve(ut,ux)+2*t*(np.convolve(utt,ux)+np.convolve(ut,utx))
    K=np.arange(-2*M,2*M+1)
    assert maxabs(Ft-1j*K*G)<5e-12
    return u,ut,ux,utt,utx,uxx,F,G,Ft,Gt
def reconstruct(t,q,p,drop=False):
    M=(len(q)-1)//2;u,ut,ux,utt,utx,uxx,F,G,Ft,Gt=sources(t,q,p);K=np.arange(-2*M,2*M+1)
    charge=F[2*M].real;assert abs(charge)<1e-12
    l=np.zeros_like(F);idx=K!=0
    l[idx]=F[idx]/(1j*K[idx])
    l[2*M]=quad(lambda w:sources(w,q,p)[7][2*M].real,T0,t,epsabs=1e-12)[0]+.1
    if drop:
        mask=np.abs(K)>M
        for z in [l,F,G,Ft,Gt]:z[mask]=0
    return (u,ut,ux,utt,utx,uxx), (l,G,F,Gt,Ft,1j*K*F)
def eval_series(coeff,x):
    M=(len(coeff)-1)//2;return float(np.dot(coeff,np.exp(1j*np.arange(-M,M+1)*x)).real)
def metric_jet(t,x,q,p,drop=False):
    f,l=reconstruct(t,q,p,drop)
    P,Pt,Px,Ptt,Ptx,Pxx=[eval_series(z,x)for z in f]
    L,Lt,Lx,Ltt,Ltx,Lxx=[eval_series(z,x)for z in l]
    z=np.log(t)
    A=np.array([(L-z)/4,(L-z)/4,(z+P)/2,(z-P)/2])
    D=np.zeros((4,4));D[0]=[(Lt-1/t)/4,(Lt-1/t)/4,(1/t+Pt)/2,(1/t-Pt)/2];D[1]=[Lx/4,Lx/4,Px/2,-Px/2]
    DD=np.zeros((4,4,4));DD[0,0]=[(Ltt+1/t**2)/4,(Ltt+1/t**2)/4,(-1/t**2+Ptt)/2,(-1/t**2-Ptt)/2];DD[1,1]=[Lxx/4,Lxx/4,Pxx/2,-Pxx/2]
    DD[0,1]=DD[1,0]=[Ltx/4,Ltx/4,Ptx/2,-Ptx/2]
    g=np.diag(np.exp(2*A)*np.array([-1,1,1,1]))
    dg=np.array([np.diag(2*D[a]*np.diag(g))for a in range(4)])
    ddg=np.array([[np.diag((2*DD[a,b]+4*D[a]*D[b])*np.diag(g))for b in range(4)]for a in range(4)])
    return g,dg,ddg
def riemann(g,dg,ddg):
    ig=np.linalg.inv(g);dig=np.array([-ig@u@ig for u in dg])
    term=np.einsum('ijk->kij',dg)+np.einsum('ijk->kji',dg) # replaced explicitly below for clarity
    G=np.zeros((4,4,4));dG=np.zeros((4,4,4,4))
    for a,b,c in it.product(range(4),repeat=3):
        G[a,b,c]=.5*sum(ig[a,d]*(dg[b,d,c]+dg[c,d,b]-dg[d,b,c])for d in range(4))
        for e in range(4):
            dG[e,a,b,c]=.5*sum(dig[e,a,d]*(dg[b,d,c]+dg[c,d,b]-dg[d,b,c])+ig[a,d]*(ddg[e,b,d,c]+ddg[e,c,d,b]-ddg[e,d,b,c])for d in range(4))
    R=np.zeros((4,4,4,4))
    for a,b,c,d in it.product(range(4),repeat=4):
        R[a,b,c,d]=dG[c,a,d,b]-dG[d,a,c,b]+sum(G[a,c,k]*G[k,d,b]-G[a,d,k]*G[k,c,b]for k in range(4))
    return np.einsum('abad->bd',R),R
def alias(a,N):
    k=np.arange(-(len(a)-1)//2,(len(a)+1)//2);M=(N-1)//2;out=np.zeros(N,complex)
    for v,i in zip(a,k):out[(i+M)%N]+=v
    return out
def tests():
    rows=[]
    for M in [1,2,4,7]:
        q,p=init(M);K=np.arange(-2*M,2*M+1)
        for t in [.73,1.1,1.65]:
            x=.31+.27*M;u,ut,ux,utt,utx,uxx,F,G,Ft,Gt=sources(t,q,p)
            # nonlinear product memory: doubled band strictly necessary generically.
            af=alias(Ft,2*M+1);ag=alias(G,2*M+1);bad=af-1j*np.arange(-M,M+1)*ag
            alias_expected=np.zeros(2*M+1,complex)
            for k,v in zip(K,G):
                j=(k+M)%(2*M+1)-M
                alias_expected[j+M]+=1j*(k-j)*v
            assert maxabs(bad-alias_expected)<1e-12
            r,R=riemann(*metric_jet(t,x,q,p));rd,Rd=riemann(*metric_jet(t,x,q,p,True))
            assert maxabs(r)<5e-11,(M,t,maxabs(r))
            rows.append(dict(M=M,time=t,point=x,wave_residual=maxabs(utt+ut/t+np.arange(-M,M+1)**2*u),Bianchi_constraint_compatibility=maxabs(Ft-1j*K*G),global_momentum=abs(F[2*M]),high_mode_source=max(maxabs(F[abs(K)>M]),maxabs(G[abs(K)>M])),aliased_constraint_defect=maxabs(bad),exact_alias_defect_identity=maxabs(bad-alias_expected),full_Ricci=maxabs(r),truncated_lambda_Ricci=maxabs(rd),nontrivial_curvature=maxabs(R)))
    assert max(r['truncated_lambda_Ricci']for r in rows)>1e-3
    # Deliberately violate global momentum constraint with travelling sine/cos wave.
    q,p=complex_init(1,np.array([0.,.5,0.]),np.array([0.,0.,.3])); charge=[]
    # don't use sources assertion on F0 in reconstruct; sources only local compatibility
    for t in [.55,.8,1.,1.8,2.5]:charge.append(float(sources(t,q,p)[6][2].real))
    assert maxabs(np.array(charge)-charge[0])<1e-12 and abs(charge[0])>.1
    # Path to lambda through two orders around finite spacetime rectangles.
    paths=[];q,p=init(4)
    for t0,t1,x0,x1 in [(.65,1.15,.2,.9),(.83,1.76,1.2,2.8),(1.0,2.0,2.,3.7)]:
        F=lambda t,x:eval_series(sources(t,q,p)[6],x)
        G=lambda t,x:eval_series(sources(t,q,p)[7],x)
        a=quad(lambda t:G(t,x0),t0,t1,epsabs=1e-12)[0]+quad(lambda x:F(t1,x),x0,x1,epsabs=1e-12)[0]
        b=quad(lambda x:F(t0,x),x0,x1,epsabs=1e-12)[0]+quad(lambda t:G(t,x1),t0,t1,epsabs=1e-12)[0]
        assert abs(a-b)<2e-11
        paths.append(dict(t=[t0,t1],x=[x0,x1],path1=a,path2=b,defect=abs(a-b)))
    return dict(rows=rows,nonperiodic_global_charge=charge,rectangle_integrability=paths)
def principal(k,t0,t1,q0,q1):
    a,b,c,d=transfer(k,t1,t0).ravel();assert abs(b)>1e-5
    return (a*q0*q0+d*q1*q1-2*q0*q1)/(2*b)
def perfect():
    rng=np.random.default_rng(829);rows=[]
    for k in range(0,12):
        for j in range(12):
            t0=float(rng.uniform(.7,1.5));dt=float(rng.uniform(.05,.2))/(k+1);t1=t0+dt;s=t0+dt*float(rng.uniform(.15,.85));q,p=rng.normal(size=2)
            qm,pm=transfer(k,s,t0)@np.array([q,p]);q1,p1=transfer(k,t1,t0)@np.array([q,p])
            a=principal(k,t0,t1,q,q1);b=principal(k,t0,s,q,qm)+principal(k,s,t1,qm,q1)
            action=quad(lambda t: ((transfer(k,t,t0)@np.array([q,p]))[1]**2/t -t*k*k*(transfer(k,t,t0)@np.array([q,p]))[0]**2)/2,t0,t1,epsabs=1e-12)[0]
            M=transfer(k,t1,t0);sym=abs(np.linalg.det(M)-1)
            assert max(abs(a-b),abs(a-action),sym)<2e-9
            rows.append(dict(k=k,gluing=abs(a-b),integrated_action=abs(a-action),symplectic=sym,composition=maxabs(transfer(k,t1,s)@transfer(k,s,t0)-M)))
    return dict(cases=len(rows),maxima={k:max(r[k]for r in rows)for k in ['gluing','integrated_action','symplectic','composition']},rows=rows)
def main():
    out=dict(gravity=tests(),mode_perfect=perfect())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Ricci max',max(r['full_Ricci']for r in out['gravity']['rows']),'truncated max',max(r['truncated_lambda_Ricci']for r in out['gravity']['rows']),'perfect',out['mode_perfect']['maxima'])
if __name__=='__main__':main()
