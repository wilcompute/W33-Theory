"""Metric-tilted finite-depth relative clock/source ordering."""
from pathlib import Path
from math import sqrt, exp, log, pi
import json
import numpy as np
from scipy.special import roots_genlaguerre,gammaln
from scipy.integrate import quad
from stopping_clock import exponent,ratio

def matfun(a,f):
    x,U=np.linalg.eigh(a)
    return (U*f(x)[...,None,:])@np.swapaxes(U,-1,-2)

def sqrtm(a):return matfun(a,np.sqrt)
def logm(a):return matfun(a,np.log)
def fmat(a,d,tau):
    def f(x):
        y=tau*x
        return np.log((1+y+np.sqrt(d*d+2*y+y*y))/(1+d))
    return matfun(a,f)
def rmat(a,d,tau):
    def f(x):
        y=tau*x
        return (1+d)/(1+y+np.sqrt(d*d+2*y+y*y))
    return matfun(a,f)
def avg(a,w):return np.einsum('n,nij->ij',w,a)

def ensemble(l,lengths,z,order):
    # Three disjoint paths form theta; fundamental cycles v1−v3,v2−v3.
    # M=sum over path Gamma averages times path row outer products.
    weights=[];nodes=[]
    for n in lengths:
        x,w=roots_genlaguerre(order,n*l-1);w=w/w.sum()
        nodes.append(x/l);weights.append(w)
    s=np.array(np.meshgrid(*nodes,indexing='ij')).reshape(3,-1).T
    w=np.prod(np.array(np.meshgrid(*weights,indexing='ij')),axis=0).ravel()
    s=s/np.asarray(z)
    M=np.zeros((len(s),2,2));M[:,0,0]=s[:,0]+s[:,2];M[:,1,1]=s[:,1]+s[:,2];M[:,1,0]=M[:,0,1]=s[:,2]
    w=w/np.sqrt(np.linalg.det(M));w/=w.sum()
    m0=np.array([[lengths[0]/z[0]+lengths[2]/z[2],lengths[2]/z[2]],[lengths[2]/z[2],lengths[1]/z[1]+lengths[2]/z[2]]])
    return M,m0,w

def control(l,lengths,z,F,bias,tau,order):
    M,m0,w=ensemble(l,lengths,z,order)
    Ax=F@np.linalg.inv(M)@F.T;A0=F@np.linalg.inv(m0)@F.T
    EA=avg(Ax,w);EAi=avg(np.linalg.inv(Ax),w)
    bound=l/(l-1.5)
    # Explicit positive source & inverse source bounds.
    diffs=[np.linalg.inv(A0)-EAi,EA-A0,bound*A0-EA]
    lower=fmat(A0,bias,tau)
    transfer=-logm(avg(rmat(Ax,bias,tau),w))
    generator=avg(fmat(Ax,bias,tau),w)
    source=fmat(EA,bias,tau)
    upper=fmat(bound*A0,bias,tau)
    d=[transfer-lower,generator-transfer,source-generator,upper-source]
    root=avg(sqrtm(Ax),w);rootdiff=[root-sqrtm(A0),sqrtm(EA)-root,sqrt(bound)*sqrtm(A0)-sqrtm(EA)]
    minvals=[float(np.linalg.eigvalsh(A).min()) for A in diffs+d+rootdiff]
    assert min(minvals)>-1.e-8
    # For rank 1/2, strict separations in actual finite gamma distribution.
    assert np.trace(generator-transfer)>0 and np.trace(source-generator)>0
    return {'min_difference_eigenvalues':minvals,'source':source.tolist(),'generator':generator.tolist(),'transfer':transfer.tolist(),
            'trace_generator_transfer':float(np.trace(generator-transfer)),
            'trace_source_generator':float(np.trace(source-generator)),
            'trace_root_difference':float(np.trace(sqrtm(EA)-root))}

if __name__=='__main__':
    # Independent scalar Stieltjes form, and log angular representation.
    rep=[]
    for d in (0.,.2,.7,1.):
        for x in (.01,.1,1.,10.):
            tau=.7;r=(1+d)/(1+tau*x+sqrt(d*d+2*tau*x+(tau*x)**2));rho=sqrt(1-d*d)
            if d==1:integral=1/(1+tau*x)
            else:
                integral=quad(lambda th:(1+d)*np.sin(th)**2/(pi*(1+tau*x-rho*np.cos(th))),0,pi,epsabs=1.e-11)[0]
            log_integral=quad(lambda th:np.log1p(tau*x/(1-rho*np.cos(th))),0,pi,epsabs=1.e-10)[0]/pi
            assert abs(r-integral)<1.e-10 and abs(-log(r)-log_integral)<1.e-9
            rep.append({'bias':d,'x':x,'stieltjes_error':abs(r-integral),'log_error':abs(-log(r)-log_integral)})
    # Rank-one unweighted cycle: tilted sum Gamma(m*l−1/2, rate l).
    rings=[]
    for m in (3,7,21):
        for l in (2,4,16,64):
            a=m*l-.5
            ratio_=sqrt(a-1)*exp(gammaln(a-.5)-gammaln(a))
            assert 0<ratio_<1
            rings.append({'cycle':m,'ell':l,'mean_sqrt_ratio':ratio_,'scaled_deficit':a*(1-ratio_)})
    cases=[]
    for lengths,z in [((1,2,3),(1.,2.,3.)),((3,3,3),(1.,1.,1.))]:
        for F in (np.eye(2),np.array([[1.,2.]])):
            for l in (2,4,8,16):
                for bias in (0.,.4):
                    a=control(l,lengths,z,F,bias,.6,20)
                    b=control(l,lengths,z,F,bias,.6,36)
                    # Shape~2 near zero; integrable inverse moments converge slower. Main output
                    # generator/transfer/source compares independent quadrature orders.
                    res=max(float(np.max(abs(np.array(a[k])-np.array(b[k]))))for k in ('source','generator','transfer'))
                    assert res<7.e-4
                    cases.append({'paths':list(lengths),'z':list(z),'active_dimension':len(F),'ell':l,'bias':bias,
                                  'quadrature_residual':res,**b})
    out={'representations':rep,'cycle_exact':rings,'theta_controls':cases}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',len(rep),'Stieltjes/log controls,',len(rings),'exact cycle ratios,',len(cases),'theta clock orderings')
