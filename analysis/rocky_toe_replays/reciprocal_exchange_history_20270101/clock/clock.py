"""Observer-energy clock repair and finite precision tests. NumPy replay."""
import numpy as np, math, json
from pathlib import Path
rng=np.random.default_rng(902027)
a=1/math.sqrt(3)
lo=(1-a)/2
gamma=math.sqrt(3/2)
def weights(f,p):
    L=np.log(f/(1-f))
    return 1/(1+np.exp(-p*L))
def kl(f,w):
    return f*np.log(f/w)+(1-f)*np.log((1-f)/(1-w))
def qweights(f,M):return np.round(M*f)/M
def dot(v,w):return v[:3]@w[:3]-v[3]*w[3]
def boost(s):
    u0=math.sqrt(1+s@s)
    B=np.eye(4)
    B[:3,:3]+=np.outer(s,s)/(1+u0)
    B[:3,3]=s;B[3,:3]=s;B[3,3]=u0
    return B
def covtest():
    err=[];speed=[]
    eta=np.diag([1.,1.,1.,-1.])
    for _ in range(512):
        Br=boost(rng.normal(size=3));Bp=boost(rng.normal(size=3))
        root=Br[:,3];parent=Bp[:,3]
        e=rng.normal(size=3);e/=np.linalg.norm(e)
        tau=rng.uniform(.1,2)
        rel=Bp.T@eta@root;rel[3]*=-1
        # actual split vectors in parent frame, boosted into fixed frame
        kids=(tau/2)*(np.array([[* (a*e),1], [* (-a*e),1]]) @ Bp.T)
        f=np.array([dot(root,x)/dot(root,tau*parent) for x in kids])
        f2=(1+np.array([-1,1])*a*np.dot(rel[:3],e)/rel[3])/2
        e0=-dot(root,parent)
        child_e0=np.array([-dot(root,x/(tau/math.sqrt(6))) for x in kids])
        B=boost(rng.normal(size=3))
        fp=np.array([dot(B@root,B@x)/dot(B@root,B@(tau*parent)) for x in kids])
        n=rng.normal(size=3);n/=np.linalg.norm(n)
        k=Bp@np.array([*n,1.])
        kroot=Br.T@eta@k;kroot[3]*=-1
        speed.append(abs(np.linalg.norm(kroot[:3])/kroot[3]-1))
        err.append([max(abs(f-f2)),max(abs(f-child_e0/(math.sqrt(6)*e0))),max(abs(f-fp)),abs(f.sum()-1)])
    assert np.max(err)<1e-11 and np.max(speed)<1e-11
    return dict(tests=len(err),max_residuals=np.max(err,axis=0).tolist(),max_null_speed_residual=float(max(speed)))
def local_grid():
    x=np.linspace(-1,1,200001)
    # asymptotic KL constants at ultrarelativistic relative frame
    f=(1+a*x)/2
    L=np.log(f/(1-f))
    integ=lambda y:float((np.trapezoid if hasattr(np,"trapezoid") else np.trapz)(y,x)/2)
    F=integ(f*(1-f)*L*L)
    data=[]
    for p in [0,.5,.75,.99,1,1.01,1.25,1.5,2]:
        w=weights(f,p)
        data.append(dict(p=p,kl_true_to_implemented=integ(kl(f,w)),kl_implemented_to_true=integ(kl(w,f))))
    q=[]
    for M in [3,4,5,8,16,32,64,128,256,512]:
        w=qweights(f,M)
        q.append(dict(M=M,mean_sq_error=integ((w-f)**2),
              scaled_mean_sq_error=integ((w-f)**2)*M*M,
              mean_kl=integ(kl(f,w)),scaled_mean_kl=integ(kl(f,w))*M*M,
              max_error=float(np.max(abs(w-f)))))
        assert np.max(abs(w-f))<=1/(2*M)+1e-12
    return F,data,q
