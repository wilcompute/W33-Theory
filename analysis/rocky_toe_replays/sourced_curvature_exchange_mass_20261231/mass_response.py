"""Exponentially protected SSH splitting and spatially distributed log-mass response."""
import numpy as np,json
def response(h,J):
    n=len(h);P=np.r_[1,np.cumprod(h[:-1]/J)];T=np.r_[np.cumprod((h[1:]/J)[::-1])[::-1],1]
    M=np.triu(np.outer(P,T))
    u,s,vh=np.linalg.svd(M,full_matrices=False);u=u[:,0];v=vh[0,:]
    if u.sum()<0:u=-u;v=-v
    W=u[:,None]*M*v[None,:]/s[0]
    assert W.min()>-1e-14 and abs(W.sum()-1)<1e-12
    a=np.array([W[:k+1,k:].sum() for k in range(n)])
    b=np.array([W[:k+1,k+1:].sum() for k in range(n-1)])
    assert abs(a.sum()-b.sum()-1)<1e-11
    logmass=np.log(h).sum()-np.log(J).sum()-np.log(s[0])
    return logmass,a,b,u,v
def main():
    cases=[];rng=np.random.default_rng(831);err=0.;bounderr=0.
    for n in [3,5,12,24,48,64,100,128]:
        for r in [.2,.5,.8]:
            for randomize in [False,True]:
                J=np.ones(n-1);h=np.full(n,r)
                if randomize:
                    J=rng.uniform(1,1.4,n-1);h=rng.uniform(.5*r,r,n)
                logmass,a,b,u,v=response(h,J)
                A=np.log(h).sum()-np.log(J).sum()
                assert np.log(1-r*r)-1e-12<=logmass-A<=1e-12
                for k in range(n):
                    lo=1-(r**(k+1)+r**(n-k))/(1-r*r)
                    bounderr=max(bounderr,lo-a[k])
                for k in range(n-1):
                    lo=1-(r**(k+1)+r**(n-k-1))/(1-r*r)
                    bounderr=max(bounderr,lo-b[k])
                for k in [0,n//2,n-1]:
                    h0=h.copy();h1=h.copy();eps=1e-5;h0[k]*=np.exp(eps);h1[k]*=np.exp(-eps)
                    fd=(response(h0,J)[0]-response(h1,J)[0])/(2*eps)
                    err=max(err,abs(fd-a[k]))
                for k in [0,(n-2)//2,n-2]:
                    j0=J.copy();j1=J.copy();eps=1e-5;j0[k]*=np.exp(eps);j1[k]*=np.exp(-eps)
                    fd=(response(h,j0)[0]-response(h,j1)[0])/(2*eps)
                    err=max(err,abs(fd+b[k]))
                # direct SVD for resolvable ordinary dynamic range
                E=np.diag(h)+np.diag(J,k=1)
                if logmass>-28:
                    exact=np.linalg.svd(E,compute_uv=False)[-1]
                    assert abs(np.log(exact)-logmass)<1e-5
                cases.append({'n':n,'r_bound':r,'disordered':randomize,'log_gap':float(logmass),'log_h_uniform_sensitivity':float(a.sum()),'log_J_uniform_sensitivity':float(-b.sum()),'middle_h_sensitivity':float(a[n//2]),'middle_J_sensitivity':float(-b[(n-2)//2]),'middle_wavefunction_probability':float((u[n//2]**2+v[n//2]**2)/2),'uniform_scaling_sensitivity':float(a.sum()-b.sum())})
    assert err<2e-7 and bounderr<1e-12
    print(json.dumps({'status':'pass','cases':cases,'max_log_derivative_residual':float(err),'max_bound_violation':float(bounderr)},indent=2))
if __name__=='__main__':main()