def simulate(spec,side,paths=2048,depth=4096):
    mode,param=spec
    logu=np.zeros(paths);logL=np.zeros(paths);S=0.;Dsum=0.;Esum=0.;Vsum=0.
    out=[]
    for n in range(1,depth+1):
        beta=np.sqrt(-np.expm1(-2*logu))
        x=rng.uniform(-1,1,paths);f=(1+a*beta*x)/2
        if mode=='power':
            p=param;w=weights(f,p);budget=(p-1)**2
        elif mode=='decay':
            p=1+n**(-param);w=weights(f,p);budget=(p-1)**2
        elif mode=='quantfixed':
            M=param;w=qweights(f,M);budget=1/M**2
        elif mode=='quantdecay':
            M=max(3,math.ceil(n**param));w=qweights(f,M);budget=1/M**2
        else:raise ValueError(mode)
        S+=budget;Esum+=np.mean((w-f)**2)
        if side=='true':
            prob=f;D=kl(f,w);drift=-D
        else:
            prob=w;D=kl(w,f);drift=D
        plus=rng.random(paths)<prob
        inc=np.where(plus,np.log(w/f),np.log((1-w)/(1-f)))
        logL+=inc
        Dsum+=float(np.mean(D))
        Vsum+=float(np.mean((inc-drift)**2))
        logu+=math.log(gamma)+np.log1p(np.where(plus,1,-1)*a*beta*x)
        # Tiny negative values possible at exact initial u=1 due rounding only
        logu=np.maximum(logu,0)
        if n in (16,64,256,1024,4096):
            out.append(dict(depth=n,budget=S,mean_sq_error_accum=Esum,mean_KL_accum=Dsum,
               mean_log_likelihood=float(logL.mean()),
               sem_log_likelihood=float(logL.std(ddof=1)/math.sqrt(paths)),
               log_likelihood_quantiles=np.quantile(logL,[.05,.5,.95]).tolist(),
               mean_normalized_log_likelihood=float(logL.mean()/S) if S>0 else 0.,
               mean_log_u0_rate=float(logu.mean()/n),
               martingale_variance_accum=Vsum))
    assert abs(out[-1]['mean_log_likelihood']-(Dsum if side=='implemented' else -Dsum))<6*out[-1]['sem_log_likelihood']+1e-9
    return dict(mode=mode,parameter=param,sampling=side,paths=paths,table=out)
def tree_check():
    # Exact finite tree likelihood L² and expected likelihood equal to one.
    rows=[]
    for exponent in [.25,.5,.75,1.25]:
        t=np.ones(16);q=np.ones(16);logu=np.zeros(16);C=0.;B=0.
        for n in range(1,14):
            beta=np.sqrt(-np.expm1(-2*logu));x=rng.uniform(-1,1,len(logu));f=(1+a*beta*x)/2
            p=1+n**(-exponent);w=weights(f,p)
            c=np.max((w-f)**2/(f*(1-f)));C+=math.log1p(c)
            d=np.max((w-f)**2/(w*(1-w)));B+=math.log1p(d)
            t=(t[:,None]*np.stack([f,1-f],axis=1)).ravel()
            q=(q[:,None]*np.stack([w,1-w],axis=1)).ravel()
            logu=(logu[:,None]+math.log(gamma)+np.log1p(np.stack([a*beta*x,-a*beta*x],axis=1))).ravel()
            logu=np.maximum(logu,0.)
            assert abs(t.sum()-16)<1e-9 and abs(q.sum()-16)<1e-9
        L2=np.sum(q*q/t)/16
        R2=np.sum(t*t/q)/16
        assert L2<=math.exp(C)+1e-10 and R2<=math.exp(B)+1e-10
        rows.append(dict(exponent=exponent,depth=13,trees=16,leaves=len(t),
            likelihood_mean=float(q.sum()/16),L2=float(L2),L2_cert_upper=math.exp(C),
            inverse_L2=float(R2),inverse_L2_cert_upper=math.exp(B)))
    return rows
def main():
    cov=covtest(); F,grid,digit=local_grid()
    specs=[('power',0),('power',.75),('power',1),('power',1.25),
           ('decay',.25),('decay',.5),('decay',.75),('decay',1.25),
           ('quantfixed',8),('quantdecay',.5),('quantdecay',.75)]
    cases=[simulate(s,side) for s in specs for side in ['true','implemented']]
    return dict(covariance=cov,asymptotic_fisher=F,KL_coefficient=F/2,
        asymptotic_power_KL=grid,asymptotic_digit_KL=digit,
        exact_high_resolution_digit_KL=math.log((1+a)/(1-a))/(12*a),
        likelihood_tree_checks=tree_check(),cases=cases)
if __name__=='__main__':
    r=main();p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(r,indent=2)+'\n')
    print('Wrote',p,'with',len(r['cases']),'simulations'); print('Fisher:',r['asymptotic_fisher'])
    for c in r['cases']:
        s=c['table'][-1]; print(c['mode'],c['parameter'],c['sampling'],'logLR',s['mean_log_likelihood'],'budget',s['budget'],'KL',s['mean_KL_accum'])
